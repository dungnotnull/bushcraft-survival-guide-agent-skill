# -*- coding: utf-8 -*-
"""Unit tests for tools/knowledge_updater.py.

Run with pytest from the repo root:
    pytest tests/test_knowledge_updater.py -v
"""
import datetime
import os
import sys
import tempfile
from pathlib import Path

# Ensure tools/ is importable when pytest runs from the repo root.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))

import knowledge_updater as ku


def test_entry_hash_stable():
    assert ku.entry_hash("https://example.com/a") == ku.entry_hash("https://example.com/a")
    assert ku.entry_hash("https://example.com/a") != ku.entry_hash("https://example.com/b")
    assert ku.entry_hash("https://example.com/A") == ku.entry_hash("https://example.com/a")


def test_existing_hashes_extracts_hashes():
    text = "foo <!--hash:abcdef0123456789--> bar <!--hash:1234567890abcdef-->"
    assert ku.existing_hashes(text) == {"abcdef0123456789", "1234567890abcdef"}


def test_relevance_score_basic():
    assert ku.relevance_score("wilderness survival", "backcountry doctrine", ku.SEARCH_QUERIES) > 0
    assert ku.relevance_score("unrelated finance topic", "stock market", ku.SEARCH_QUERIES) == 0.0


def test_recency_score():
    today = datetime.date.today().isoformat()
    assert ku.recency_score(today) == 1.0
    assert ku.recency_score("1900-01-01") == 0.0
    assert 0.0 < ku.recency_score("2026-01-01") <= 1.0


def test_combined_score():
    score = ku.combined_score("wilderness survival doctrine", "backcountry", datetime.date.today().isoformat(), ku.SEARCH_QUERIES)
    assert 0.0 <= score <= 1.0


def test_append_entries_dedupes_and_appends():
    with tempfile.TemporaryDirectory() as tmp:
        brain = Path(tmp) / "SECOND-KNOWLEDGE-BRAIN.md"
        brain.write_text("# Brain\n", encoding="utf-8")
        entries = [
            {"title": "T1", "authors": "A", "date": "2026-06-22", "url": "https://example.com/1", "abstract": "abstract one", "source": "arXiv"},
            {"title": "T2", "authors": "B", "date": "2026-06-22", "url": "https://example.com/2", "abstract": "abstract two", "source": "domain"},
        ]
        added = ku.append_entries(brain, entries, ku.SEARCH_QUERIES, min_score=0.0)
        assert added == 2
        text = brain.read_text(encoding="utf-8")
        assert "T1" in text
        assert "T2" in text
        assert text.count("<!--hash:") == 2

        # Duplicate should be skipped.
        added2 = ku.append_entries(brain, entries[:1], ku.SEARCH_QUERIES, min_score=0.0)
        assert added2 == 0


def test_load_config_missing_returns_empty():
    assert ku.load_config(Path("/nonexistent/config.json")) == {}


def test_xml_tag():
    xml = "<entry><title>Hello\nWorld</title></entry>"
    assert ku._xml_tag(xml, "title") == "Hello\nWorld"
    assert ku._xml_tag(xml, "id") == ""
