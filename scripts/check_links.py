#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""巡检网络诊断网站目录中的 HTTP 链接。"""

from __future__ import annotations

import argparse
import re
import ssl
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
USER_AGENT = "awesome-network-tools-link-checker/1.0"
URL_RE = re.compile(r"https?://[A-Za-z0-9._~:/?#@!$&*+,;=%-]+")


def extract_urls(paths: list[Path]) -> list[str]:
    urls: set[str] = set()
    for path in paths:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for raw in URL_RE.findall(text):
            url = raw.rstrip(").,;'\"")
            parsed = urlparse(url)
            if parsed.scheme in {"http", "https"} and parsed.netloc:
                urls.add(url)
    return sorted(urls)


def probe(url: str, timeout: float = 8.0) -> dict[str, object]:
    started = time.perf_counter()
    context = ssl.create_default_context()
    request_headers = {"User-Agent": USER_AGENT, "Accept": "*/*"}
    for method in ("HEAD", "GET"):
        try:
            request = urllib.request.Request(url, headers=request_headers, method=method)
            with urllib.request.urlopen(request, timeout=timeout, context=context) as response:
                final_url = response.geturl()
                return {
                    "url": url,
                    "status": response.status,
                    "final_url": final_url,
                    "redirect": urlparse(url).netloc.lower() != urlparse(final_url).netloc.lower(),
                    "method": method,
                    "latency_ms": round((time.perf_counter() - started) * 1000),
                    "error": None,
                }
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in {403, 405, 406, 429}:
                continue
            return {
                "url": url,
                "status": exc.code,
                "final_url": url,
                "redirect": False,
                "method": method,
                "latency_ms": round((time.perf_counter() - started) * 1000),
                "error": f"HTTP {exc.code}",
            }
        except Exception as exc:  # noqa: BLE001 - a checker must report per-link errors
            if method == "HEAD":
                continue
            return {
                "url": url,
                "status": 0,
                "final_url": url,
                "redirect": False,
                "method": method,
                "latency_ms": round((time.perf_counter() - started) * 1000),
                "error": str(exc),
            }
    raise RuntimeError(f"unreachable probe state: {url}")


def main() -> int:
    parser = argparse.ArgumentParser(description="巡检网络诊断网站目录链接")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    parser.add_argument("--workers", type=int, default=4, help="并发数，默认 4")
    args = parser.parse_args()

    files = [ROOT / name for name in ("README.md", "IP_PRIVACY.md", "DNS_DOMAIN.md", "SPEED.md", "NETWORK_DIAGNOSTICS.md", "WEB_SECURITY.md")]
    urls = extract_urls(files)
    with ThreadPoolExecutor(max_workers=max(1, min(args.workers, 4))) as executor:
        futures = {executor.submit(probe, url): url for url in urls}
        results = [future.result() for future in as_completed(futures)]
    results.sort(key=lambda item: str(item["url"]))

    if args.json:
        import json

        print(json.dumps(results, ensure_ascii=False, indent=2))
        return 0

    failed = 0
    warned = 0
    redirected = 0
    print(f"链接总数: {len(results)}")
    for item in results:
        status = int(item["status"])
        if item["redirect"]:
            redirected += 1
        is_warn = status in {401, 403, 405, 406, 429}
        if is_warn:
            warned += 1
        elif status == 0 or status >= 400:
            failed += 1
        flag = "OK" if 200 <= status < 400 else ("WARN" if is_warn else "FAIL")
        suffix = f" -> {item['final_url']}" if item["redirect"] else ""
        error = f" ({item['error']})" if item["error"] else ""
        print(f"[{flag}] {status:>3} {item['latency_ms']:>5}ms {item['url']}{suffix}{error}")

    print(f"结果: 失败 {failed} | 警告 {warned} | 跨域重定向 {redirected}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

