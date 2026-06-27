import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from gui.dashboard import append_demo_alerts, read_recent_alerts


def test_demo_alerts_are_written_and_read(tmp_path):
    log_file = tmp_path / "alerts.log"
    append_demo_alerts(log_file, count=3)
    lines = read_recent_alerts(log_file, limit=10)

    assert len(lines) == 3
    assert all("ATTACK" in line or "NORMAL" in line for line in lines)
