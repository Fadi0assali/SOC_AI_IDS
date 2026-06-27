import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

print("""
====================
 SOC AI IDS SYSTEM
====================
1 - Build Model (auto)
2 - Run IDS (Live)
3 - Dashboard
""")

c = input("Choice: ").strip()

if c == "1":
    subprocess.run([sys.executable, str(ROOT / "ml" / "auto_model_builder.py")], cwd=ROOT)

elif c == "2":
    subprocess.run([sys.executable, "-m", "core.sniffer"], cwd=ROOT)

elif c == "3":
    subprocess.run([sys.executable, "-m", "streamlit", "run", str(ROOT / "gui" / "dashboard.py")], cwd=ROOT)