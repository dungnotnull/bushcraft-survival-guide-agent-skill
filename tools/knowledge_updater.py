#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
knowledge_updater.py — self-improving knowledge pipeline for `bushcraft-survival-guide`.

Fetches authoritative domain updates and arXiv papers, scores them by recency and
relevance, and appends deduplicated, date-stamped entries to SECOND-KNOWLEDGE-BRAIN.md.

Usage:
    python tools/knowledge_updater.py [--brain PATH] [--config PATH] [--dry-run]

Schedule: weekly cron.
"""
from __future__ import annotations

import argparse
import asyncio
import datetime
import hashlib
import json
import logging
import os
import re
import sys
from pathlib import Path
from typing import Any

# ---------------------------------------------------------------------------
# Defaults
# ---------------------------------------------------------------------------
HERE = Path(__file__).resolve().parent
DEFAULT_BRAIN = HERE.parent / "SECOND-KNOWLEDGE-BRAIN.md"
DEFAULT_CONFIG = HERE / "knowledge_updater.json"

ARXIV_CATEGORIES = ["physics.ao-ph"]
DOMAIN_SOURCES = [
    "https://armypubs.army.mil/",
    "https://www.weather.gov/",
    "https://lnt.org/",
    "https://wms.org/",
    "https://www.usgs.gov/",
]
SEARCH_QUERIES = [
    "wilderness survival priorities doctrine",
    "hypothermia exposure prevention backcountry",
    "search and rescue trip planning best practice",
    "leave no trace updated principles",
]

LOG = logging.getLogger("knowledge_updater")


# ---------------------------------------------------------------------------
# Hashing / deduplication
# ---------------------------------------------------------------------------
def entry_hash(url: str) -> str:
    """Return a stable 16-char hex hash for a URL or DOI."""
    return hashlib.sha256(url.strip().lower().encode("utf-8")).hexdigest()[:16]


def existing_hashes(text: str) -> set[str]:
    """Find all previously recorded hashes in the brain markdown."""
    return set(re.findall(r"<!--hash:([0-9a-f]{16})-->", text))


# ---------------------------------------------------------------------------
# Scoring
# ---------------------------------------------------------------------------
def relevance_score(title: str, abstract: str, keywords: list[str]) -> float:
    """Return a 0.0–1.0 relevance score based on keyword overlap."""
    blob = f"{title} {abstract}".lower()
    if not keywords:
        return 0.5
    hits = 0
    denom = 0
    for kw in keywords:
        words = [w for w in kw.lower().split() if w]
        denom += max(len(words), 1)
        hits += sum(1 for w in words if w in blob)
    return round(min(1.0, hits / max(denom, 1)), 3)


def recency_score(published_iso: str | None) -> float:
    """Return 0.0–1.0 score favoring items published within the last 12 months."""
    if not published_iso:
        return 0.5
    try:
        pub = datetime.date.fromisoformat(published_iso)
    except ValueError:
        return 0.5
    today = datetime.date.today()
    age_days = (today - pub).days
    if age_days <= 0:
        return 1.0
    if age_days >= 365:
        return 0.0
    return round(1.0 - (age_days / 365), 3)


def combined_score(title: str, abstract: str, published_iso: str | None, keywords: list[str]) -> float:
    """Combine relevance and recency; both contribute 50%."""
    return round(0.5 * relevance_score(title, abstract, keywords) + 0.5 * recency_score(published_iso), 3)


# ---------------------------------------------------------------------------
# Fetchers
# ---------------------------------------------------------------------------
def fetch_arxiv_entries(categories: list[str]) -> list[dict[str, Any]]:
    """Fetch recent arXiv papers for the given categories using the official API."""
    entries: list[dict[str, Any]] = []
    try:
        import requests  # type: ignore
    except Exception as exc:
        LOG.warning("requests unavailable; cannot fetch arXiv (%s)", exc)
        return entries

    for cat in categories:
        url = f"https://export.arxiv.org/api/query?search_query=cat:{cat}&start=0&max_results=20&sortBy=submittedDate&sortOrder=descending"
        try:
            resp = requests.get(url, timeout=20)
            resp.raise_for_status()
        except Exception as exc:
            LOG.warning("arXiv fetch failed for %s: %s", cat, exc)
            continue

        xml = resp.text
        for entry_block in re.findall(r"<entry>(.*?)</entry>", xml, re.S):
            title = _xml_tag(entry_block, "title").replace("\n", " ").strip()
            summary = _xml_tag(entry_block, "summary").replace("\n", " ").strip()
            published = _xml_tag(entry_block, "published")[:10]
            id_url = _xml_tag(entry_block, "id").strip()
            authors = re.findall(r"<name>([^<]+)</name>", entry_block)
            if not id_url:
                continue
            entries.append({
                "title": title or id_url,
                "authors": ", ".join(authors) or "-",
                "date": published or datetime.date.today().isoformat(),
                "url": id_url,
                "abstract": summary,
                "source": f"arXiv:{cat}",
            })
    return entries


def _xml_tag(text: str, tag: str) -> str:
    m = re.search(rf"<{tag}[^>]*>(.*?)</{tag}>", text, re.S)
    return m.group(1) if m else ""


async def _crawl_one(src: str) -> str:
    """Fetch a single domain source with crawl4ai's AsyncWebCrawler."""
    try:
        from crawl4ai import AsyncWebCrawler  # type: ignore
    except Exception as exc:
        raise RuntimeError(f"crawl4ai unavailable: {exc}")
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url=src)
        return getattr(result, "markdown", "") or ""


def fetch_domain_sources(sources: list[str]) -> list[dict[str, Any]]:
    """Fetch markdown/text from authoritative domain sources using crawl4ai or requests."""
    entries: list[dict[str, Any]] = []
    today = datetime.date.today().isoformat()

    for src in sources:
        body = ""
        # Try crawl4ai first.
        try:
            body = asyncio.run(_crawl_one(src))
        except Exception as exc:
            LOG.debug("crawl4ai fetch failed for %s: %s", src, exc)
            # Fallback to requests.
            try:
                import requests  # type: ignore
                resp = requests.get(
                    src,
                    timeout=15,
                    headers={"User-Agent": "bushcraft-survival-guide/1.0"},
                )
                resp.raise_for_status()
                body = resp.text[:2000]
            except Exception as exc2:
                LOG.warning("Domain fetch failed for %s: crawl4ai=%s; requests=%s", src, exc, exc2)
                continue

        entries.append({
            "title": f"Domain update: {src.rstrip('/').rsplit('/', 1)[-1]}",
            "authors": "-",
            "date": today,
            "url": src,
            "abstract": body[:500],
            "source": "domain",
        })
    return entries


def fetch_websearch_entries(queries: list[str]) -> list[dict[str, Any]]:
    """
    Optional live web-search integration.

    This function is not wired to a hard-coded search API key. In production,
    configure an environment variable such as KNOWLEDGE_SEARCH_API_KEY and a
    search endpoint, or call this script from an agent that provides WebSearch
    results as a JSON file.
    """
    api_key = os.environ.get("KNOWLEDGE_SEARCH_API_KEY")
    if not api_key:
        LOG.info("No KNOWLEDGE_SEARCH_API_KEY set; skipping live web search.")
        return []

    endpoint = os.environ.get("KNOWLEDGE_SEARCH_ENDPOINT", "")
    if not endpoint:
        LOG.info("No KNOWLEDGE_SEARCH_ENDPOINT set; skipping live web search.")
        return []

    entries: list[dict[str, Any]] = []
    try:
        import requests  # type: ignore
    except Exception as exc:
        LOG.warning("requests unavailable for web search (%s)", exc)
        return entries

    for query in queries:
        try:
            resp = requests.get(
                endpoint,
                params={"q": query, "key": api_key, "num": 5},
                timeout=15,
            )
            resp.raise_for_status()
            data = resp.json()
            for item in data.get("items", []):
                entries.append({
                    "title": item.get("title", "Untitled"),
                    "authors": item.get("authors", "-"),
                    "date": item.get("date") or datetime.date.today().isoformat(),
                    "url": item.get("link", ""),
                    "abstract": item.get("snippet", "")[:500],
                    "source": "websearch",
                })
        except Exception as exc:
            LOG.warning("WebSearch fetch failed for '%s': %s", query, exc)
    return entries


# ---------------------------------------------------------------------------
# Append / persistence
# ---------------------------------------------------------------------------
def append_entries(
    brain_path: Path,
    entries: list[dict[str, Any]],
    keywords: list[str],
    min_score: float = 0.05,
    dry_run: bool = False,
) -> int:
    """Append scored, deduplicated entries to the brain file. Return count added."""
    if not brain_path.exists():
        LOG.error("Brain file not found: %s", brain_path)
        return 0

    text = brain_path.read_text(encoding="utf-8")
    seen = existing_hashes(text)
    today = datetime.date.today().isoformat()
    added = 0
    chunks: list[str] = []

    for e in entries:
        url = e.get("url", "")
        if not url:
            continue
        h = entry_hash(url)
        if h in seen:
            LOG.debug("Skipping duplicate: %s", url)
            continue
        score = combined_score(
            e.get("title", ""),
            e.get("abstract", ""),
            e.get("date"),
            keywords,
        )
        if score < min_score:
            LOG.debug("Skipping low-score entry (%.3f < %.3f): %s", score, min_score, url)
            continue
        seen.add(h)
        chunks.append(
            f"\n### [{today}] {e['title']}\n"
            f"- Authors: {e.get('authors', '-')}\n"
            f"- Venue/Source: {e.get('source', '-')}\n"
            f"- Link: {url}\n"
            f"- Key finding: {(e.get('abstract') or '')[:280]}\n"
            f"- Relevance score: {score}\n"
            f"<!--hash:{h}-->\n"
        )
        added += 1

    if added and not dry_run:
        with brain_path.open("a", encoding="utf-8") as f:
            f.write(f"\n<!-- crawl {today}: +{added} entries -->\n")
            f.write("".join(chunks))
    elif added and dry_run:
        LOG.info("DRY-RUN: would append %d entries.", added)
        for chunk in chunks:
            LOG.info(chunk.strip())

    LOG.info("Appended %d new entries to %s (dry_run=%s).", added, brain_path, dry_run)
    return added


# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------
def load_config(path: Path) -> dict[str, Any]:
    """Load optional JSON config overriding defaults."""
    if not path.exists():
        return {}
    try:
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as exc:
        LOG.warning("Failed to load config %s: %s", path, exc)
        return {}


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Update the bushcraft-survival-guide knowledge brain.",
    )
    parser.add_argument("--brain", type=Path, default=DEFAULT_BRAIN, help="Path to SECOND-KNOWLEDGE-BRAIN.md")
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG, help="Path to optional JSON config")
    parser.add_argument("--dry-run", action="store_true", help="Fetch and score but do not write to brain")
    parser.add_argument("--min-score", type=float, default=0.05, help="Minimum combined score to append")
    parser.add_argument("--verbose", action="store_true", help="Enable debug logging")
    args = parser.parse_args(argv)

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="[%(name)s] %(levelname)s: %(message)s",
    )

    config = load_config(args.config)

    categories = config.get("arxiv_categories", ARXIV_CATEGORIES)
    domain_sources = config.get("domain_sources", DOMAIN_SOURCES)
    queries = config.get("search_queries", SEARCH_QUERIES)

    LOG.info("Starting knowledge update for bushcraft-survival-guide ...")
    entries: list[dict[str, Any]] = []

    entries.extend(fetch_arxiv_entries(categories))
    entries.extend(fetch_domain_sources(domain_sources))
    entries.extend(fetch_websearch_entries(queries))

    if not entries:
        LOG.info("No entries fetched; exiting without changes.")
        return 0

    added = append_entries(args.brain, entries, queries, min_score=args.min_score, dry_run=args.dry_run)
    LOG.info("Done; %d new entries added.", added)
    return 0


if __name__ == "__main__":
    sys.exit(main())
