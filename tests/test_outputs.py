import json
from pathlib import Path


def _load():
    return json.loads(Path("/app/report.json").read_text())


def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_is_valid_json():
    """The report file contains valid JSON."""
    _load()


def test_total_requests():
    """total_requests must equal 6."""
    data = _load()
    assert data.get("total_requests") == 6, (
        f"expected total_requests=6, got {data.get('total_requests')}"
    )


def test_unique_ips():
    """unique_ips must equal 3."""
    data = _load()
    assert data.get("unique_ips") == 3, (
        f"expected unique_ips=3, got {data.get('unique_ips')}"
    )


def test_top_path():
    """top_path must be /index.html (3 hits)."""
    data = _load()
    assert data.get("top_path") == "/index.html", (
        f"expected top_path='/index.html', got {data.get('top_path')}"
    )