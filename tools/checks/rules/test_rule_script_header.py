# SCRIPT: test_rule_script_header.py
"""R14 regressions through the merged run_rules.sh, not just helper calls.

Run from the repository root: python3 tools/checks/rules/test_rule_script_header.py
Every fixture is a fresh repository whose trusted base contains R14 and _lib.py.
"""
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
RULE = HERE / "rule_script_header.py"
LIB = HERE / "_lib.py"
RUNNER = HERE.parent / "run_rules.sh"

CASES = []


def case(label, path, text, accepted):
    CASES.append((label, path, text, accepted))


for ext in (".py", ".js", ".mjs", ".ts", ".cpp", ".c", ".h", ".rs", ".sh"):
    marker = "#" if ext in (".py", ".sh") else "//"
    case(f"missing header {ext}", f"submissions/sample/probe{ext}", "payload\n", False)
    case(f"valid header {ext}", f"submissions/sample/probe{ext}",
         f"{marker} SCRIPT: probe{ext}\npayload\n", True)

case("Unicode headerless café.sh", "submissions/sample/café.sh", "#!/bin/sh\n", False)
case("Unicode matching café.sh", "submissions/sample/café.sh",
     "#!/bin/sh\n# SCRIPT: café.sh\n", True)
case("wrong existing repository filename", "submissions/sample/audit.c",
     "// SCRIPT: main.c\n", False)
case("NOTSCRIPT is not a declaration", "submissions/sample/audit.c",
     "// NOTSCRIPT: demo\n", False)
case("embedded prose token", "submissions/sample/audit.c",
     "// an example containing SCRIPT: audit.c is not a header\n", False)
case("embedded string token", "submissions/sample/audit.c",
     "const char *s = \"// SCRIPT: audit.c\";\n", False)
case("conflicting second existing filename", "submissions/sample/audit.c",
     "// SCRIPT: audit.c\n// SCRIPT: main.c\n", False)
case("conflicting descriptive second declaration", "submissions/sample/audit.c",
     "// SCRIPT: audit.c\n// SCRIPT: OTHER_SOURCE\n", False)
case("valid descriptive name", "submissions/sample/audit.c",
     "// SCRIPT: DOT_UNIT_GAP_CENTER\n", True)
case("valid block comment", "submissions/sample/audit.c",
     "/* SCRIPT: audit.c */\n", True)
case("valid block-comment continuation", "submissions/sample/audit.c",
     "/* source identity\n * SCRIPT: audit.c\n */\n", True)
case("declaration after first five lines", "submissions/sample/audit.c",
     "\n\n\n\n\n// SCRIPT: audit.c\n", False)
case("Lean remains exempt", "submissions/sample/Proof.lean",
     "theorem ok : True := True.intro\n", True)
case("modified existing script still checked", "main.c", "int main(void) { return 0; }\n", False)


def git(repo, *args):
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)


def run_case(label, relative, text, accepted):
    with TemporaryDirectory() as tmp:
        repo = Path(tmp)
        rules = repo / "tools/checks/rules"
        rules.mkdir(parents=True)
        shutil.copyfile(RULE, rules / RULE.name)
        shutil.copyfile(LIB, rules / LIB.name)
        (repo / "main.c").write_text("// SCRIPT: main.c\nint main(void) { return 0; }\n", encoding="utf-8")
        git(repo, "init", "-q")
        git(repo, "config", "user.name", "Fixture")
        git(repo, "config", "user.email", "fixture@example.invalid")
        git(repo, "add", ".")
        git(repo, "commit", "-qm", "trusted base")
        git(repo, "branch", "-M", "main")
        git(repo, "checkout", "-qb", "candidate")

        target = repo / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        git(repo, "add", ".")
        git(repo, "commit", "-qm", "candidate")
        (repo / "rt").mkdir()
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "RUNNER_TEMP": str(repo / "rt")}
        result = subprocess.run(
            ["bash", str(RUNNER), "main", "HEAD"], cwd=repo, env=env,
            capture_output=True, text=True, encoding="utf-8")
        combined = result.stdout + result.stderr
        if accepted:
            assert result.returncode == 0 and "R14 script-header PASS" in result.stdout, (label, result)
        else:
            assert result.returncode != 0 and "FAIL R14 script-header:" in result.stdout, (label, result)
        assert "Traceback" not in combined, (label, result)
        print(f"ok   {label}: runner exit {result.returncode}")


def main():
    for args in CASES:
        run_case(*args)
    print(f"PASS test_rule_script_header.py ({len(CASES)} runner fixtures)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
