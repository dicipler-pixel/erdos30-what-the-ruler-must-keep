# SCRIPT: grade_format.py
# Written by Samwise (branch samwise/structured-grades). Standalone; Python 3 standard library only.
"""Check the structured grade block described in tools/checks/GRADE-FORMAT.md.

Usage:
  python3 tools/checks/grade_format.py [--rev REV] [--require] PATH...
  python3 tools/checks/grade_format.py --dry-run [--rev REV] PATH...

A structured grade block is four kinds of consecutive plain lines, one job each:

  Grade: <label>            one token from LABELS, nothing else on the line
  Status: <state>           one token from STATUSES
  Evidence: <path>          relative path, inside the file's own folder; required unless Grade is open
  Note: <free text>         optional; the author's words; never read for meaning

Every result line names the file, the line and the rule:
  OK <path>
  NO-STRUCTURED-GRADE <path>
  FAIL <path>:<line>: <rule>: <plain reason>

Normal mode exits 1 if any file FAILs (and, with --require, if any file has no block).
--dry-run reports the same lines plus totals and always exits 0 (2 on a usage error).
Without --rev, files and evidence are read from the working tree; with --rev, both are
read from that git revision, so "Evidence exists" means "exists in the tree at that commit".
"""
import argparse
import os
import re
import subprocess
import sys

# DRAFT lists: Jeromie fixes these. See GRADE-FORMAT.md for where each came from.
LABELS = ("proved", "exhaustively-replayed", "computed-exhaustively", "measured", "open")
NEEDS_EVIDENCE = {"proved", "exhaustively-replayed", "computed-exhaustively", "measured"}
STATUSES = ("current", "superseded", "retracted", "under-review")

FIELDS = ("Grade", "Status", "Evidence", "Note")
TOKEN = re.compile(r"[a-z]+(?:-[a-z]+)*")
FIELD_LINE = re.compile(r"(?P<name>[A-Za-z]+)(?P<sep>\s*:)(?P<rest>.*)")
FENCE = re.compile(r" {0,3}(\x60{3,}|~{3,})")
DECOR = re.compile(r"^(?:\s*(?:>|[-*+]\s|\d+[.)]\s))*\s*|<[^>]*>|[*_\x60]+")
URL = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def fail(out, line, rule, reason):
    out.append((line, rule, reason))


def strip_decor(line):
    return DECOR.sub("", line).strip()


def regions(lines):
    """Yield (index, line, where) with where in {'text', 'fence', 'html'}."""
    fence = None
    comment = False
    pre = False
    for i, line in enumerate(lines):
        if fence:
            yield i, line, "fence"
            m = FENCE.match(line)
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not line[m.end():].strip():
                fence = None
            continue
        if comment or pre:
            yield i, line, "html"
            if comment and "-->" in line:
                comment = False
            if pre and re.search(r"</(?:pre|code|textarea)\s*>", line, re.I):
                pre = False
            continue
        m = FENCE.match(line)
        if m:
            fence = m.group(1)
            yield i, line, "fence"
            continue
        if "<!--" in line and "-->" not in line.split("<!--", 1)[1]:
            comment = True
            yield i, line, "text"
            continue
        if re.match(r"\s*<(?:pre|code|textarea)\b", line, re.I) and not re.search(r"</(?:pre|code|textarea)\s*>", line, re.I):
            pre = True
            yield i, line, "text"
            continue
        yield i, line, "text"


def field_of(line):
    """Return (name, rest) if the line looks like any field line, else None."""
    m = FIELD_LINE.fullmatch(line)
    if m and m.group("name").lower() in {f.lower() for f in FIELDS}:
        return m.group("name"), m.group("sep"), m.group("rest")
    return None


def check_field_syntax(out, n, line, expected):
    """Exact 'Name: value' with one space, no trailing space; returns the value or None."""
    got = field_of(line)
    name, sep, rest = got
    if name != expected:
        fail(out, n, "G5 field-syntax", f"field name must be spelled exactly '{expected}', found '{name}'")
        return None
    if sep != ":" or not rest.startswith(" ") or rest.startswith("  ") or rest.startswith(" \t"):
        fail(out, n, "G5 field-syntax", f"write '{expected}: value' with exactly one space after the colon")
        return None
    value = rest[1:]
    if value != value.rstrip():
        fail(out, n, "G5 field-syntax", f"trailing whitespace after the {expected} value")
        return None
    if not value:
        fail(out, n, "G5 field-syntax", f"empty {expected} value")
        return None
    return value


def check_token(out, n, value, field, allowed, rule):
    if TOKEN.fullmatch(value) and value in allowed:
        return value
    if re.search(r"\x60|<[^>]*>|[*_]", value):
        why = "markup (code span, HTML or emphasis) around or inside the value"
    elif TOKEN.fullmatch(value):
        why = f"'{value}' is not in the draft {field.lower()} list"
    elif TOKEN.fullmatch(value.lower()) and value.lower() in allowed:
        why = f"write '{value.lower()}' in lower case"
    else:
        first = re.match(r"[A-Za-z-]+", value)
        why = ("anything after the label is not allowed; put the author's words in a Note line"
               if first and first.group(0).lower() in allowed else f"'{value}' is not one token from the list")
    fail(out, n, rule, f"{why}; allowed: {', '.join(allowed)}")
    return None


def check_path(out, n, value, exists):
    if URL.match(value) or value.startswith("//"):
        fail(out, n, "G8 evidence-path", "Evidence must be a repository path, not a URL or drive path")
        return
    if value.startswith("/"):
        fail(out, n, "G8 evidence-path", "Evidence must be relative, not absolute")
        return
    if "\\" in value or re.search(r"\s", value) or re.search(r"[\x00-\x1f\x7f]", value):
        fail(out, n, "G8 evidence-path", "Evidence must use '/' separators with no spaces, backslashes or control characters")
        return
    if re.search(r"\x60|<[^>]*>|[*]|\[|\]", value):
        fail(out, n, "G8 evidence-path", "Evidence must be a bare path without markup or a link")
        return
    parts = value.split("/")
    if any(p == ".." for p in parts):
        fail(out, n, "G8 evidence-path", "Evidence must not use '..' (it may only point inside the file's own folder)")
        return
    if any(p in ("", ".") for p in parts):
        fail(out, n, "G8 evidence-path", "Evidence must be a normal path: no empty or '.' parts, no leading './' or trailing '/'")
        return
    status = exists(value)
    if status is not True:
        fail(out, n, "G9 evidence-exists", status or f"Evidence '{value}' does not exist")


def check_text(text, exists):
    """Return ('OK'|'FAIL'|'NONE', failures) for one file's text.

    exists(relpath) returns True, or a plain reason string when the evidence is missing.
    """
    out = []
    if text.startswith("\ufeff"):
        fail(out, 1, "G1 encoding", "file starts with a byte-order mark; save as UTF-8 without BOM")
        text = text[1:]
    raw = text.split("\n")
    crlf = {i for i, l in enumerate(raw) if l.endswith("\r")}
    lines = [l[:-1] if i in crlf else l for i, l in enumerate(raw)]
    where = {i: w for i, _, w in regions(lines)}
    starts = []
    for i, line in enumerate(lines):
        is_field = field_of(line)
        if is_field and is_field[0].lower() == "grade":
            if where[i] == "fence":
                continue  # a fenced example is documentation, not a grade
            if where[i] != "text":
                fail(out, i + 1, "G2 placement", "grade line inside an HTML comment or HTML block; it must be a visible plain line")
                continue
            starts.append(i)
        elif where[i] == "text" and not re.match(r" {4,}|\t", line):
            bare = strip_decor(line)
            if bare != line.rstrip() and re.fullmatch(r"(?i)grade\s*:\s*\S+", bare):
                fail(out, i + 1, "G2 placement", "grade line is decorated (indent, list, quote, bold, code or HTML); write it as a plain line at column 1")
    if not starts and not out:
        return "NONE", []
    if len(starts) > 1:
        for s in starts[1:]:
            fail(out, s + 1, "G3 one-block", f"second Grade line; a file has exactly one grade block (first at line {starts[0] + 1})")
    for s in starts[:1]:
        parse_block(out, lines, s, crlf, exists)
    out.sort()
    return ("FAIL" if out else "OK"), out


def parse_block(out, lines, s, crlf, exists):
    block = []
    i = s
    while i < len(lines) and lines[i].strip() != "":
        block.append(i)
        i += 1
    for j in block:
        if j in crlf:
            fail(out, j + 1, "G1 encoding", "CRLF line ending in the grade block; this format accepts LF only")
            return
    order = ["Grade", "Status", "Evidence", "Note"]
    seen = {}
    pos = 0
    values = {}
    for j in block:
        line = lines[j]
        f = field_of(line)
        if not f:
            prev = order[pos - 1] if pos else "Grade"
            fail(out, j + 1, "G5 field-syntax",
                 f"the {prev} value continues onto this line (or the block was not ended by a blank line); "
                 "each field is one line and the block ends at a blank line")
            continue
        name = next(x for x in FIELDS if x.lower() == f[0].lower())
        if name in seen:
            fail(out, j + 1, "G4 field-order", f"duplicate {name} field (first at line {seen[name]})")
            continue
        idx = order.index(name)
        if idx < pos:
            fail(out, j + 1, "G4 field-order", f"{name} is out of order; the order is Grade, Status, Evidence, Note")
            seen[name] = j + 1
            continue
        seen[name] = j + 1
        pos = idx + 1
        values[name] = (j + 1, check_field_syntax(out, j + 1, line, name))
    end = (block[-1] + 1) if block else s + 1
    if "Status" not in seen:
        fail(out, end, "G4 field-order", "missing Status field (Grade, Status, Evidence, Note)")
    label = None
    if values.get("Grade", (0, None))[1] is not None:
        n, v = values["Grade"]
        label = check_token(out, n, v, "Grade", LABELS, "G6 label")
    if values.get("Status", (0, None))[1] is not None:
        n, v = values["Status"]
        check_token(out, n, v, "Status", STATUSES, "G7 status")
    if "Evidence" in values and values["Evidence"][1] is not None:
        n, v = values["Evidence"]
        check_path(out, n, v, exists)
    if label in NEEDS_EVIDENCE and "Evidence" not in seen:
        fail(out, end, "G10 evidence-required", f"Grade '{label}' needs an Evidence line; only 'open' may omit it")
    # Note: syntax only (one line, 'Note: text'). Its words are never read for meaning.


def git(*args, cwd):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True)


class Source:
    """Reads files and answers evidence questions from the working tree or from one revision."""

    def __init__(self, rev):
        self.rev = rev
        top = git("rev-parse", "--show-toplevel", cwd=".")
        self.root = os.path.realpath(top.stdout.decode().strip()) if top.returncode == 0 else os.path.realpath(".")
        if rev:
            ok = git("rev-parse", "--verify", "--quiet", rev + "^{commit}", cwd=self.root)
            if ok.returncode != 0:
                raise SystemExit(f"grade_format.py: '{rev}' is not a commit in {self.root}")

    def rel(self, path):
        full = os.path.realpath(os.path.join(os.getcwd(), path)) if not self.rev else os.path.normpath(os.path.join(os.path.relpath(os.getcwd(), self.root), path))
        if not self.rev:
            return os.path.relpath(full, self.root)
        return full

    def read(self, path):
        rel = self.rel(path).replace(os.sep, "/")
        if self.rev:
            r = git("show", f"{self.rev}:{rel}", cwd=self.root)
            if r.returncode != 0:
                return None, f"not found at {self.rev}"
            data = r.stdout
        else:
            try:
                with open(os.path.join(self.root, rel), "rb") as fh:
                    data = fh.read()
            except OSError as e:
                return None, f"cannot read ({e.strerror})"
        try:
            return data.decode("utf-8"), None
        except UnicodeDecodeError:
            return None, "not UTF-8"

    def exists_for(self, path):
        folder = os.path.dirname(self.rel(path).replace(os.sep, "/"))

        def exists(value):
            target = f"{folder}/{value}" if folder and folder != "." else value
            if self.rev:
                r = git("ls-tree", self.rev, "--", target, cwd=self.root)
                line = r.stdout.decode(errors="replace").strip()
                if r.returncode != 0 or not line:
                    return f"Evidence '{value}' does not exist at {self.rev} (looked for {target})"
                mode, kind = line.split()[0], line.split()[1]
                if kind != "blob" or mode == "120000":
                    return f"Evidence '{value}' must be a regular file, not a {'symlink' if mode == '120000' else 'folder'}"
                return True
            full = os.path.join(self.root, target)
            if os.path.islink(full):
                return f"Evidence '{value}' must be a regular file, not a symlink"
            if os.path.isdir(full):
                return f"Evidence '{value}' must be a regular file, not a folder"
            if not os.path.isfile(full):
                return f"Evidence '{value}' does not exist in the working tree (looked for {target})"
            return True
        return exists


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check structured grade blocks (see tools/checks/GRADE-FORMAT.md).")
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--dry-run", action="store_true", help="report every file and totals; always exit 0")
    ap.add_argument("--rev", help="read files and evidence from this git revision instead of the working tree")
    ap.add_argument("--require", action="store_true", help="normal mode: a file with no grade block is a failure")
    a = ap.parse_args(argv)
    src = Source(a.rev)
    totals = {"OK": 0, "FAIL": 0, "NO-STRUCTURED-GRADE": 0}
    for path in a.paths:
        text, err = src.read(path)
        if text is None:
            print(f"FAIL {path}:1: G1 encoding: {err}")
            totals["FAIL"] += 1
            continue
        verdict, fails = check_text(text, src.exists_for(path))
        if verdict == "OK":
            print(f"OK {path}")
            totals["OK"] += 1
        elif verdict == "NONE":
            print(f"NO-STRUCTURED-GRADE {path}")
            totals["NO-STRUCTURED-GRADE"] += 1
        else:
            for line, rule, reason in fails:
                print(f"FAIL {path}:{line}: {rule}: {reason}")
            totals["FAIL"] += 1
    summary = ", ".join(f"{v} {k}" for k, v in totals.items())
    print(f"grade_format: {len(a.paths)} files: {summary}" + (" (dry run; exit 0)" if a.dry_run else ""))
    if a.dry_run:
        return 0
    if totals["FAIL"] or (a.require and totals["NO-STRUCTURED-GRADE"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
