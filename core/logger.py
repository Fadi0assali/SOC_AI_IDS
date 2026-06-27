import time
from pathlib import Path

LOG_DIR = Path(__file__).resolve().parent.parent / "logs"
LOG_PATH = LOG_DIR / "alerts.log"


def log(meta, pred, risk):
    msg = ""

    if pred == 1:
        msg = f" ATTACK {meta['src']} → {meta['dst']} | risk={risk}%"
    else:
        msg = f" NORMAL {meta['src']} → {meta['dst']} | risk={risk}%"

    print(msg)

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write(f"{time.ctime()} | {msg}\n")