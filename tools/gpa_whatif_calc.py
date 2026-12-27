#!/usr/bin/env python3
"""What-If Final Exam score & weighted/unweighted GPA helper."""

import argparse

POINTS = {"A": 4.0, "A-": 3.7, "B+": 3.3, "B": 3.0, "B-": 2.7, "C+": 2.3, "C": 2.0, "D": 1.0, "F": 0.0}


def main() -> int:
    parser = argparse.ArgumentParser(description="Calculate needed final exam score for a target class grade.")
    parser.add_argument("--current", type=float, required=True, help="Current class grade % (e.g. 88.5)")
    parser.add_argument("--target", type=float, required=True, help="Target final class grade % (e.g. 90)")
    parser.add_argument("--final-weight", type=float, required=True, help="Final exam weight % (e.g. 20)")
    parser.add_argument("--ap-grades", default="", help="Optional comma-separated AP grades for 5.0 check, e.g. A,A,B+")
    args = parser.parse_args()

    w = args.final_weight / 100.0
    needed = (args.target - args.current * (1.0 - w)) / w
    print(f"Current Grade: {args.current:.2f}% | Target: {args.target:.2f}% | Final Weight: {args.final_weight:.0f}%")
    print(f"Score Needed on Final Exam: {needed:.2f}%")
    if needed > 100:
        print("Note: Over 100% needed — consider extra credit or check category weights.")

    if args.ap_grades:
        grades = [g.strip().upper() for g in args.ap_grades.split(",") if g.strip() in POINTS]
        if grades:
            unweighted = sum(POINTS[g] for g in grades) / len(grades)
            weighted = sum(min(5.0, POINTS[g] + 1.0) for g in grades) / len(grades)
            print(f"\nAP GPA Check ({', '.join(grades)}): Unweighted {unweighted:.2f} / 4.0 | Weighted {weighted:.2f} / 5.0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
