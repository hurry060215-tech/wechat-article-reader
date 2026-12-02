# 微信公众号文章读取器

从公开的微信公众号文章链接提取正文和图片，供 AI 助手做摘要、翻译或图表解读。可以直接用 Python 运行，也可以将仓库根目录作为一个 Skill 使用。

## 快速开始

需要 Git 和 Python 3。脚本使用 Python 标准库。以下示例使用 `python`，在 macOS 或 Linux 上可换成 `python3`。

```sh
git clone https://github.com/hurry060215-tech/wechat-article-reader.git
cd wechat-article-reader
python scripts/read_article.py --help
```

把下面的地址换成实际文章链接，保留引号。脚本在本机运行，无需账号、API Key 或服务器。

```sh
python scripts/read_article.py 'https://mp.weixin.qq.com/s/文章标识'
```

## 如何读取结果

命令输出 JSON。根据 `code` 判断拿到了什么，再决定下一步。

| 返回结果 | 下一步 |
| --- | --- |
| `OK` | 从 `text` 读取正文。若 `truncated` 为 `true`，完整正文保存在 `md_path`。 |
| `IMAGE_ONLY` | 从 `images` 选择图片，用 `python scripts/article_images.py '图片 URL'` 下载后查看。 |

付费、已删除或限制访问的文章可能无法取得全文。遇到验证页时返回 `BLOCKED`，网络异常返回 `NETWORK`，页面无法解析时返回 `PARSE_FAILED`。

## 作为 Skill 使用

将整个仓库目录放入助手支持的 Skills 目录，确保 `SKILL.md` 与 `scripts/` 保持同级。启用后可以直接说「读取这篇公众号文章，按段落总结，并解释第二张图」。助手的执行步骤见 [SKILL.md](SKILL.md)。

[MIT License](LICENSE)
