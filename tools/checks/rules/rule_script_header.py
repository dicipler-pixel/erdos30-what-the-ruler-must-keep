# SCRIPT: rule_script_header.py
"""R14 script-header (REVIEW.md W39): every added or modified .py .js .mjs .ts .cpp .c .h .rs .sh file carries
`SCRIPT: <name>` within its first 5 lines, and the name is not the filename of a *different* file in the repository.
The older layout rule R3 covers only .py .js .cpp .sh and accepts any name, so `replay_search.sh` could say
`# SCRIPT: replay.sh` (the wrapper next to it) and a reader would run the wrong file. Descriptive names such as
`DOT_UNIT_GAP_CENTER` stay legal (CONTRIBUTING rule 3). Lean files stay exempt, as in R3."""
import re
from _lib import run

EXT = (".py", ".js", ".mjs", ".ts", ".cpp", ".c", ".h", ".rs", ".sh")
# The directive must be the contents of a real comment, not a substring in
# NOTSCRIPT, a string, or other prose. Support line and block-comment forms.
HEADER = re.compile(r"^\s*(?:#|//|/\*+|\*)\s*SCRIPT:\s*([^\s*]+)\s*(?:\*/)?\s*$")


def rule(c):
    tree = c.tree()
    basenames = {t.rsplit("/", 1)[-1] for t in tree}
    for p in c.touched():
        if not p.endswith(EXT) or p.startswith(("archive/", "samwise/")):
            continue
        base = p.rsplit("/", 1)[-1]
        head = (c.text(p) or "").splitlines()[:5]
        names = [m.group(1) for line in head if (m := HEADER.match(line))]
        if not names:
            yield "FAIL", f"{p} has no `SCRIPT: NAME` line in its first 5 lines. Fix: add `# SCRIPT: {base}` (`// ` for C-like files)."
            continue
        if len(set(names)) > 1:
            yield "FAIL", f"{p} has conflicting `SCRIPT:` declarations ({', '.join(names)}). Fix: keep one consistent source name."
        for name in names:
            if name != base and name in basenames:
                yield "FAIL", f"{p} says `SCRIPT: {name}`, which is the name of a different file. Fix: change it to `SCRIPT: {base}`."

run("R14 script-header", rule)
