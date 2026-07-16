import json
from pathlib import Path


def _load():
    return json.loads(Path("/app/report.json").read_text())


def test_report_exists():
    # Criterion 1: /app/report.json exists
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_is_valid_json():
    # Criterion 1: the output is a JSON object
    data = _load()
    assert isinstance(data, dict), "report.json is not a JSON object"


def test_total_requests():
    # Criterion 2: total_requests is the total number of log entries
    data = _load()
    assert data.get("total_requests") == 6, (
        f"expected total_requests=6, got {data.get('total_requests')}"
    )


def test_unique_ips():
    # Criterion 3: unique_ips is the number of distinct client IP addresses
    data = _load()
    assert data.get("unique_ips") == 3, (
        f"expected unique_ips=3, got {data.get('unique_ips')}"
    )


def test_top_path():
    # Criterion 4: top_path is the URL path that appears most often
    data = _load()
    assert data.get("top_path") == "/index.html", (
        f"expected top_path='/index.html', got {data.get('top_path')}"
    )