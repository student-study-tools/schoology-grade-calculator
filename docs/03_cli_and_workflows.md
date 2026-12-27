# CLI reference, dataset schemas, and workflows

Technical documentation for `schoology-grade-calculator` (`tools/gpa_whatif_calc.py` and `data/`).

## Running `gpa_whatif_calc.py`

```bash
python3 tools/gpa_whatif_calc.py --current 88.5 --target 90 --final-weight 20 --ap-grades "A,A,B+"
```

Options:
- `--current`: Positional or optional input argument
- `--target`: Positional or optional input argument
- `--final-weight`: Positional or optional input argument
- `--ap-grades`: Optional comma-separated AP grades for 5.0 check, e.g. A,A,B+

All scripts use Python 3.9+ standard library modules only.

## Dataset schemas

- `data/01_schoology_districts.csv` (50 rows): `district_name, state, gpa_scale, weighting_note`
- `data/02_ap_courses_gpa.csv` (38 rows): `course_name, department, typical_ap_weight, exam_structure, college_credit_equivalent`

## Browser extension

For 1-click use inside Chrome tabs without running terminal scripts, install [Grade Pro for Schoology](https://chromewebstore.google.com/detail/eamnkbmhdhjdopbkbdkpcoaomanohccg?utm_source=github&utm_medium=docs&utm_campaign=schoology-grade-calculator) from the Chrome Web Store.