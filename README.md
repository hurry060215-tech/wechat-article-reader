# 微信公众号文章读取器

从公开的微信公众号文章链接提取正文和图片，供 AI 助手做摘要、翻译或图表解读。可以直接用 Python 运行，也可以将仓库根目录作为一个 Skill 使用。

## 快速开始

需要 Git 和 Python 3。脚本使用 Python 标准库。以下示例使用 `python`，在 macOS 或 Linux 上可换成 `python3`。

```sh
git clone https://github.com/hurry060215-tech/wechat-article-reader.git
cd wechat-article-reader
python scripts/read_article.py --help
```

把下面的地址换成实际文章链接，保留引号。只从微信读取时无需 API Key。

```sh
python scripts/read_article.py --direct-only 'https://mp.weixin.qq.com/s/文章标识'
```

## 启用备用剪藏

如果希望在微信直读失败时继续尝试，可以启用得到大脑。启用后，普通读取命令会在需要时把文章链接提交到你的得到大脑账号，生成一条私有笔记。

1. 运行 `python scripts/read_article.py --init`，取得本机配置文件路径。
2. 在得到大脑开放平台创建应用，将 Client ID 和 API Key 填入该文件。详见[配置与排障](references/setup.md)。
3. 运行 `python scripts/read_article.py --check-connection`。返回 `BIJI_CONNECTION_OK` 后即可使用下面的命令。

```sh
python scripts/read_article.py 'https://mp.weixin.qq.com/s/文章标识'
```

默认凭据文件为 `.local/biji.json`。也可以在以上每条命令中加上 `--config "凭据文件路径"`，使用仓库外的同一份配置。

## 如何读取结果

命令输出 JSON。根据 `code` 判断拿到了什么，再决定下一步。

| 返回结果 | 下一步 |
| --- | --- |
| `OK` | 从 `text` 读取正文。若 `truncated` 为 `true`，完整正文保存在 `md_path`。 |
| `IMAGE_ONLY` | 从 `images` 选择图片，用 `python scripts/article_images.py '图片 URL'` 下载后查看。 |
| `SUMMARY_ONLY` | 当前只有摘要，引用时应注明。 |
| `BIJI_PENDING` | 使用原链接和 `--resume` 查询进度。若使用自定义凭据，请传入相同的 `--config`。 |

付费、已删除或限制访问的文章可能无法取得全文。其他返回状态和处理方法见[排障表](references/setup.md#状态处理)。

## 作为 Skill 使用

将整个仓库目录放入助手支持的 Skills 目录，确保 `SKILL.md` 与 `scripts/`、`references/` 保持同级。启用后可以直接说「读取这篇公众号文章，按段落总结，并解释第二张图」。助手的执行步骤见 [SKILL.md](SKILL.md)。

[MIT License](LICENSE)
