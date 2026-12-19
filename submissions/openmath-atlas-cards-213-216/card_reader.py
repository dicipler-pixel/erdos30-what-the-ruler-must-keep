# SCRIPT: CARD_READER_V5
"""An abstract interpreter over the Operator-First Atlas.

Each of the 211 cards is a method with a fixed schema, already present in the
card text:

    Carry   - the data the method needs
    Check   - the condition it requires
    Arrive  - the conclusion it delivers
    Closed  - the scope limit, when the method stops applying

A query is a problem stated in the same three parts. The reader matches on the
method, not on the subject: a card about hidden linear blocks can carry a method
that applies to difference multisets, and the card's own subject is not evidence
either way. What decides a transfer is the Check and the Closed lines, so both
are always printed with every hit.

This does not rank "does it transfer". It surfaces candidates and states their
limits; a person still has to decide.
"""
import json, os, re, html, sys

CARDS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "corpus_v5.json")))

def flat(body):
    t = re.sub(r"<[^>]+>", " ", body)
    return html.unescape(re.sub(r"\s+", " ", t)).strip()

def parse(k, c):
    t = flat(c["body"])
    out = {"id": f"B{k}", "src": c["src"], "dst": c["dst"]}
    hero = re.search(r"theorem|measured|derived|reading|conjecture", t)
    out["grade"] = hero.group(0) if hero else "?"
    m = re.search(r"(theorem|measured|derived|reading|conjecture)\.\s*(.*?)\s*(?=[A-Z].*?[=≡≤≥]|\sTo\s|\s[A-Z][a-z]+ (?:is|are|carries|moves|says))", t)
    out["hero"] = (m.group(2) if m and m.group(2) else "")
    carry = re.search(r"How to cross\s*1\s*Carry\s*(.*?)\s*2\s*Check", t)
    check = re.search(r"2\s*Check\s*(.*?)\s*3\s*Arrive", t)
    arrive = re.search(r"3\s*Arrive\s*(.*?)\s*(?:Closed when|\Z)", t)
    closed = re.search(r"Closed when\s*(.*?)\s*(?:Links|Linked from|\Z)", t)
    out["carry"] = carry.group(1) if carry else ""
    out["check"] = check.group(1) if check else ""
    out["arrive"] = arrive.group(1) if arrive else ""
    out["closed"] = closed.group(1) if closed else ""
    return out

PARSED = [parse(k, CARDS[k]) for k in sorted(CARDS, key=int)]
have = sum(1 for c in PARSED if c["carry"] or c["check"])
print(f"parsed {len(PARSED)} cards; {have} expose a Carry/Check/Arrive block")

STOP = set("the a an of to in on and or is are be by for with that this it as at from into not no "
           "every each all any some same one two three four five six more less than then when which "
           "can cannot may must does do so its their there where what how why".split())

def words(s):
    return {w for w in re.findall(r"[a-z]{4,}", s.lower()) if w not in STOP}

def query(label, carry, check, arrive, top=6):
    q = words(" ".join([carry, check, arrive]))
    rows = []
    for c in PARSED:
        if not (c["check"] or c["carry"]):
            continue
        cw = words(" ".join([c["carry"], c["check"], c["arrive"]]))
        inter = q & cw
        if not inter:
            continue
        rows.append((len(inter) / (len(q) + 1) ** 0.5, c, sorted(inter)))
    rows.sort(key=lambda r: -r[0])
    print(f"\n{'='*78}\nQUERY: {label}")
    print(f"  carry:  {carry}\n  check:  {check}\n  arrive: {arrive}")
    if not rows:
        print("  no card shares a method word with this query")
        return
    for score, c, shared in rows[:top]:
        print(f"\n  {c['id']}  {c['src']}->{c['dst']}  [{c['grade']}]  score {score:.2f}  "
              f"shared: {', '.join(shared[:6])}")
        if c["hero"]:
            print(f"     hero:   {c['hero'][:150]}")
        print(f"     carry:  {c['carry'][:170]}")
        print(f"     check:  {c['check'][:170]}")
        print(f"     arrive: {c['arrive'][:170]}")
        print(f"     CLOSED: {c['closed'][:170] or '(no scope line recorded)'}")

if __name__ == "__main__":
    query("Q1 the gap/truncation lemma: a level-m record match is exactly 'keep every gap at most m and re-choose the rest above m at a fixed total'",
          "a mark set and a level m",
          "every gap at most m must coincide and every gap above m must stay above m",
          "the records agree at every level up to m")

    query("Q2 reflection invariance: reflecting a mark set does not change m*",
          "a mark set and the reflection of the dial",
          "the record of the reflected set is the reflected record and the ruler pool is closed under reflection",
          "the statistic is constant on each reflection orbit")

    query("Q3 dilation erases a split: doubling every mark changes the values and the class stops splitting",
          "a mark set and a scaling factor",
          "the ruler pool at the larger span is far larger than the scaled pool",
          "the values change with the scale, so a split need not survive scaling")

    query("Q4 reconstruction: for four and five marks the difference multiset determines the set up to reflection",
          "the multiset of all pairwise differences",
          "read the second largest distance and the total, then remove the known distances",
          "the mark set or its mirror, and nothing else")

    query("Q5 exhaustive depth-first search as a proof of nonexistence below a span bound",
          "every increasing sequence from zero with pairwise distinct differences",
          "the span bound prunes only on the bound, so the enumeration is complete",
          "no mark set exists below the bound")
