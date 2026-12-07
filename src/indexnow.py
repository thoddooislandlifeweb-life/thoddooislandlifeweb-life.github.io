#!/usr/bin/env python3
"""Tell Bing, Yandex, Seznam, Naver and other IndexNow search engines that the site changed.

Run it after the new version is live on GitHub Pages (a minute or two after pushing to main):

    python3 src/indexnow.py

It sends every address in sitemap.xml. The key file ({key}.txt in the site root) must already be
published, because the search engines download it to check the request really comes from this site.
"""
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from build import INDEXNOW_KEY, SITE_URL  # noqa: E402


def main():
    if not INDEXNOW_KEY:
        sys.exit("Set INDEXNOW_KEY in src/build.py first.")
    urls = re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text())
    body = json.dumps({
        "host": urlparse(SITE_URL).netloc,
        "key": INDEXNOW_KEY,
        "keyLocation": f"{SITE_URL}{INDEXNOW_KEY}.txt",
        "urlList": urls,
    }).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"Sent {len(urls)} addresses: HTTP {r.status} (200 or 202 means accepted)")
    except urllib.error.HTTPError as e:
        print(f"IndexNow answered HTTP {e.code}: {e.read().decode(errors='replace')[:300]}")
        print("403 usually means the key file isn't live yet: wait for GitHub Pages to publish, then try again.")


if __name__ == "__main__":
    main()
