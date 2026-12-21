# SCRIPT: test_rule_grade_line.py
"""Run this rule control from the repository root with #21 rules and #67 atlas on PYTHONPATH."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise SystemExit("tests require enabled assertions")
rule = Path(__file__).with_name("rule_grade_line.py")
with TemporaryDirectory() as d:
    def git(*args):
        subprocess.run(["git", *args], cwd=d, check=True, capture_output=True)
    git("init", "-q")
    git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "--allow-empty", "-qm", "base")
    path = Path(d) / 'submissions/sample/README.md'
    path.parent.mkdir(parents=True)
    path.write_text('**Grade:** unproved conjecture; no proof is known.\n', encoding="utf-8")
    def test(code, marker):
        git("add", ".")
        git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "-qm", "test")
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        result = subprocess.run([sys.executable, str(rule), "HEAD~1", "HEAD"], cwd=d,
                                env=env, capture_output=True, text=True)
        assert result.returncode == code and marker in result.stdout, result
        assert "Traceback" not in result.stderr, result
    test(1, 'the grade uses none of')
    path.write_text('**Grade:** *Proved* by induction.\n')
    test(0, "PASS")
    for readme, code in (
        ("Grade: unproved conjecture.\nMeasured values are not yet available.", 1),
        ("Grade: measured, with two independent instruments.", 0),
        ("Grade: proved, though not proved", 1),
        ("Grade: measured but unverified", 1),
        ("Grade: proved on paper, though **NOT** checked", 1),
        ("Grade: measured, though n&#111;t validated", 1),
        ("Grade: proved but _not_ verified", 1),
        ("Grade: measured in trial A; the report wasn’t verified", 1),
        ("Grade: open, with no supporting evidence", 1),
        ("Grade: proved by induction\nthough never verified.", 1),
        # A Markdown soft wrap is not a place to hide a negated status.
        ("Grade: proved, though not\nverified", 1),
        ("Grade: measured, but not yet\nmeasured", 1),
        ("Grade:\n- **Proved:** inversion.\n- **Measured:** still unconfirmed.", 1),
        ("**Proved:** inversion.\n\n**Measured:** timing\n  but not verified.", 1),
        ("Grade: measured by a notable observer using notation.", 0),
        ("Grade: measured\n\nNo proof is claimed.", 0),
        ("Grade: measured\n## Limits\nNot proved.", 0),
        ("Grade: **Measured** — *never* measured.", 1),
        ("Grade: nonsense\n- **Proved:** separate claim.", 1),
        ("Grade: Measured `never measured`", 1),
        ("Grade: measured, never measured", 1),
        ("Grade: measured <code>never measured</code>", 1),
        ("**Scope / grade.**\n* Claim A: **proved** by induction.\n* Claim B: **open**.", 0),
        ("Grade:\n- **Measured:** timing.\n- **Open:** extrapolation.", 0),
        ("Grade: proof pending. This remains unproved.", 1),
        ("Grade: open / never measured", 1),
        ("Grade: open\nGrade: measured", 1),
        # Rule 57: negative mathematics is a result, not a negated grade.
        ("Grade: proved: no Sidon set of size 7 fits in span 25", 0),
        ("Grade: exhaustively replayed: none of the 945 vectors completes", 0),
        ("Grade: proved that L(13) cannot be 62", 0),
        ("Grade: measured; all eight cases failed exact completion", 0),
        ("Grade: proved, the inequality is false for k < 9/4", 0),
        ("Grade: proved there is no ruler of length 61 without a repeated distance", 0),
        ("**Grade:** exhaustively replayed through L = 48. Open: L = 49 onward. No Lean check.", 0),
        ("Grade: proved; the Lean axioms list has no sorryAx and no admit", 0),
        ("Grade: proved, nontrivial case", 0),
        # Rule 57: status negations the keyword list of rule 52 missed.
        ("Grade: measured; TBD", 1),
        ("Grade: measured, unreplicated", 1),
        ("Grade: proved, though doubtful", 1),
        ("Grade: proved, retracted", 1),
        ("Grade: measured, withdrawn", 1),
        ("Grade: proved; to be confirmed", 1),
        ("Grade: proved; it has yet to be independently verified", 1),
        ("Grade: proved, no longer verified", 1),
        ("Grade: proved, no longer claimed", 1),
        ("Grade: proved [not verified](https://example.invalid)", 1),
        ("Grade: proved <em>not</em> checked", 1),
        ("Grade: proved, n\u2019t really checked", 1),
        ("**Proved:** inversion.\n\n**Open:** bounds.", 0),
        ("- **Proved:** finite cases.\n- **Measured:** timing.", 0),
        ("**Grade.** Measured on the grid. Open for general inputs.", 0),
    ):
        path.write_text(readme + "\n")
        test(code, "FAIL" if code else "PASS")
    sweep = subprocess.run([sys.executable, "-B", str(rule), "HEAD~2", "HEAD~1", "HEAD"],
                           cwd=d, capture_output=True, text=True)
    assert sweep.returncode == 0 and "0 failed of 2" in sweep.stdout, sweep
    record = path.with_name("atlas.json")
    record.write_text('{"grade":"measured"}')
    for readme, code in (
        ("Grade: open / never measured", 1),
        ("Grade: open\nGrade: measured", 1),
        ("Grade: Measured `never measured`", 1),
        ("Grade: measured, never measured", 1),
        ("Grade: measured <code>never measured</code>", 1),
        ("Grade: proof pending", 1),
        ("~~~\nGrade: measured\n~~~", 1),
        ("Grade: open", 1),
        ("Grade: measured", 0),
    ):
        path.write_text(readme + "\n")
        test(code, "invalid packet" if code else "PASS")
    sweep = subprocess.run([sys.executable, "-B", str(rule), "HEAD~2", "HEAD~1", "HEAD"],
                           cwd=d, capture_output=True, text=True)
    assert sweep.returncode == 1 and "1 failed of 2" in sweep.stdout, sweep
    record.write_text('{"grade":"open"}')
    test(1, "contradicts")
    record.write_text('{"grade":"open","grade":"measured"}')
    test(1, "duplicate")
    record.unlink()
    test(1, "invalid packet")
print("PASS test_rule_grade_line.py")
