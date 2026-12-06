# SCRIPT: run_rules.py
"""Run every rule in ../tools/checks/rules against historical pull request heads. Usage (from any directory):
   python3 run_rules.py <path-to-git-repo> [rule_file ...]
Prints one row per (rule, case): PASS or FAIL with the first FAIL line."""
import glob, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
rules_dir = os.environ.get("RULES_DIR") or os.path.join(here, "..", "tools", "checks", "rules")
repo = sys.argv[1]
rules = [os.path.abspath(r) for r in sys.argv[2:]] or sorted(glob.glob(os.path.join(rules_dir, "rule_*.py")))
cases = [l.rstrip("\n").split("\t") for l in open(os.path.join(here, "history_cases.tsv")) if l.strip() and not l.startswith("#")]
env = dict(os.environ, PYTHONPATH=rules_dir)
for r in rules:
    print(f"== {os.path.basename(r)}")
    passed = []
    for label, base, head, note in cases:
        p = subprocess.run(["python3", r, base, head], cwd=repo, env=env, capture_output=True, text=True)
        first = next((l for l in p.stdout.splitlines() if l.startswith("FAIL")), "")
        if p.returncode not in (0, 1):
            first = "ERROR " + p.stderr.strip().splitlines()[-1][:150]
        if p.returncode:
            print(f"  FAIL  {label:24s} {first[:260]}")
        else:
            passed.append(label)
    print("  pass:", ", ".join(passed))
