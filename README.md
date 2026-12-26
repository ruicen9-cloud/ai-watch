# AI 情报站

这是一个静态网站加 RSS 更新器。`update_news.py` 每次抓取公开 RSS 后写入 `inbox.json`，默认状态为“待审核”，避免未经核验的内容直接公开发布。

## 本地运行

```bash
python3 update_news.py
python3 -m http.server 8000
```

## 上线前关键步骤

1. 将本目录上传到 GitHub 仓库根目录。
2. 在 GitHub Actions 中启用 `.github/workflows/update.yml`。
3. 将 `inbox.json` 接入审核页面，或把审核通过内容写入 `content.json`。
4. 将仓库连接到 Vercel、Netlify 或 Cloudflare Pages。
5. 再绑定域名、邮件服务和收款账户。

当前自动任务只负责采集和去重，不会未经审核直接发布；这是付费内容可信度的底线。
