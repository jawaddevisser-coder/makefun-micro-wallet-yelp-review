# Local check — wallet-yelp-review

Grader-style test run locally on 2026-12-13:

- Copied the entry directory to a fresh temp folder.
- Made the copy read-only: files `0444`, folders `0555`.
- Ran `main.py` as user `nobody` from `cwd=/`, twice, with
  `MAKEFUN_OUTPUT_DIR` pointing at the same writable temp output folder.
- Run 1: exit 0. Run 2: exit 0.
- `entry.txt` after both runs: byte-identical (`cmp` clean), same
  sha256 `6ef366498dfddade0fb35dcc13ad7b9573740cf9cde644157d453ca02c5ddb79`.
- Output: 191 characters (201 UTF-8 bytes; the five star glyphs are
  3 bytes each), a single line with no trailing newline, within the
  1–199 character gate.
- `entry.txt` mode: `644`.
- Temp folder removed after the test.

Final line:

★☆☆☆☆ Would not be sat on again: five years funding a $39/mo January gym he visits only by direct debit, plus a 2:13 a.m. $61 candle called 'Savings.' I love him, but I'm mostly receipts now.
