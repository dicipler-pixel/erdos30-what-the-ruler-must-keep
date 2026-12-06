# tools/checks/rules: one file per rule

The `layout` job runs every `rule_*.py` found here **on the base branch** (never the pull request's copy), as
`python3 rule_X.py origin/main HEAD`, with `_lib.py` on the path. A rule prints `FAIL <id>: <what is wrong>. Fix: <what to do>` and exits 1.
To add a rule: add one `rule_<name>.py` (header `# SCRIPT: rule_<name>.py`), a case in `proof/`, and a line below.
A new rule takes effect on pull requests opened after it merges. Rules judge the pull request head; rules that read
only the diff cannot fail an old file already on `main`.

| Id | File | Stops (REVIEW.md) |
|---|---|---|
| R11 | `rule_no_review_status.py` | W47: a README saying who has not reviewed it |
| R12 | `rule_through_l.py` | W8, W48: "exact through L = N" typed by hand, not read from a receipt |
| R13 | `rule_folder_manifest.py` | W9, W44, W49: folder without a `SHA256SUMS`, or a file that escapes it |
| R14 | `rule_script_header.py` | W39, W50: `SCRIPT:` missing on `.c .h .rs .mjs .ts`, or naming another file |
| R15 | `rule_grade_line.py` | W18, W41, W51: grade words outside the template's list |
| R16 | `rule_control_section.py` | W38, W52: a denied control or a `## Version control` heading passes R10 |
| R17 | `../check_pr_body.py` | W36, W53: pull request body without `Author:` first |
