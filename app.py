"""VANGUARD — Streamlit Application Launcher.

Launch command:
    streamlit run app.py
"""

import sys
from pathlib import Path

# Ensure local src/ directory is on sys.path
SRC_DIR = Path(__file__).resolve().parent / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from vanguard.app.dashboard import main

if __name__ == "__main__":
    main()
