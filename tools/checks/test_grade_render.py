# SCRIPT: test_grade_render.py
"""Compare candidate and optional baseline with Pandoc GFM on isolated documents.

From the candidate root, run python3 -B tools/checks/test_grade_render.py
and optionally add --baseline /path/to/original/checkout. Each document
is rendered separately to keep definitions and HTML context isolated.
The controls exercise duplicate fields. Git evidence has separate tests.
"""
import argparse
import hashlib
import importlib.util
import re
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path


BASE = '- Grade: open\n- Status: current\n\n'
FIELDS = [('Grade', 'proved'),('Status', 'retracted'),('Evidence', 'proof.txt'),('Note', 'alive')]
INLINE = ('[FIELD](x\n): VALUE', '<span title="<!--">FIELD</span>: VALUE <!-- end -->',
          '<span\ntitle="a > b">FIELD</span>: VALUE', '[FIELD](<x>\n "a)b"): VALUE',
          '[FIELD](x "title\ntext"): VALUE', '**FIELD**\n: VALUE')
WRAP = [('', ''),('- ', '  '),('> ', '> '),('> - ', '>   '),('1. ', '   '),('- > ', '  > ')]
EXTRA = [('1. > ', '   > '),('- > - ', '  >   '),('> - > ', '>   > '),('> > ', '> > '),
         ('- - > ', '    > '),('> 1. > ', '>    > '), ('- > > ', '  > > '),('* > ', '  > ')]


def docs():
    for i,(name,value) in enumerate(FIELDS):
        def sub(t):
            return t.replace('FIELD', name).replace('VALUE', value)

        for t in INLINE:
            for p, q in WRAP + EXTRA:
                s=p+sub(t).replace('\n', '\n'+q)
                yield ('original72' if i < 2 and (p, q) in WRAP else 'nested'), BASE+s+'\n', True
        for group,patterns in {
          'headings':['## FIELD: VALUE', '### **FIELD**: VALUE', '[FIELD](x\n): VALUE\n===', '- > ## FIELD: VALUE'],
          'html':['<div>FIELD: VALUE</div>', '<span data-x="a >\nb">FIELD</span>: VALUE',
                  '<details>\n\nFIELD: VALUE\n\n</details>', '<!-- end --> FIELD: VALUE',
                  '<span title="<!--">FIELD</span>: VALUE <!-- real -->'],
          'tables':['a | b\n---|---\nx | FIELD: VALUE', '| a | b |\n|---|---|\n| x | **FIELD**: VALUE |',
                    '| a | FIELD: VALUE |\n|---|---|\n| x | y |'],
          'footnotes':['see[^1]\n\n[^1]: FIELD: VALUE', 'see[^a]\n\n[^a]: [FIELD](x\n    ): VALUE',
                       'see[^2]\n\n[^2]: **FIELD**: VALUE'],
          'prefix':['- > [FIELD](x\n  > ): VALUE', '> 1. > **FIELD**\n>    > : VALUE']
        }.items():
            for t in patterns:
                z=sub(t)+'\n'
                yield group,(z+'\n'+BASE if group=='prefix' else BASE+z), True
        for depth in (18,19,20,21,24,40,80):
            yield 'depth', BASE+'> '*depth+sub('FIELD: VALUE')+'\n', True
        for t in ['Ordinary text FIELD: VALUE', '~~~md\nFIELD: VALUE\n~~~', '> ~~~\n> FIELD: VALUE\n> ~~~',
                  '- > Only text [FIELD](x\n  > ): VALUE', '- > Only text **FIELD**\n  > : VALUE',
                  '[FIELD](x\n\n): VALUE', 'FIELD  \n: VALUE', 'NotFIELD: VALUE', '> [FIELD](x\n>> ): VALUE',
                  '<span title="FIELD: VALUE">here</span>', 'a | b\n---|---\nx | words FIELD: VALUE',
                  'see[^1]\n\n[^1]: words FIELD: VALUE']:
            yield 'negative',BASE+sub(t)+'\n', False
    for s in ['- Note: no Sidon set fits.', '- Note: not proved.', '- Note: a Grade: proved line.',
              '- Note: Grade: proved', '- Note: Status: retracted']:
        yield 'note', BASE.rstrip()+'\n'+s+'\n', False


class Text(HTMLParser):
    boundaries = set("ul ol blockquote li section div p table td th tr hr br h1 h2 h3 h4 h5 h6 details summary pre".split())

    def __init__(self):
        super().__init__()
        self.hide = 0
        self.txt = []

    def handle_starttag(self, tag, attrs):
        if tag in self.boundaries:
            self.txt.append("\0")
        if tag in ("pre", "script", "style"):
            self.hide += 1

    def handle_endtag(self, tag):
        if tag in ("pre", "script", "style"):
            self.hide -= 1
        if tag in self.boundaries:
            self.txt.append("\0")

    def handle_data(self, data):
        if not self.hide:
            self.txt.append(data)


def oracle(doc):
    html = subprocess.check_output(["pandoc", "-f", "gfm", "-t", "html"], input=doc, text=True, timeout=10)
    reader = Text()
    reader.feed(html)
    reader.close()
    blocks = [" ".join(x.split()) for x in "".join(reader.txt).split("\0") if x.strip()]
    return any(re.match(r"^" + name + r"\s*:\s*" + re.escape(value), block)
               for block in blocks for name, value in FIELDS)


def load(path, alias):
    print(alias, hashlib.sha256(path.read_bytes()).hexdigest())
    spec = importlib.util.spec_from_file_location(alias, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[alias] = mod
    spec.loader.exec_module(mod)
    return mod


def compare(mod, cases):
    counts = Counter()
    for group, doc, visible in cases:
        try:
            verdict, errors = mod.check_text(doc, lambda path: True)
            codes = {e[1].split()[0] for e in errors}
        except Exception as exc:
            verdict, codes = "crash", {repr(exc)}
        if verdict == "crash" or "G13" in codes:
            issue = "crash"
        elif visible and verdict != "FAIL":
            issue = "miss"
        elif visible and not (codes & {"G2", "G3", "G11"}):
            issue = "unexpected failure reason"
        elif not visible and verdict != "OK":
            issue = "reject"
        else:
            issue = "ok"
        counts[issue] += 1
        if issue != "ok" and counts[issue] <= 2:
            print(group, issue, repr(doc), verdict, sorted(codes))
    print(dict(counts))
    return counts["ok"] == len(cases)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("enable Python assertions")
    cases = list(docs())
    assert len(set(doc for _, doc, _ in cases)) == len(cases) == 485
    print(subprocess.check_output(["pandoc", "--version"], text=True).splitlines()[0])
    with ThreadPoolExecutor(3) as pool:
        rendered = list(pool.map(oracle, (doc for _, doc, _ in cases)))
    for (_, doc, expected), seen in zip(cases, rendered):
        assert seen == expected, ("renderer disagrees with fixture", doc, seen)
    print(len(cases), "documents,", sum(rendered), "with visible extra fields")
    if args.baseline:
        compare(load(args.baseline / "tools/checks/grade_format.py", "baseline"), cases)
    candidate = load(Path(__file__).resolve().with_name("grade_format.py"), "candidate")
    if not compare(candidate, cases):
        raise SystemExit(1)
    for delimiter in (":", "&#58;", "&#x3a;", "&colon;", "：", ".", "&period;"):
        verdict, errors = candidate.check_text(BASE + "- > [Grade](x\n  > )" + delimiter + " proved\n", lambda p: True)
        assert verdict == "FAIL" and any(e[1].startswith("G3 ") for e in errors), delimiter
    for source, code in (("> " * 150 + "[Grade](x\n): proved", "G12"), ("> ~~~\n> Grade: proved\n", "G2")):
        verdict, errors = candidate.check_text(BASE + source, lambda p: True)
        assert verdict == "FAIL" and any(e[1].split()[0] == code for e in errors), errors
    print("PASS 9 delimiter, depth and fence controls")


if __name__ == "__main__":
    main()
