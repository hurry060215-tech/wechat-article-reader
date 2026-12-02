"""读取公开的微信公众号文章。"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from wechat import HOST, read_article

SKILL_DIR = Path(__file__).resolve().parents[1]
INLINE_LIMIT = 6000


def article_link(value):
    url = value.strip()
    if any(c.isspace() or ord(c) < 32 for c in url):
        raise ValueError("链接包含空白")
    parts = urlsplit(url)
    if parts.netloc.lower() != HOST or parts.scheme != "https":
        raise ValueError("请提供 HTTPS 公众号文章链接")
    if parts.path == "/s":
        query = parse_qs(parts.query)
        if not query.get("__biz") or not query.get("mid"):
            raise ValueError("缺少微信文章定位参数")
    elif not re.fullmatch(r"/s/[A-Za-z0-9_-]+/?", parts.path):
        raise ValueError("请提供公众号文章页链接")
    return url


def present_article(result, folder):
    if result["code"] != "OK":
        return result
    text = result["text"]
    if len(text) <= INLINE_LIMIT:
        return {**result, "truncated": False, "char_count": len(text)}

    folder.mkdir(parents=True, exist_ok=True, mode=0o700)
    digest = hashlib.sha256(text.encode()).hexdigest()
    path = folder / (digest + ".md")
    # 先完整写入临时文件，再原子替换，其他进程始终读取完整正文。
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=folder,
                                     delete=False) as output:
        output.write(text)
    os.replace(output.name, path)
    return {**result, "text": text[:1200], "truncated": True,
            "md_path": str(path), "char_count": len(text)}


def run(url, home):
    result = {**read_article(url), "source": "wechat", "source_url": url}
    try:
        return present_article(result, home / "articles" / "wechat")
    except OSError:
        return {"code": "LOCAL_STATE_ERROR", "source": "wechat", "source_url": url}


def main():
    parser = argparse.ArgumentParser(description="直接读取微信公众号文章")
    parser.add_argument("url", help="微信公众号文章链接")
    parser.add_argument("--direct-only", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    try:
        url = article_link(args.url)
    except ValueError:
        result = {"code": "BAD_LINK", "message": "请提供公开的 HTTPS 微信公众号文章链接"}
    else:
        os.umask(0o077)
        home = Path(os.environ.get("WECHAT_READER_HOME", SKILL_DIR / ".local"))
        result = run(url, home.expanduser().resolve())

    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["code"] == "OK" else 2


if __name__ == "__main__":
    sys.exit(main())
