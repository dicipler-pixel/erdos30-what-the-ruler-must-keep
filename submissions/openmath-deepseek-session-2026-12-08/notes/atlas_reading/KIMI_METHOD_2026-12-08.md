# How the team was made to use the Atlas and the songs — read from the artefacts, not the summary

Found on this VM in the sibling project `p-34ccad7b313f4b519c7038835ce9728a`, not in this one.
The mechanism is four moves, and every one of them is a *constraint on the write-up* rather
than a request to "use the Atlas".

## 1. The song is an index, and mapping it is the first task

`.ultramath/onboarding_song.txt` (4,920 bytes) is titled "ONBOARDING SONG — 'There's an atlas in
the dark' (the coordinator's map of the campaign)" and states its own contract:

> Every line below encodes a recorded lesson, trap, or lead from the Open Math campaign.
> Your onboarding exercise: map each line you use to its referent in the repo.

So the song is not decoration and not a mood-setter; it is a list of claims that already have
file locations. The member's first deliverable is the map.

## 2. The map has two tables, and the second one is the discipline

`.ultramath/smxf9octq/m1/ONBOARDING_MAP.md` and `.../m2/ONBOARDING_MAP.md`, both from the
window-ledger swarm. m1's:

- *Lines relied on*: each line → `ATLAS`, `PAPER` or `REVIEW` with **line numbers** and the
  exact use. E.g. "Empty, full — two boundary weights can turn the offset's sign" → "`ATLAS`,
  card B151 (lines 1246–1250): offset as log-odds of empty against full, with the regulator
  warning. This is the motivating analogy for F2, but has no proved Sidon transfer."
- *Other lines: other lanes or not used here*: every remaining verse is disposed of by naming the
  companion lane it belongs to, and refusing category errors — m2 writes "mapping them to Golomb
  rulers would be a category error", and "No song line left unidentified by this table is
  silently treated as an Erdős theorem."

That second table is the part that does the work. It forces the member to say what its lane is
*not*, in public, before reporting.

## 3. "An Atlas analogy must be turned into a finite identity or a labelled test"

That sentence is m1's, in the first row of its table, against the chorus line "There's an atlas
in the dark … What the picture couldn't keep". It is the rule that separates a transfer from a
metaphor, and it is checked at the level of the card: cards are cited by id and line (B151,
B152, B202–B203, B205, embedded X08), each with a stated use and a stated limit, and the ones
that only motivate are labelled as motivating.

## 4. The Atlas reading behind it is a full coverage ledger, graded, with a "does it help" column

`archive/private-dev-2026-12-06/addenda/atlas-v6-dot/Atlas_v6_Erdos30_Read_and_Replay.md`
(137,397 bytes) covers **212/212 bridge cards and all 30 embedded entries** from a pinned v6
snapshot, and says of itself:

> Grades are the **Atlas's labels**, not an independent certification of its physics.

and answers the only question that matters for use:

> **Yes, it helps twice.** B132 and B212 led to an optimal address-selection rule for a specific
> collision checker. B5, B104, B110 and B202 led to keeping the zero address in the larger Singer
> scan and explicitly checking the rival that drops that address. … **Neither gives a new
> exponent.**

## What is worth copying here

1. **Mapping as a gate, not a suggestion.** A member that cannot point at the line number of the
   lesson it is using has not used the Atlas.
2. **The second table.** Requiring the disposition of *unused* lines is what stops the analogy
   from creeping into the conclusion.
3. **Cite the card, state its scope, and mark motivation as motivation.** The atlas entries carry
   their own `Closed when`; quoting that line is what makes a transfer falsifiable.
4. **Full coverage, graded, with "helps / does not help".** The ledger is more useful than a
   shortlist because the negative entries ("no proved Sidon transfer") are the ones that keep the
   next report honest.

## What it does not establish

Nothing in either map or ledger is a proof of anything; the artefacts say so themselves. Their
value is scope control and provenance, and the two results the ledger credits (address selection;
keeping the zero address) are finite facts about a checker, not about `h(N)` — as the ledger
states.
