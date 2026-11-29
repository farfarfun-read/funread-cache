import hashlib
import json
import unittest
from pathlib import Path

DIST_ROOT = Path("dist")


class SnapshotTests(unittest.TestCase):
    def test_dist_json_files_are_valid(self):
        paths = list(DIST_ROOT.rglob("*.json"))
        self.assertTrue(paths, "dist/ 下应存在已发布的 JSON 快照文件")
        for path in paths:
            with self.subTest(path=path):
                json.loads(path.read_text(encoding="utf-8"))

    def test_entry_and_manifest_integrity(self):
        entry_path = DIST_ROOT / "entry.json"
        manifest_path = DIST_ROOT / "manifest.json"
        self.assertTrue(entry_path.is_file(), "缺少 dist/entry.json")
        self.assertTrue(manifest_path.is_file(), "缺少 dist/manifest.json")

        entry = json.loads(entry_path.read_text(encoding="utf-8"))
        self.assertIsInstance(entry, list)
        self.assertEqual(len(entry), 1)
        self.assertTrue(entry[0]["sourceUrl"].endswith("/dist/entry.json"))

        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        files_index = manifest.get("files", {})
        self.assertTrue(files_index, "manifest.json 缺少 files 索引")
        for rel_path, meta in files_index.items():
            target = DIST_ROOT / rel_path
            with self.subTest(file=rel_path):
                self.assertTrue(target.is_file(), f"manifest 索引文件不存在: {target}")
                actual_sha = hashlib.sha256(target.read_bytes()).hexdigest()
                self.assertEqual(actual_sha, meta["sha256"])

    def test_dist_html_pages_exist(self):
        self.assertTrue((DIST_ROOT / "index.html").is_file(), "缺少 dist/index.html")
        html_paths = list(DIST_ROOT.rglob("*.html"))
        self.assertGreaterEqual(len(html_paths), 2)

    def test_readme_documents_project_and_license(self):
        readme = Path("README.md").read_text(encoding="utf-8")
        self.assertIn("## 关于 farfarfun", readme)
        self.assertIn("[MIT](LICENSE)", readme)

    def test_no_untracked_placeholder_files(self):
        """禁止提交文件名为 'None' 之类明显的误生成占位产物。"""
        repo_root = Path(".")
        forbidden_names = {"None", "null", "undefined"}
        offenders = [
            path
            for path in repo_root.iterdir()
            if path.is_file() and path.name in forbidden_names
        ]
        self.assertEqual(offenders, [], f"发现疑似误生成的占位文件: {offenders}")
