import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Expected values computed from the fixed input log (environment/access.log):
# 6 request lines, 3 distinct client IPs (192.168.0.1, 192.168.0.2, 10.0.0.5),
# and /index.html requested 3 times — more than any other path.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def load_report():
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and contains a single valid JSON object."""
    assert REPORT.exists(), "no /app/report.json found"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_report_has_exactly_the_required_keys():
    """Criterion 2: the object has exactly total_requests, unique_ips, top_path."""
    data = load_report()
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"unexpected key set: {sorted(data.keys())}"
    )


def test_total_requests_value():
    """Criterion 3: total_requests is an integer equal to the number of requests in the log."""
    data = load_report()
    assert isinstance(data["total_requests"], int), "total_requests must be an integer"
    assert data["total_requests"] == EXPECTED_TOTAL_REQUESTS


def test_unique_ips_value():
    """Criterion 4: unique_ips is an integer equal to the number of distinct client IPs."""
    data = load_report()
    assert isinstance(data["unique_ips"], int), "unique_ips must be an integer"
    assert data["unique_ips"] == EXPECTED_UNIQUE_IPS


def test_top_path_value():
    """Criterion 5: top_path is a string equal to the most frequently requested path."""
    data = load_report()
    assert isinstance(data["top_path"], str), "top_path must be a string"
    assert data["top_path"] == EXPECTED_TOP_PATH
