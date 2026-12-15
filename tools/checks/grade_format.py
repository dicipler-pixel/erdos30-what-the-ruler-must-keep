# SCRIPT: grade_format.py
# Written by Samwise (branch samwise-structured-grades). Standalone; Python 3 standard library and git only.
"""Check the structured grade block described in tools/checks/GRADE-FORMAT.md.

Usage:
  python3 tools/checks/grade_format.py [--rev REV] [--require] [--] PATH...
  python3 tools/checks/grade_format.py --dry-run [--rev REV] [--] PATH...

The block is a Markdown list of up to four items, one job each, starting at column 1
after a blank line (or a heading, or the top of the file) and ending at a blank line:

  - Grade: <label>        one token from LABELS, nothing else on the line
  - Status: <state>       one token from STATUSES
  - Evidence: <path>      one repository-root-relative path to a regular file tracked by git;
                          required unless Grade is open
  - Note: <free text>     optional, one line; the author's words; never read for meaning

Result lines name the file, the line and the rule:
  OK <path>
  NO-STRUCTURED-GRADE <path>
  FAIL <path>:<line>: <rule>: <plain reason>

Normal mode exits 1 if any file FAILs (and, with --require, if any file has no block).
--dry-run prints the same lines plus totals and exits 0. A usage error exits 2.
Without --rev, files are read from the working tree and evidence must be tracked in the git
index and present as a regular file with no symlink anywhere in its path. With --rev, files
and evidence are read from that commit. Both modes apply the same evidence policy.
"""
import argparse
import html
import html.entities
import os
import re
import subprocess
import sys
import unicodedata

# DRAFT lists: Jeromie fixes these. See GRADE-FORMAT.md for where each came from.
LABELS = ("proved", "exhaustively-replayed", "computed-exhaustively", "measured", "open")
NEEDS_EVIDENCE = {"proved", "exhaustively-replayed", "computed-exhaustively", "measured"}
STATUSES = ("current", "superseded", "retracted", "under-review")

FIELDS = ("Grade", "Status", "Evidence", "Note")
TOKEN = re.compile(r"[a-z]+(?:-[a-z]+)*")
START = "- Grade:"
URL = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
MARKER = re.compile(r"(?:\s*>)*\s*(?:[-*+]|\d{1,9}[.)])(?=\s|$)")
LOOSE_FIELD = re.compile(
    r"(?P<pre>(?:\s*>)*\s*(?:[-*+]|\d{1,9}[.)])?)(?P<gap>\s*)(?P<name>[A-Za-z]+)(?P<sep>\s*:)(?P<rest>.*)")

# Hidden-region delimiters, following CommonMark's HTML blocks. An opener counts only at
# the start of a line (up to three spaces of indent); mid-line HTML is inline and hides nothing.
RAW_TAGS = ("pre", "script", "style", "textarea")
RAW_OPEN = re.compile(r" {0,3}<(pre|script|style|textarea)(?=[\s>]|$)", re.I)
RAW_CLOSE = re.compile(r"</(pre|script|style|textarea|code)\s*>", re.I)
BLOCK_TAGS = ("address|article|aside|base|basefont|blockquote|body|caption|center|col|colgroup|dd|"
              "details|dialog|dir|div|dl|dt|fieldset|figcaption|figure|footer|form|frame|frameset|"
              "h1|h2|h3|h4|h5|h6|head|header|hr|html|iframe|legend|li|link|main|menu|menuitem|nav|"
              "noframes|ol|optgroup|option|p|param|search|section|summary|table|tbody|td|tfoot|th|"
              "thead|title|tr|track|ul")
BLOCK_OPEN = re.compile(r" {0,3}</?(?:" + BLOCK_TAGS + r")(?=[\s/>]|$)", re.I)
LONE_TAG = re.compile(r" {0,3}(?:<[A-Za-z][A-Za-z0-9-]*(?:\s+[^<>]*)?/?>|</[A-Za-z][A-Za-z0-9-]*\s*>)\s*")
SPECIAL = ((re.compile(r" {0,3}<!--"), "-->", "HTML comment"),
           (re.compile(r" {0,3}<\?"), "?>", "processing instruction"),
           (re.compile(r" {0,3}<!\[CDATA\["), "]]>", "CDATA section"),
           (re.compile(r" {0,3}<![A-Za-z]"), ">", "declaration"))
FENCE = re.compile(r"( {0,3})(\x60{3,}|~{3,})(.*)")


def fail(out, line, rule, reason):
    out.append((line, rule, reason))


FIELD_NAME = re.compile(r"(?i)(grade|status|evidence|note)\s*:")
GRADE_DOT = re.compile(r"(?i)grade\s*\.")
PREFIX = re.compile(r"\s*(?:>|\||[-*+](?=\s|$)|\d{1,9}[.)](?=\s|$)|#{1,6}(?=\s|$)|\[[ xX]?\](?=\s))")
CANON = {f.lower(): f for f in FIELDS}


# HTML5 character references, decoded explicitly. html.unescape() converts the digits of a numeric
# reference with int(), which raises ValueError above Python's 4300-digit limit, so numeric references
# are decoded here: leading zeros are ignored, and a value that is 0, a surrogate, above U+10FFFF or
# otherwise invalid becomes U+FFFD or the HTML replacement, exactly as html.unescape() does.
_CHARREF = html._charref
_HTML5 = html.entities.html5
_INVALID_CHARREFS = html._invalid_charrefs
_INVALID_CODEPOINTS = html._invalid_codepoints


def _numeric(digits, base):
    d = digits.lstrip("0")
    if not d:
        num = 0
    elif len(d) > 8:
        num = 0x110000  # certainly above U+10FFFF; never convert a huge digit string
    else:
        num = int(d, base)
    if num in _INVALID_CHARREFS:
        return _INVALID_CHARREFS[num]
    if 0xD800 <= num <= 0xDFFF or num > 0x10FFFF:
        return "�"
    if num in _INVALID_CODEPOINTS:
        return ""
    return chr(num)


def _replace_charref(mo):
    s = mo.group(1)
    if s[0] == "#":
        if s[1] in "xX":
            return _numeric(s[2:].rstrip(";"), 16)
        return _numeric(s[1:].rstrip(";"), 10)
    if s in _HTML5:
        return _HTML5[s]
    for x in range(len(s) - 1, 1, -1):
        if s[:x] in _HTML5:
            return _HTML5[s[:x]] + s[x:]
    return "&" + s


def unescape(s):
    """html.unescape(), but safe for numeric references with any number of digits."""
    if "&" not in s:
        return s
    return _CHARREF.sub(_replace_charref, s)


def _strip_comments(s):
    """Remove <!-- ... --> spans in linear time (an unclosed <!-- stays, as the regex left it)."""
    if "<!--" not in s:
        return s
    out, i = [], 0
    while True:
        a = s.find("<!--", i)
        if a < 0:
            out.append(s[i:])
            return "".join(out)
        b = s.find("-->", a + 4)
        if b < 0:
            out.append(s[i:])
            return "".join(out)
        out.append(s[i:a])
        i = b + 3


ASCII_PUNCT = set("!"+chr(34)+chr(35)+"$%&"+chr(39)+"()*+,-./:;<=>?@["+chr(92)+"]^_"+chr(96)+"{|}~")
Q, A = chr(34), chr(39)  # double and single quote
SPACE = " "+chr(9)+chr(10)+chr(11)+chr(12)+chr(13)  # space, tab, LF, VT, FF, CR


def _escape_flags(s):
    """esc[k] is True when s[k] is escaped by a backslash before it (backslash-escaped punctuation)."""
    n = len(s)
    esc = bytearray(n)
    if chr(92) not in s:
        return esc
    k = 0
    while k < n:
        if s[k] == chr(92):
            if k + 1 < n and s[k + 1] in ASCII_PUNCT:
                esc[k + 1] = 1
                k += 2
                continue
        k += 1
    return esc


def _match_brackets(s, esc):
    """close[a] = index of the ']' matching the '[' at a, honouring nesting and escapes, or -1."""
    n = len(s)
    close = [-1] * n
    stack = []
    for k, c in enumerate(s):
        if esc[k]:
            continue
        if c == "[":
            stack.append(k)
        elif c == "]" and stack:
            close[stack.pop()] = k
    return close


def _match_parens(s, esc):
    match = [-1] * len(s)
    stack = []
    for k, c in enumerate(s):
        if esc[k]:
            continue
        if c == "(":
            stack.append(k)
        elif c == ")" and stack:
            match[stack.pop()] = k
    return match


def _next_table(s, chars, esc=None):
    """nxt[k] = smallest index >= k whose char is in chars (and unescaped), or len(s)."""
    n = len(s)
    nxt = [n] * (n + 1)
    for k in range(n - 1, -1, -1):
        if s[k] in chars and not (esc is not None and esc[k]):
            nxt[k] = k
        else:
            nxt[k] = nxt[k + 1]
    return nxt


def _link_tail_end(s, p, esc, paren, nxt_gt, nxt_lt, nxt_dq, nxt_sq, nxt_rpb):
    """If an inline link tail '(destination optional-title)' starts at s[p] == '(', return the index
    after its ')'; otherwise -1. Follows CommonMark: angle-bracket or bare destinations (balanced
    parentheses, backslash escapes), titles in "...", '...' or (...)."""
    n = len(s)
    k = p + 1
    while k < n and s[k] in SPACE:
        k += 1
    if k < n and s[k] == "<":
        g = nxt_gt[k + 1]
        if g >= n or s[g] != ">":
            return -1
        lt = nxt_lt[k + 1]
        if lt < g:
            return -1
        k = g + 1
        dest_empty_ok = True
    else:
        start = k
        while k < n:
            c = s[k]
            if esc[k]:
                k += 1
                continue
            if c in SPACE or c == ")":
                break
            if c == "(":
                m = paren[k]
                if m < 0:
                    return -1
                k = m + 1
                continue
            k += 1  # a '<' inside a bare destination is content in GFM (pandoc renders it as a link)
        dest_empty_ok = True
    had_space = False
    while k < n and s[k] in SPACE:
        had_space = True
        k += 1
    if k < n and s[k] == ")":
        return k + 1
    if not had_space or k >= n:
        return -1
    c = s[k]
    if c in Q+A:
        table = nxt_dq if c == Q else nxt_sq
        e = table[k + 1]
        if e >= n:
            return -1
        k = e + 1
    elif c == "(":
        e = nxt_rpb[k + 1]
        if e >= n:
            return -1
        k = e + 1
    else:
        return -1
    while k < n and s[k] in SPACE:
        k += 1
    if k < n and s[k] == ")":
        return k + 1
    return -1


def _strip_links(s):
    """Turn inline links [text](dest "title"), images, and reference links [text][ref] / [text][]
    into their text. Linear time: bracket, parenthesis and quote matching is precomputed once, and a
    reference label that fails to close is remembered so it is not rescanned."""
    if "[" not in s:
        return s
    n = len(s)
    esc = _escape_flags(s)
    close = _match_brackets(s, esc)
    paren = _match_parens(s, esc)
    n_ = len(s)
    nxt_gt = [n_] * (n_ + 1) if ">" not in s else _next_table(s, ">", esc)
    nxt_lt = [n_] * (n_ + 1) if "<" not in s else _next_table(s, "<", esc)
    if chr(10) in s:
        nxt_nl = _next_table(s, chr(10))
        nxt_gt = [min(a, b) for a, b in zip(nxt_gt, nxt_nl)]
    nxt_dq = [n_] * (n_ + 1) if '"' not in s else _next_table(s, '"', esc)
    nxt_sq = [n_] * (n_ + 1) if "'" not in s else _next_table(s, "'", esc)
    nxt_rpb = [n_] * (n_ + 1) if ')' not in s else _next_table(s, ')', esc)
    out, i = [], 0
    tail_cache = {}
    ref_fail_from = n + 1  # every '[' at or after this index has no ']' following it
    while i < n:
        a = s.find("[", i)
        if a < 0:
            break
        if esc[a]:
            out.append(s[i:a + 1])
            i = a + 1
            continue
        c = close[a]
        if c < 0:
            out.append(s[i:a + 1])
            i = a + 1
            continue
        bang = a > i and s[a - 1] == "!" and not esc[a - 1]
        text = s[a + 1:c]
        after = c + 1
        end = -1
        if after < n and s[after] == "(" and not esc[after]:
            if after not in tail_cache:
                tail_cache[after] = _link_tail_end(s, after, esc, paren, nxt_gt, nxt_lt, nxt_dq, nxt_sq, nxt_rpb)
            end = tail_cache[after]
        elif after < n and s[after] == "[" and not esc[after]:
            e = close[after]
            if e >= 0:
                end = e + 1
        if end < 0:
            out.append(s[i:a + 1])
            i = a + 1
            continue
        out.append(s[i:a - 1] if bang else s[i:a])
        out.append(text)
        i = end
    out.append(s[i:])
    return "".join(out)


TAG_NAME = re.compile(r"[A-Za-z][A-Za-z0-9-]*")
ATTR_NAME = re.compile(r"[^"+chr(92)+"s"+Q+A+"<>/=]+")


def _tag_end(s, a):
    """If an HTML tag (open, closing, with quoted or unquoted attributes) starts at s[a] == '<',
    return the index after its '>', else -1. A '>' inside a quoted attribute value does not end it."""
    n = len(s)
    k = a + 1
    closing = k < n and s[k] == "/"
    if closing:
        k += 1
    m = TAG_NAME.match(s, k)
    if not m:
        return -1
    k = m.end()
    if closing:
        while k < n and s[k] in SPACE:
            k += 1
        return k + 1 if k < n and s[k] == ">" else -1
    while True:
        sp = k
        while k < n and s[k] in SPACE:
            k += 1
        if k >= n:
            return -1
        c = s[k]
        if c == ">":
            return k + 1
        if c == "/" and k + 1 < n and s[k + 1] == ">":
            return k + 2
        if k == sp:
            return -1  # attributes must be separated by whitespace
        m = ATTR_NAME.match(s, k)
        if not m:
            return -1
        k = m.end()
        save = k
        while k < n and s[k] in SPACE:
            k += 1
        if k < n and s[k] == "=":
            k += 1
            while k < n and s[k] in SPACE:
                k += 1
            if k >= n:
                return -1
            if s[k] in Q+A:
                e = s.find(s[k], k + 1)
                if e < 0:
                    return -1
                k = e + 1
            else:
                start = k
                while k < n and s[k] not in SPACE and s[k] not in Q+A+"=<>"+chr(96):
                    k += 1
                if k == start:
                    return -1
        else:
            k = save


def _strip_tags(s):
    """Remove inline HTML tags in linear time, respecting quoted attribute values."""
    if "<" not in s:
        return s
    out, i = [], 0
    n = len(s)
    while True:
        a = s.find("<", i)
        if a < 0:
            break
        e = _tag_end(s, a)
        if e > 0:
            out.append(s[i:a])
            i = e
            continue
        out.append(s[i:a + 1])
        i = a + 1
    out.append(s[i:])
    return "".join(out)


# Each normalising pass undoes at least one layer of disguise and shortens the line, so a line
# settles in far fewer passes than its length. A line that has not settled after MAX_ROUNDS passes
# is reported as G12 (a failure), never skipped.
MAX_ROUNDS = 1000
# Regions a reader does not see as Markdown text: never decoded, never G12, wherever they sit.
INVISIBLE = ("fence", "code", "html")

class Unreadable(Exception):
    """A line could not be normalised to a settled visible form; reported as a failure, never skipped."""


def _decode_text(s):
    """Decode entities and normalise the visible text (after markup has been tokenised)."""
    t = unescape(s)
    t = unicodedata.normalize("NFKC", t)
    return "".join(" " if unicodedata.category(c) in ("Zs", "Zl", "Zp", "Cc") else c
                   for c in t if unicodedata.category(c) != "Cf")


def _strip_markup(s):
    """Remove inline comments, links and tags, tokenising the RAW text: entity references and
    backslash escapes inside attribute values, titles and destinations are plain content and never
    end a delimiter."""
    s = _strip_comments(s)
    s = _strip_links(s)  # before tags: an angle-bracket destination <x> is not an HTML tag
    return _strip_tags(s)


def _drop_marks(s):
    s = re.sub(r"\\([!-/:-@\[-\x60{-~])", r"\1", s)
    return re.sub(r"[*_~\x60]", "", s)


import functools


@functools.lru_cache(maxsize=4096)
def _clean(s):
    """Undo every disguise a renderer would undo, in the renderer's order: tokenise markup on the raw
    text first, then decode entities in the visible text. Decoding is repeated until stable, but markup
    is only tokenised again on text that a decode step produced from entity-encoded markup (for example
    &lt;b&gt; is literal text to the renderer only if it was encoded; decoded characters are not
    re-parsed as markup by the renderer, so markup is tokenised once per raw form)."""
    seen = {s}
    rounds = 0
    s = _drop_marks(_strip_markup(s))
    while True:
        rounds += 1
        if rounds > MAX_ROUNDS:
            raise Unreadable(f"normalising this line had not settled after {MAX_ROUNDS} passes, so it cannot be classified")
        t = _decode_text(s)
        t = _drop_marks(t)
        if t == s:
            return s
        if t in seen:
            raise Unreadable("normalising this line kept cycling between forms, so it cannot be classified")
        seen.add(t)
        s = t


def visible(line):
    """The words a reader sees at the start of a line: every nesting of quote, list, task-box,
    heading and table marks removed, and every disguise in _clean undone."""
    s = _clean(line)
    pos = 0
    while True:
        m = PREFIX.match(s, pos)
        if not m or m.end() == pos:
            break
        pos = m.end()
    s = s[pos:]
    return re.sub(r"[\[\]]", "", s).strip()


def field_of(line):
    """The structured field (Grade, Status, Evidence, Note) a visible line reads as, or None.
    'Grade.' also counts as a grade claim."""
    v = visible(line)
    m = FIELD_NAME.match(v)
    if m:
        return CANON[m.group(1).lower()]
    return "Grade" if GRADE_DOT.match(v) else None


def attempt_shape(line):
    """A list-item line whose visible text is 'Grade: <one word>': an attempt at the
    structured form, even if written wrongly."""
    return bool(MARKER.match(line)) and re.fullmatch(r"(?i)grade\s*:\s*\S+", visible(line)) is not None


def regions(lines):
    """Return (where, issues). where[i] is 'text', 'fence' or 'html'.

    issues lists ambiguous delimiters: a fence-like line that is not a fence, a fence or
    hidden region never closed, and a raw HTML block closed by a different tag.
    """
    where = ["text"] * len(lines)
    issues = []
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        m = FENCE.fullmatch(line)
        if m:
            ch, info = m.group(2), m.group(3)
            if ch[0] == "\x60" and "\x60" in info:
                issues.append((i + 1, "this line looks like a code fence, but a backtick fence may not have a "
                                      "backtick in its info string, so Markdown does not treat it as one"))
                i += 1
                continue
            j = i + 1
            while j < n:
                c = FENCE.fullmatch(lines[j])
                if c and c.group(2)[0] == ch[0] and len(c.group(2)) >= len(ch) and not c.group(3).strip():
                    break
                j += 1
            for k in range(i, min(j, n - 1) + 1):
                where[k] = "fence"
            if j >= n:
                issues.append((i + 1, "code fence opened here is never closed"))
            i = j + 1
            continue
        m = RAW_OPEN.match(line)
        if m:
            tag = m.group(1).lower()
            j = i
            while j < n:
                c = RAW_CLOSE.search(lines[j], m.end() if j == i else 0)
                while c and c.group(1).lower() == "code":
                    issues.append((j + 1, f"stray </code> inside the <{tag}> block opened at line {i + 1}"))
                    c = RAW_CLOSE.search(lines[j], c.end())
                if c:
                    if c.group(1).lower() != tag:
                        issues.append((j + 1, f"</{c.group(1).lower()}> closes the <{tag}> block opened at line "
                                              f"{i + 1}; hidden-region tags must match"))
                    break
                j += 1
            for k in range(i, min(j, n - 1) + 1):
                where[k] = "html"
            if j >= n:
                issues.append((i + 1, f"<{tag}> block opened here is never closed"))
            i = j + 1
            continue
        special = next(((rx, end, what) for rx, end, what in SPECIAL if rx.match(line)), None)
        if special:
            rx, end, what = special
            start = rx.match(line).end()
            j = i
            while j < n and end not in (lines[j][start:] if j == i else lines[j]):
                j += 1
            for k in range(i, min(j, n - 1) + 1):
                where[k] = "html"
            if j >= n:
                issues.append((i + 1, f"{what} opened here is never closed"))
            i = j + 1
            continue
        prev_blank = i == 0 or not lines[i - 1].strip()
        if BLOCK_OPEN.match(line) or (prev_blank and LONE_TAG.fullmatch(line)):
            j = i
            while j < n and lines[j].strip():
                where[j] = "html"
                j += 1
            i = j
            continue
        i += 1
    mark_code(lines, where)
    return where, issues


def indent(line):
    """(columns, index of first non-space) with tab stops every 4 columns, as CommonMark counts."""
    col = 0
    for k, ch in enumerate(line):
        if ch == " ":
            col += 1
        elif ch == "\t":
            col += 4 - col % 4
        else:
            return col, k
    return col, len(line)


LIST_ITEM = re.compile(r"([-*+]|\d{1,9}[.)])([ \t]*)(.*)")
THEMATIC = re.compile(r"([-*_])(?:[ \t]*\1){2,}[ \t]*")
ATX = re.compile(r"#{1,6}(?:[ \t]|$)")


def mark_code(lines, where):
    """Mark indented code blocks: where[i] = 'code' for a line CommonMark renders as literal text.

    A line indented 4 or more columns beyond its container is code unless it continues a paragraph
    (an indented code block cannot interrupt one, and lazy or indented continuation lines are plain
    text) or it continues a list item (measured from the item's content column). Containers tracked:
    list items (a stack of content columns) and block quotes. Anything the rules cannot place is left
    'text', which is the stricter reading: a visible line is checked."""
    stack = []
    para = False
    for i, line in enumerate(lines):
        if not line.strip():
            para = False
            continue
        col, k = indent(line)
        rest = line[k:]
        if where[i] != "text":
            if i == 0 or where[i - 1] != where[i] or not lines[i - 1].strip():
                while stack and stack[-1] > col:  # pop from the end: linear overall
                    stack.pop()
            para = False
            continue
        inside = [o for o in stack if o <= col]
        rel = col - (inside[-1] if inside else 0)
        item = LIST_ITEM.fullmatch(rest) if rel < 4 else None
        item_ok = bool(item) and (bool(item.group(3).strip()) or not para) and (
            bool(item.group(2)) or not item.group(3))
        opens_block = rel < 4 and (bool(ATX.match(rest)) or bool(THEMATIC.fullmatch(rest)) or rest.startswith(">")
                                    or item_ok)
        if para and rel < 4 and re.fullmatch(r"=+[ \t]*", rest):
            para = False  # setext heading underline ends the paragraph
            continue
        if para and not opens_block:
            continue  # paragraph continuation: lazy line or indented text, visible
        stack = inside
        if rel >= 4:
            where[i] = "code"
            para = False
        elif THEMATIC.fullmatch(rest) or ATX.match(rest):
            para = False
        elif item_ok:
            gap = item.group(2).replace("\t", "    ")
            content = item.group(3)
            width = len(item.group(1)) + (len(gap) if content.strip() and 1 <= len(gap) <= 4 else 1)
            stack.append(col + width)
            para = bool(content.strip()) and not ATX.match(content) and not THEMATIC.fullmatch(content)
        elif rest.startswith(">"):
            body = rest
            q = 0
            while q < len(body) and body[q] == ">":
                q += 1
                if q < len(body) and body[q] == " ":
                    q += 1
            body = body[q:]
            bcol, _ = indent(body)
            if bcol >= 4 and not para:
                where[i] = "code"
                para = False
            else:
                para = bool(body.strip()) and not ATX.match(body) and not THEMATIC.fullmatch(body)
        else:
            para = True


def structured(lines, i):
    """A '- Grade:' line starts a structured block when its value is one word, or when the
    lines under it (up to the next blank line) include another field. A free-text list item
    such as the PR template's '- Grade: proved / exhaustively replayed / measured / open'
    is a legacy grade line, not an attempt at this format."""
    if re.fullmatch(r"\s*\S+\s*", lines[i][len(START):]) or not lines[i][len(START):].strip():
        return True
    j = i + 1
    while j < len(lines) and lines[j].strip():
        m = parse_field(lines[j])
        if m and m.group("name").lower() != "grade":
            return True
        j += 1
    return False


def parse_field(line):
    m = LOOSE_FIELD.fullmatch(line)
    if m and m.group("name").lower() in {f.lower() for f in FIELDS}:
        return m
    return None


def bad_chars(value):
    for ch in value:
        cat = unicodedata.category(ch)
        if cat in ("Cc", "Cf", "Zl", "Zp"):
            return f"U+{ord(ch):04X} ({unicodedata.name(ch, cat)})"
    return None


def field_value(out, n, line, expected):
    """Exact '- Name: value'; returns the value or None."""
    m = parse_field(line)
    name = m.group("name")
    if m.group("pre") != "-" or m.group("gap") != " ":
        fail(out, n, "G5 field-syntax", f"write each field as a list item starting '- {expected}:' at column 1")
        return None
    if name != expected:
        fail(out, n, "G5 field-syntax", f"field name must be spelled exactly '{expected}', found '{name}'")
        return None
    rest = m.group("rest")
    if m.group("sep") != ":" or not rest.startswith(" "):
        fail(out, n, "G5 field-syntax", f"write '- {expected}: value' with exactly one ASCII space after the colon")
        return None
    value = rest[1:]
    if not value:
        fail(out, n, "G5 field-syntax", f"empty {expected} value")
        return None
    if value[0].isspace() or value[-1].isspace():
        fail(out, n, "G5 field-syntax", f"the {expected} value starts or ends with whitespace (including no-break or other Unicode spaces)")
        return None
    bad = bad_chars(value)
    if bad:
        fail(out, n, "G5 field-syntax", f"the {expected} value contains an invisible or control character {bad}")
        return None
    return value


def check_token(out, n, value, field, allowed, rule):
    if TOKEN.fullmatch(value) and value in allowed:
        return value
    if re.search(r"\x60|<[^>]*>|[*_]", value):
        why = "markup (code span, HTML or emphasis) around or inside the value"
    elif value.lower() in allowed:
        why = f"write '{value.lower()}' in lower case"
    elif TOKEN.fullmatch(value):
        why = f"'{value}' is not in the draft {field.lower()} list"
    else:
        first = re.match(r"[A-Za-z-]+", value)
        why = ("anything after the label is not allowed; put the author's words in the Note"
               if first and first.group(0).lower() in allowed else f"'{value}' is not one token from the list")
    fail(out, n, rule, f"{why}; allowed: {', '.join(allowed)}")
    return None


def check_path(out, n, value, exists):
    if URL.match(value) or value.startswith("//"):
        fail(out, n, "G8 evidence-path", "Evidence must be a repository path, not a URL or drive path")
        return
    if value.startswith("/"):
        fail(out, n, "G8 evidence-path", "Evidence must be relative to the repository root, not absolute")
        return
    if "\\" in value or re.search(r"\s", value):
        fail(out, n, "G8 evidence-path", "Evidence must use '/' separators with no spaces or backslashes")
        return
    if re.search(r"\x60|<[^>]*>|[*]|\[|\]", value):
        fail(out, n, "G8 evidence-path", "Evidence must be a bare path without markup or a link")
        return
    parts = value.split("/")
    if any(p == ".." for p in parts):
        fail(out, n, "G8 evidence-path", "Evidence must not use '..'")
        return
    if any(p in ("", ".") for p in parts):
        fail(out, n, "G8 evidence-path", "Evidence must be a normal path: no empty or '.' parts, no leading './' or trailing '/'")
        return
    status = exists(value)
    if status is not True:
        fail(out, n, "G9 evidence-exists", status or f"Evidence '{value}' does not exist")


def check_text(text, exists):
    """Return ('OK'|'FAIL'|'NONE', failures) for one file's text.

    exists(path) answers for a repository-root-relative path: True, or a plain reason string.
    """
    out = []
    bom = text.startswith("\ufeff")
    if bom:
        text = text[1:]
    raw = text.split("\n")
    crlf = {i for i, l in enumerate(raw) if l.endswith("\r")}
    lines = [l[:-1] if i in crlf else l for i, l in enumerate(raw)]
    where, issues = regions(lines)
    starts = [i for i, l in enumerate(lines) if l.startswith(START) and where[i] == "text" and structured(lines, i)]
    # Ambiguity matters only where someone wrote, or tried to write, a structured grade.
    unreadable = set()
    attempted = False
    for i, l in enumerate(lines):
        try:
            # Both calls always run: 'or' would skip the second once attempted is True, and with it
            # the check that the line can be read at all.
            hit = (l.startswith(START) and structured(lines, i)) or attempt_shape(l)
            attempted = attempted or bool(hit)
        except Unreadable:
            if where[i] not in INVISIBLE:
                unreadable.add(i)
    for i in sorted(unreadable):
        fail(out, i + 1, "G12 unreadable-line",
             "normalising this line kept cycling or had not settled, so it cannot be classified; "
             "a line the checker cannot read is rejected, not skipped")
    if bom and attempted:
        fail(out, 1, "G1 encoding", "file starts with a byte-order mark; save as UTF-8 without BOM")
    if attempted:
        for n, reason in issues:
            fail(out, n, "G2 placement", reason + "; ambiguous structure next to a grade is rejected, not guessed")
    block = []
    if starts:
        s = starts[0]
        j = s
        while j < len(lines) and lines[j].strip():
            block.append(j)
            j += 1
    inblock = set(block)
    for i, l in enumerate(lines):
        if i in inblock or where[i] in ("fence", "code"):
            continue
        try:
            shaped = (l.startswith(START) and structured(lines, i)) or attempt_shape(l)
            kind = field_of(l) if (starts or shaped) else None
        except Unreadable as e:
            if where[i] not in INVISIBLE:
                fail(out, i + 1, "G12 unreadable-line", f"{e}; a line the checker cannot read is rejected, not skipped")
            continue
        if where[i] == "html":
            if shaped or kind == "Grade":
                fail(out, i + 1, "G2 placement", "grade line inside an HTML block or comment; a grade must be visible")
        elif starts and (kind == "Grade" or shaped):
            fail(out, i + 1, "G3 one-block",
                 f"another grade line, decorated or not; a file has exactly one grade block (at line {starts[0] + 1})")
        elif starts and kind:
            fail(out, i + 1, "G11 detached-field",
                 f"a '{kind}' field outside the grade block (at line {starts[0] + 1}); every field belongs in the one "
                 "block, and old text that must stay word for word goes inside a fenced code block")
        elif not starts and shaped:
            fail(out, i + 1, "G2 placement",
                 "this reads as a structured grade but is not written exactly '- Grade: <label>' at column 1 "
                 "(no indent, other list marker, quote, bold, code or HTML)")
    if block:
        parse_block(out, lines, block, crlf, exists)
    if not out:
        return ("OK", []) if block else ("NONE", [])
    out = sorted(set(out))
    return "FAIL", out


def parse_block(out, lines, block, crlf, exists):
    s = block[0]
    if s > 0 and lines[s - 1].strip() and not re.match(r" {0,3}#{1,6}(?:\s|$)", lines[s - 1]):
        fail(out, s + 1, "G2 placement", "the grade list must start after a blank line or a heading, not continue earlier text or a list")
    for j in block:
        if j in crlf:
            fail(out, j + 1, "G1 encoding", "CRLF line ending in the grade block; this format accepts LF only")
            return
    order = list(FIELDS)
    seen, values, pos = {}, {}, 0
    for j in block:
        line = lines[j]
        m = parse_field(line)
        if not m:
            try:
                second_grade = field_of(line) == "Grade"
            except Unreadable as e:
                fail(out, j + 1, "G12 unreadable-line", f"{e}; a line the checker cannot read is rejected, not skipped")
                continue
            if second_grade:
                fail(out, j + 1, "G3 one-block", "another grade line, decorated or not; a file has exactly one grade block")
                continue
            prev = order[pos - 1] if pos else "Grade"
            what = "an extra list item" if MARKER.match(line) else f"the {prev} value continuing onto this line"
            fail(out, j + 1, "G5 field-syntax",
                 f"found {what}; each field is one list item on one line and the block ends at a blank line")
            continue
        name = next(x for x in FIELDS if x.lower() == m.group("name").lower())
        if name in seen:
            fail(out, j + 1, "G4 field-order", f"duplicate {name} field (first at line {seen[name]})")
            continue
        idx = order.index(name)
        seen[name] = j + 1
        if idx < pos:
            fail(out, j + 1, "G4 field-order", f"{name} is out of order; the order is Grade, Status, Evidence, Note")
            continue
        pos = idx + 1
        values[name] = (j + 1, field_value(out, j + 1, line, name))
    end = block[-1] + 1
    if "Status" not in seen:
        fail(out, end, "G4 field-order", "missing Status field (Grade, Status, Evidence, Note)")
    label = None
    if values.get("Grade", (0, None))[1] is not None:
        n, v = values["Grade"]
        label = check_token(out, n, v, "Grade", LABELS, "G6 label")
    if values.get("Status", (0, None))[1] is not None:
        n, v = values["Status"]
        check_token(out, n, v, "Status", STATUSES, "G7 status")
    if values.get("Evidence", (0, None))[1] is not None:
        n, v = values["Evidence"]
        check_path(out, n, v, exists)
    if label in NEEDS_EVIDENCE and "Evidence" not in seen:
        fail(out, end, "G10 evidence-required", f"Grade '{label}' needs an Evidence line; only 'open' may omit it")
    # Note: syntax only. Its words are never read for meaning.


def git(*args, cwd):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True)


REGULAR = ("100644", "100755")


class Source:
    """Reads files and answers evidence questions from the working tree or from one revision.
    Evidence policy, identical in both modes: a regular file in the git tree (mode 100644 or
    100755), with no symlink at any component of its path."""

    def __init__(self, rev):
        self.rev = rev
        top = git("rev-parse", "--show-toplevel", cwd=".")
        self.in_git = top.returncode == 0
        self.root = os.path.realpath(top.stdout.decode().strip()) if self.in_git else os.path.realpath(".")
        if rev:
            if not self.in_git:
                raise SystemExit("grade_format.py: --rev needs a git repository")
            ok = git("rev-parse", "--verify", "--quiet", rev + "^{commit}", cwd=self.root)
            if ok.returncode != 0:
                raise SystemExit(f"grade_format.py: '{rev}' is not a commit in {self.root}")

    def rel(self, path):
        base = os.path.relpath(os.path.realpath(os.getcwd()), self.root)
        return os.path.normpath(os.path.join(base, path)).replace(os.sep, "/")

    def read(self, path):
        rel = self.rel(path)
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

    def tree_entry(self, path):
        """(mode, type) of path in the selected tree (commit or index), or None."""
        if self.rev:
            r = git("ls-tree", "-z", self.rev, "--", path, cwd=self.root)
            for item in r.stdout.decode(errors="replace").split("\0"):
                if "\t" in item:
                    meta, p = item.split("\t", 1)
                    if p == path:
                        mode, kind, _ = meta.split()
                        return mode, kind
            return None
        r = git("ls-files", "-s", "-z", "--", path, cwd=self.root)
        for item in r.stdout.decode(errors="replace").split("\0"):
            if "\t" in item:
                meta, p = item.split("\t", 1)
                if p == path:
                    return meta.split()[0], "blob"
        return None

    def exists(self, value):
        where = f"at {self.rev}" if self.rev else "in the git index"
        parts = value.split("/")
        if not self.in_git:
            return (f"Evidence '{value}' cannot be checked: this folder is not inside a git repository, so there is no way "
                    "to tell whether the file is tracked; run the checker inside a git checkout (or use --rev there)")
        if self.in_git:
            for k in range(1, len(parts)):
                prefix = "/".join(parts[:k])
                e = self.tree_entry(prefix)
                if e and e[0] == "120000":
                    return f"Evidence '{value}': path component '{prefix}' is a symlink {where}; evidence must be a regular file reached without symlinks"
            e = self.tree_entry(value)
            if e is None:
                full = os.path.join(self.root, value)
                if not self.rev and os.path.isdir(full) and not os.path.islink(full):
                    return f"Evidence '{value}' is a folder, not a regular file {where}"
                if not self.rev and os.path.lexists(full):
                    return f"Evidence '{value}' is not tracked by git; evidence must be in the git tree (add and commit it)"
                return f"Evidence '{value}' does not exist {where}"
            if e[0] == "120000":
                return f"Evidence '{value}' is a symlink {where}; evidence must be a regular file"
            if e[0] not in REGULAR or e[1] != "blob":
                return f"Evidence '{value}' is not a regular file {where}"
        if not self.rev:
            cur = self.root
            for k, p in enumerate(parts):
                cur = os.path.join(cur, p)
                if os.path.islink(cur):
                    return f"Evidence '{value}': '{'/'.join(parts[:k + 1])}' is a symlink in the working tree; evidence must be a regular file reached without symlinks"
            if not os.path.isfile(cur):
                return f"Evidence '{value}' is not a regular file in the working tree"
        return True


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check structured grade blocks (see tools/checks/GRADE-FORMAT.md).")
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--dry-run", action="store_true", help="report every file and totals; exit 0")
    ap.add_argument("--rev", help="read files and evidence from this git revision instead of the working tree")
    ap.add_argument("--require", action="store_true", help="normal mode: a file with no grade block is a failure")
    a = ap.parse_args(argv)
    src = Source(a.rev)
    totals = {"OK": 0, "FAIL": 0, "NO-STRUCTURED-GRADE": 0}
    for path in a.paths:
      try:
        text, err = src.read(path)
        if text is None:
            print(f"FAIL {path}:1: G1 encoding: {err}")
            totals["FAIL"] += 1
            continue
        verdict, fails = check_text(text, src.exists)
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
      except Exception as e:  # one bad file must never stop the run
        print(f"FAIL {path}:1: G13 checker-error: unexpected {type(e).__name__} while checking this file: {e}")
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
