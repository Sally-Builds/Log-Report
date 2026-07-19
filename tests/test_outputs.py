import json
import re
from collections import Counter
from pathlib import Path

REPORT_PATH = Path("/app/out.json")
LOG_PATH = Path("/app/access.log")

LOG_LINE_RE = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[[^\]]+\] "(?P<method>\S+) (?P<path>\S+) \S+" (?P<status>\d+) (?P<size>\S+)'
)


def _parse_log():
    ips = []
    paths = []
    with LOG_PATH.open() as f:
        for line in f:
            m = LOG_LINE_RE.match(line)
            if not m:
                continue
            ips.append(m.group("ip"))
            paths.append(m.group("path"))
    return ips, paths


def test_report_exists():
    assert REPORT_PATH.exists(), "no out.json found at /app/out.json"


def test_report_is_valid_json():
    json.loads(REPORT_PATH.read_text())


def test_total_requests_correct():
    ips, paths = _parse_log()
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("total_requests") == len(paths), (
        f"expected total_requests={len(paths)}, got {data.get('total_requests')}"
    )


def test_unique_ips_correct():
    ips, _ = _parse_log()
    data = json.loads(REPORT_PATH.read_text())
    expected = len(set(ips))
    assert data.get("unique_ips") == expected, (
        f"expected unique_ips={expected}, got {data.get('unique_ips')}"
    )


def test_top_path_correct():
    _, paths = _parse_log()
    expected_top = Counter(paths).most_common(1)[0][0]
    data = json.loads(REPORT_PATH.read_text())
    assert data.get("top_path") == expected_top, (
        f"expected top_path={expected_top!r}, got {data.get('top_path')!r}"
    )