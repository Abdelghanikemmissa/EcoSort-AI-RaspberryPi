"""Enregistrement des résultats dans un fichier CSV."""
import csv
from datetime import datetime
from pathlib import Path
HISTORY_FILE = Path(__file__).with_name("history.csv")
def log_result(waste_class, confidence, decision):
    exists = HISTORY_FILE.exists()
    with HISTORY_FILE.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not exists:
            writer.writerow(["timestamp", "class", "confidence", "decision"])
        writer.writerow([datetime.now().isoformat(timespec="seconds"),
                         waste_class, confidence, decision])
