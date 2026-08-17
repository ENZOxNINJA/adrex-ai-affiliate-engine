#!/usr/bin/env python3
"""Score product candidates using the initial ADREX weighted model."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "products.csv"
OUTPUT = ROOT / "data" / "scored_products.csv"


def clamp(value, low=0, high=5):
    return max(low, min(high, value))


def product_score(row):
    rating = float(row.get("rating") or 0)
    reviews = int(row.get("review_count") or 0)
    video = float(row.get("video_potential") or 0)
    competition = float(row.get("competition") or 3)
    commission = float(row.get("commission_myr") or 0)

    demand = 5 if reviews >= 1000 else 4 if reviews >= 300 else 3 if reviews >= 50 else 2
    economics = 5 if commission >= 10 else 4 if commission >= 5 else 3 if commission >= 2 else 2
    trust = 5 if rating >= 4.7 else 4 if rating >= 4.4 else 3 if rating >= 4.0 else 2
    competition_score = 5 - clamp(competition)

    return round(
        demand / 5 * 25
        + economics / 5 * 20
        + 3 / 5 * 15
        + video / 5 * 15
        + trust / 5 * 10
        + 3 / 5 * 5
        + competition_score / 5 * 5
        + 3 / 5 * 5,
        2,
    )


def recommendation(score):
    if score >= 80:
        return "PRODUCE"
    if score >= 70:
        return "TEST"
    if score >= 60:
        return "WATCH"
    return "IGNORE"


def main():
    with INPUT.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    if not rows:
        raise SystemExit("No products found")

    for row in rows:
        score = product_score(row)
        row["score"] = score
        row["status"] = recommendation(score)

    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"Scored {len(rows)} products -> {OUTPUT}")


if __name__ == "__main__":
    main()
