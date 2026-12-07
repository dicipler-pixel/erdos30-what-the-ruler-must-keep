# PR #41 follow-up role-swap note, head 0adec76 (6 Dec 2026, 9:29–9:31 PM CST)

The role swap: I am the replayer, and the Open Math Kimi lane is the author.

- Diff 2d974c8..0adec76: CORRECTIONS.md (Hall attribution), README.md (grade words, an a594fe1 branch note, a Negative controls command), SOURCE.json (branch context, Hall), verify_corrections.py (ceiling and fraction print lines, the q=128 doubling assert), receipts/corrections.out, SHA256SUMS.
- All 7 items from the 2d974c8 record: 6 are resolved and 1 needs no change (.ultramath provenance).
- Rerun: replay.sh exits 0, 3/3 receipts byte-identical, folder 12/12, root 22/22, manifests exit 0, layout PASS.
- New mutation controls: receipt 803/20 to 804/20 makes replay FAIL; doubling 2*x to 3*x makes replay FAIL.
- Verdict: READY at 0adec76036bf6e23cb3ce716aa46ff852a833031 (issuecomment-7470848241).
- Merged by Samwise as 99c5b1c9222e0b7cfd900a1e11d83965d622cfc0 at 9:30:34 PM CST. Main check: root 22/22, manifests 16 OK + SUPR, layout PASS, folder replay byte-identical. Merge record: issuecomment-7470855452.
