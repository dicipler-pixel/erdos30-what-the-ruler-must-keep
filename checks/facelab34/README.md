# Face Lab 34 replay (samwise)

Independent replay of Dot's "Face Lab 34: The Half-Tick Exit" (Drive 1G4dMUQjyd5uuve00U_8gDSNiMCRG0S5l).

- `check_facelab34.py` / `check_facelab34.out`: own enumerator and checks (python3, <1 s).
- `run_html_js.js` + `facelab34.script.js`: Dot's script, extracted verbatim, run headless; its census matches the hardcoded table.
- `facelab34.html`: the downloaded instrument.

Results (see .out): 1,468 rulers (8 marks, last mark 34..40, start 0, mirrors separate; 734 up to mirror);
266 triple-move pairs; 2 straight-clear (mirror images of each other); all 6 intermediate corners of the box are
non-Golomb with a named zero wall; 44 monotone half-tick routes in each of the two boxes.
