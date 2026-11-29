# funread-cache

[FunRead](https://github.com/farfarfun-read) 生态的公开书源与 RSS 快照数据仓库，提供可直接下载或同步到阅读应用的数据文件。

## 使用快照

在 [FunRead（`funread-app`）](https://github.com/farfarfun-read/funread-app) 或兼容 Legado 规则的阅读器中打开对应页面，点击 GitHub 或 Gitee 链接即可导入：

- [书源快照](https://farfarfun-read.github.io/funread-cache/funread/legado/snapshot/lasted/book/index.html)
- [RSS 订阅源快照](https://farfarfun-read.github.io/funread-cache/funread/legado/snapshot/lasted/rss/index.html)

也可以直接下载 JSON。例如：

```bash
curl -LO https://raw.githubusercontent.com/farfarfun-read/funread-cache/master/funread/legado/snapshot/lasted/book/progress-1000.json
curl -LO https://raw.githubusercontent.com/farfarfun-read/funread-cache/master/funread/legado/snapshot/lasted/rss/progress-1000.json
```

`book/` 保存书源分片，`rss/` 保存 RSS 订阅源分片，`funread.json` 是订阅源入口，`source.json` 是其索引数据。

> 自托管用户也可在 [funread-web](https://github.com/farfarfun-read/funread-web) B 端管理台中登记本仓库快照地址作为采集源，由 [funread-api](https://github.com/farfarfun-read/funread-api) 自动采集并分发给 [funread-client](https://github.com/farfarfun-read/funread-client) 全端阅读器。

## 维护验证

```bash
git clone https://github.com/farfarfun-read/funread-cache.git
cd funread-cache
python -m unittest discover -s tests
```

快照是静态 JSON 数据，验证仅使用 Python 标准库，不需要安装依赖。

---

## 关于 farfarfun

[farfarfun](https://github.com/farfarfun) 是一个专注于实用工具库的开源组织，
涵盖云存储、数据处理、AI、多媒体与开发工具链等方向。

- 🏠 组织主页：<https://github.com/farfarfun>
- 📚 阅读生态：<https://github.com/farfarfun-read>
- 📧 联系：farfarfun@qq.com

本项目基于 [MIT](LICENSE) 协议开源。
