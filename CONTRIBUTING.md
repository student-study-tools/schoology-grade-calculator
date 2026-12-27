# Contributing to schoology-grade-calculator

Pull requests and issue reports that add missing entries or fix outdated details are welcome.

1. Keep `data/*.csv` column headers intact.
2. Keep `tools/` scripts standard-library Python 3.9+ only.
3. Verify locally before opening a PR:

```bash
python3 tools/gpa_whatif_calc.py --current 88.5 --target 90 --final-weight 20 --ap-grades "A,A,B+"
```