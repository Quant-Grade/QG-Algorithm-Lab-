"""Quant-Grade / Algorithm Lab | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path
from fractions import Fraction


def evaluate(baseline, candidate, accuracy_delta):
    matched = set(baseline) == set(candidate)
    rows = [
        ("Accuracy change", f"{accuracy_delta:+} points", accuracy_delta > 0),
        ("Matched blocks", f"{len(set(baseline) & set(candidate))} shared", matched),
    ]
    if not matched or len(baseline) < 3:
        return "Need paired data", rows
    diff = [Fraction(candidate[k]) - Fraction(baseline[k]) for k in baseline]
    mean = sum(diff) / len(diff)
    floor = min((sum(diff)-d)/(len(diff)-1) for d in diff)
    rows.extend([
        ("Mean utility change", f"{float(mean):+.3f}", mean > 0),
        ("Worst omission", f"{float(floor):+.3f}", floor > 0),
    ])
    if mean <= 0:
        return "Keep baseline", rows
    return ("Further study" if floor > 0 else "Fragile gain"), rows


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
