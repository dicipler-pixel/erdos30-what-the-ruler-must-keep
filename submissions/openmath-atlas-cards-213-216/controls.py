# SCRIPT: controls.py
"""Feed tampered copies to the same command-line checker used for live cards."""
import subprocess
import tempfile
import sys
from pathlib import Path
from check_links import LEDGER, CARDS, HERE

raw = CARDS.read_text(encoding="utf8")
ledger = LEDGER.read_text(encoding="utf8")


def change(a, b):
    if a not in raw:
        raise ValueError(a)
    return raw.replace(a, b)


tests = {
    "empty cards": "{}",
    "empty table": "",
    "missing card": change('"216":', '"217":'),
    "same phrase in body": change("Join edges force thickness three", "At r = 3 the count proves nothing there"),
    "misquoted title": change("The same local record can lead to opposite futures", "Same local record, opposite futures"),
    "wrong card": change("builds on B213", "builds on B212"),
    "missing Links": change("Links contrasts B108", "Note contrasts B108"),
    "short title": change("Silence is certified by finitely many moments", "Silence"),
    "skipped connector": change("pairs with B80", "see B80"),
    "duplicate key": raw.replace("{", '{"213": {},', 1),
    "extra reference": change("pairs with B80", "contrasts B3 wrong. pairs with B80"),
    "blank ledger": raw,
    "missing ledger": raw,
    "blank title": raw,
}
with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp)
    for i, (label, value) in enumerate(tests.items()):
        add, book = d / "add.json", d / f"ledger{i}.md"
        add.write_text(value, encoding="utf8")
        if label != "missing ledger":
            book.write_text("" if label == "blank ledger" else ledger.replace("**B108 | The same local record can lead to opposite futures.**", "**B108 | **") if label == "blank title" else ledger, encoding="utf8")
        result = subprocess.run([sys.executable, "-B", str(HERE / "check_links.py"), "--cards", str(add), "--ledger", str(book)], capture_output=True)
        if result.returncode != 1 or not result.stderr.startswith(b"FAIL "):
            raise SystemExit(f"unexpected outcome for {label}")
        print("rejected", label)

    for cid in range(213, 217):
        book = d / f"occupied{cid}.md"
        book.write_text(ledger + f"\n**B{cid} | Already occupied**\n", encoding="utf8")
        result = subprocess.run([sys.executable, "-B", str(HERE / "check_links.py"),
                                 "--ledger", str(book)], capture_output=True, text=True)
        if result.returncode != 1 or result.stderr.strip() != f"FAIL occupied B{cid}":
            raise SystemExit(f"unexpected outcome for occupied B{cid}")
        print("rejected occupied", f"B{cid}")
