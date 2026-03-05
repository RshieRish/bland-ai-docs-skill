#!/usr/bin/env python3
"""Sync Bland AI docs from llms.txt into local skill references."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Iterable
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen


DEFAULT_LLMSTXT = "https://docs.bland.ai/llms.txt"
DOCS_DOMAIN = "docs.bland.ai"
USER_AGENT = "codex-bland-docs-sync/1.0 (+https://docs.bland.ai)"

LINE_RE = re.compile(r"^- \[(?P<title>[^\]]+)\]\((?P<url>https?://[^)]+)\)")


def fetch_text(url: str, timeout: int) -> str:
    req = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(req, timeout=timeout) as res:
        charset = res.headers.get_content_charset() or "utf-8"
        return res.read().decode(charset, errors="replace")


def normalize_doc_url(url: str) -> str | None:
    parsed = urlparse(url.strip())
    if parsed.scheme not in {"http", "https"}:
        return None
    if parsed.netloc.lower() != DOCS_DOMAIN:
        return None

    path = parsed.path.strip()
    if not path or path == "/":
        path = "/welcome-to-bland.md"
    if path.endswith("/"):
        path = path[:-1]
    if not path.endswith(".md"):
        path = f"{path}.md"

    return f"https://{DOCS_DOMAIN}{path}"


def sanitize_segment(segment: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", segment.strip())
    cleaned = cleaned.strip("-")
    return cleaned or "untitled"


def url_to_relpath(url: str) -> Path:
    path = urlparse(url).path.lstrip("/")
    if not path:
        path = "welcome-to-bland.md"
    parts = [sanitize_segment(part) for part in path.split("/") if part]
    return Path(*parts)


def parse_llms_entries(llms_text: str) -> list[dict[str, str]]:
    entries: list[dict[str, str]] = []
    seen_urls: set[str] = set()

    for raw_line in llms_text.splitlines():
        line = raw_line.strip()
        match = LINE_RE.match(line)
        if not match:
            continue

        title = match.group("title").strip()
        url = normalize_doc_url(match.group("url"))
        if not url or url in seen_urls:
            continue

        seen_urls.add(url)
        relpath = url_to_relpath(url)
        category = relpath.parts[0] if len(relpath.parts) > 1 else "root"
        entries.append(
            {
                "title": title,
                "url": url,
                "relpath": relpath.as_posix(),
                "category": category,
            }
        )

    entries.sort(key=lambda item: item["relpath"])
    return entries


def write_index(
    index_path: Path,
    entries: Iterable[dict[str, str]],
    synced_at_iso: str,
    source_url: str,
) -> None:
    entries = list(entries)
    counts = Counter(entry["category"] for entry in entries)
    categories = sorted(counts.keys())

    lines: list[str] = [
        "# Bland AI Docs Reference",
        "",
        f"- Synced at (UTC): `{synced_at_iso}`",
        f"- Source: `{source_url}`",
        f"- Total docs mirrored: `{len(entries)}`",
        "",
        "## Categories",
        "",
        "| Category | Docs |",
        "| --- | ---: |",
    ]
    for category in categories:
        lines.append(f"| `{category}` | {counts[category]} |")

    lines.extend(
        [
            "",
            "## Navigation Tips",
            "",
            "- Read this index first, then open only the relevant files in `references/docs/`.",
            "- Use `rg \"<keyword>\" references/docs` to locate specific endpoints or features.",
            "- Prefer matching by endpoint path for API tasks (e.g. `api-v1/post/calls`).",
            "",
            "## File Map",
            "",
        ]
    )

    for category in categories:
        lines.append(f"### `{category}`")
        lines.append("")
        category_entries = [entry for entry in entries if entry["category"] == category]
        for entry in category_entries:
            rel = entry["relpath"]
            title = entry["title"]
            lines.append(f"- {title}: `references/docs/{rel}`")
        lines.append("")

    index_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync Bland AI docs into references/docs.")
    parser.add_argument(
        "--skill-dir",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="Path to the bland-ai-docs skill directory.",
    )
    parser.add_argument(
        "--llms-url",
        default=DEFAULT_LLMSTXT,
        help="URL to llms.txt source.",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=30,
        help="HTTP timeout in seconds.",
    )
    args = parser.parse_args()

    skill_dir = args.skill_dir.resolve()
    references_dir = skill_dir / "references"
    docs_dir = references_dir / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)

    try:
        llms_text = fetch_text(args.llms_url, timeout=args.timeout)
    except (HTTPError, URLError, TimeoutError) as exc:
        print(f"[error] failed to fetch llms.txt: {exc}", file=sys.stderr)
        return 1

    llms_file = references_dir / "llms.txt"
    llms_file.write_text(llms_text, encoding="utf-8")

    entries = parse_llms_entries(llms_text)
    if not entries:
        print("[error] no docs entries parsed from llms.txt", file=sys.stderr)
        return 1

    failures: list[dict[str, str]] = []
    for entry in entries:
        out_path = docs_dir / entry["relpath"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            body = fetch_text(entry["url"], timeout=args.timeout)
        except (HTTPError, URLError, TimeoutError) as exc:
            failures.append({"url": entry["url"], "error": str(exc)})
            continue
        out_path.write_text(body, encoding="utf-8")

    synced_at = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()

    manifest = {
        "synced_at_utc": synced_at,
        "source_llms_url": args.llms_url,
        "document_count": len(entries),
        "downloaded_count": len(entries) - len(failures),
        "failed_count": len(failures),
        "entries": entries,
        "failures": failures,
    }
    (references_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=True) + "\n",
        encoding="utf-8",
    )

    write_index(
        index_path=references_dir / "index.md",
        entries=entries,
        synced_at_iso=synced_at,
        source_url=args.llms_url,
    )

    print(f"[ok] parsed docs: {len(entries)}")
    print(f"[ok] downloaded: {len(entries) - len(failures)}")
    print(f"[ok] failed: {len(failures)}")
    if failures:
        print("[warn] see references/manifest.json for failed URLs")

    return 0 if not failures else 2


if __name__ == "__main__":
    raise SystemExit(main())
