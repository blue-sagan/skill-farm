#!/usr/bin/env python3
"""Materialize Megan's shared skill catalogue as Claude Code project skills.

Uses only the Python standard library. It never executes downloaded skill content.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import re
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "catalog" / "megan-complete-index.json"
PLAYBOOK_DIR = ROOT / "catalog" / "full-playbooks"
DEFAULT_TARGET = ROOT / ".claude" / "skills"
MAX_SKILL_BYTES = 512_000
ALLOWED_HOST = "raw.githubusercontent.com"
ALLOWED_BRANCHES = {"main", "master"}


def safe_skill_name(name: str, identity: str) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", (name or "skill").lower()).strip("-")
    base = (base or "skill")[:46].rstrip("-")
    suffix = hashlib.sha1(identity.encode("utf-8")).hexdigest()[:8]
    return f"{base}-{suffix}"


def load_inline_playbooks() -> dict[str, dict]:
    found: dict[str, dict] = {}
    if not PLAYBOOK_DIR.exists():
        return found
    for path in sorted(PLAYBOOK_DIR.glob("batch-*.json")):
        records = json.loads(path.read_text(encoding="utf-8"))
        for record in records:
            identity = record.get("id")
            if identity and record.get("skill_markdown"):
                found[identity] = record
    return found


def valid_source_url(url: str) -> bool:
    try:
        parsed = urlparse(url)
        if parsed.scheme != "https" or parsed.hostname != ALLOWED_HOST:
            return False
        parts = [part for part in parsed.path.split("/") if part]
        return len(parts) >= 5 and parts[2] in ALLOWED_BRANCHES and parts[-1].lower() == "skill.md"
    except (TypeError, ValueError):
        return False


def fetch_skill(url: str) -> str:
    if not valid_source_url(url):
        raise ValueError("Source URL is not an approved raw GitHub SKILL.md URL")
    request = Request(url, headers={"User-Agent": "Megan-Skill-Farm/1.0", "Accept": "text/plain"})
    last_error: Exception | None = None
    for attempt in range(3):
        try:
            with urlopen(request, timeout=30) as response:
                data = response.read(MAX_SKILL_BYTES + 1)
            if len(data) > MAX_SKILL_BYTES:
                raise ValueError(f"Skill exceeds {MAX_SKILL_BYTES} byte safety limit")
            text = data.decode("utf-8")
            if not text.strip():
                raise ValueError("Upstream skill file is empty")
            return text
        except (HTTPError, URLError, TimeoutError, UnicodeDecodeError, ValueError) as exc:
            last_error = exc
            if isinstance(exc, HTTPError) and exc.code in (404, 410):
                break
            if attempt < 2:
                time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(str(last_error or "Download failed"))


def remove_leading_frontmatter(markdown: str) -> str:
    text = markdown.lstrip("\ufeff")
    if not text.startswith("---"):
        return text.strip()
    match = re.match(r"^---\\s*\\n.*?\\n---\\s*(?:\\n|$)", text, flags=re.DOTALL)
    return text[match.end():].strip() if match else text.strip()


def make_skill_file(record: dict, folder_name: str, body: str) -> str:
    name = folder_name
    description = (record.get("description") or record.get("name") or "Imported specialist skill").replace("\n", " ").strip()
    # JSON string literals are valid YAML scalars and avoid frontmatter quoting bugs.
    frontmatter = "---\n" + f"name: {name}\n" + f"description: {json.dumps(description, ensure_ascii=False)}\n---\n\n"
    source = record.get("source_uri") or "Megan shared skill catalogue"
    attribution = f"<!-- Imported from Megan catalogue. Original source: {source} -->\n\n"
    return frontmatter + attribution + remove_leading_frontmatter(body) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Install Megan skills into Claude Code")
    parser.add_argument("--target", type=Path, default=DEFAULT_TARGET, help="Target skills directory (default: .claude/skills)")
    parser.add_argument("--offline", action="store_true", help="Install embedded playbooks only; do not download upstream skills")
    parser.add_argument("--dry-run", action="store_true", help="Report what would be installed without writing files")
    parser.add_argument("--workers", type=int, default=6, choices=range(1, 13), metavar="1-12", help="Parallel upstream downloads")
    args = parser.parse_args()

    if not INDEX.exists():
        print(f"Missing catalogue index: {INDEX}", file=sys.stderr)
        return 2
    catalogue = json.loads(INDEX.read_text(encoding="utf-8"))
    records = catalogue.get("skills", [])
    inline = load_inline_playbooks()
    target = args.target if args.target.is_absolute() else ROOT / args.target

    jobs: list[tuple[dict, str, str | None]] = []
    skipped: list[dict] = []
    for record in records:
        identity = record.get("id") or record.get("name") or "unknown"
        body = inline.get(identity, {}).get("skill_markdown") or record.get("skill_markdown") or ""
        if body:
            jobs.append((record, safe_skill_name(record.get("name", "skill"), identity), body))
        elif not args.offline and valid_source_url(record.get("source_uri", "")):
            jobs.append((record, safe_skill_name(record.get("name", "skill"), identity), None))
        else:
            skipped.append({"id": identity, "name": record.get("name"), "source_uri": record.get("source_uri"), "reason": "No embedded playbook or approved raw GitHub SKILL.md URL"})

    downloaded: dict[str, str] = {}
    remote_jobs = [(record, folder, record.get("source_uri")) for record, folder, body in jobs if body is None]
    failures: list[dict] = []
    if remote_jobs:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            future_map = {pool.submit(fetch_skill, url): (record, folder, url) for record, folder, url in remote_jobs}
            for future in concurrent.futures.as_completed(future_map):
                record, folder, url = future_map[future]
                try:
                    downloaded[record["id"]] = future.result()
                except Exception as exc:  # record individual upstream failures; continue installing the rest
                    failures.append({"id": record.get("id"), "name": record.get("name"), "source_uri": url, "error": str(exc)})

    installed = 0
    for record, folder, body in jobs:
        actual_body = body if body is not None else downloaded.get(record.get("id"))
        if not actual_body:
            continue
        destination = target / folder / "SKILL.md"
        if not args.dry_run:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(make_skill_file(record, folder, actual_body), encoding="utf-8", newline="\n")
        installed += 1

    report = {
        "catalogue_enabled_count": catalogue.get("enabled_count", len(records)),
        "catalogue_records_read": len(records),
        "embedded_playbooks_available": len(inline),
        "installed_or_planned": installed,
        "upstream_download_failures": failures,
        "skipped_unavailable_sources": skipped,
        "target": str(target),
        "dry_run": args.dry_run,
    }
    if not args.dry_run:
        report_path = ROOT / "skill-farm-install-report.json"
        report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if not failures and not skipped else 1


if __name__ == "__main__":
    raise SystemExit(main())
