#!/usr/bin/env python3
"""Calculate basic affiliate performance metrics from content_metrics.csv."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "content_metrics.csv"


def main():
    with INPUT.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    for row in rows:
        views = float(row.get("views") or 0)
        clicks = float(row.get("clicks") or 0)
        orders = float(row.get("orders") or 0)
        commission = float(row.get("commission_myr") or 0)
        ctr = clicks / views if views else 0
        cvr = orders / clicks if clicks else 0
        epc = commission / clicks if clicks else 0
        rpm = commission / views * 1000 if views else 0
        print(
            row.get("video_id") or "(no video id)",
            f"CTR={ctr:.4%}",
            f"CVR={cvr:.4%}",
            f"EPC=RM{epc:.2f}",
            f"RPM=RM{rpm:.2f}",
        )


if __name__ == "__main__":
    main()
