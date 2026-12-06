# SCRIPT: ERDOS30_PAPER_FIGURES_02
# Figures for "Erdős Problem 30: What the Ruler Must Keep" (full paper v1).
# Fig 1: the N^(1/4) constant over time (Tao's table 5a, checked 5 Dec 2026) with the smoothing floor 2*sqrt(2)/3
#        and the m = 5, 6 method limits.  Fig 2: record Singer gap against the window length and the random model.
# Fig 3: the q = 512 pair and the q = 1024 halving pair, gap by gap.
import glob as _glob, os, pathlib, json, math
_plugins = os.environ.get("CS_PLUGINS") or (os.environ["CS_WORKDIR"].rpartition("/claude-science-work/")[0] if os.environ.get("CS_WORKDIR") else os.environ.get("HOME", "")) + "/.claude/plugins/synced/*"
try:
    _helper_files = [f for g in ("", "~g*") for f in _glob.glob(_plugins + "/claude-science" + g + "/skills/sci-core-figure-style/kernel.py") if os.path.isfile(f) and os.access(f, os.R_OK) and (_plugins == os.environ.get("CS_PLUGINS") or os.name == "posix" and all(not s.st_mode & (0o22 if s.st_gid else 2) and s.st_uid in (0, os.getuid()) for s in map(os.stat, [f, *list(pathlib.Path(f).parents)[:8]])))]
    exec(pathlib.Path(max(_helper_files, key=os.path.getctime) if len({f.rpartition("/claude-science")[0] for f in _helper_files}) == 1 else "/helpers-not-found").read_text(encoding="utf-8"))
except OSError:
    print("figure helpers not loaded")
    apply_figure_style = lambda **k: None
    set_frame = panel_letter = goodness_arrow = lambda *a, **k: None
    panel_crops = lambda *a, **k: {}
    render_check = lambda *a, **k: dict.fromkeys(("overlaps", "outside", "cut", "small", "on_data"), ())
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
apply_figure_style(sizes=(9, 8, 7))
BLUE, GOLD, GREY, RED = "#1f5fa8", "#c9731d", "#8a8a8a", "#b2182b"
scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"; scratch.mkdir(parents=True, exist_ok=True)
C = json.load(open("paper_checks.json"))
X = json.load(open("q2048_extra.json"))

def check(fig, name, final_w=7.2):
    found = render_check(fig, final_width_in=final_w, min_pt=7)
    f = {k: v for k, v in found.items() if v}
    dpi = round(Image.open(name).info.get("dpi", (0,))[0], 1) or 400
    print(name, round(Image.open(name).size[0]/dpi, 2), "in;", f if f else "nothing found")
    im = Image.open(name); W = round(final_w*100)
    im.resize((W, round(im.height*W/im.width))).save(scratch/(name.rsplit('.', 1)[0] + "_whole.png"))

# ---- Figure 1 ----
# Methods: fig_e30_1_constant_v2.png
# 1. Upper constants c in h(N) <= sqrt(N) + c N^(1/4) + O(1) from Tao's optimisation table 5a (read 5 Dec 2026), plotted by year; starred (unrefereed) entries as open markers.
# 1b. Gold diamond in panel b: half the diameter constant 1.885843 of the light-ledger certificate (every k >= 85), replayed in exact arithmetic.
# 2. Dashed line: 2*sqrt(2)/3, the floor of the fixed-kernel smoothing class (proved for m <= 4 kernel entries in the source record).
# 3. Shaded band: the whole-class method limits at m = 5 and m = 6 (sqrt of the lower bounds 1119963/1250000 and 9/10 on ab).
pts = [(1941, 1, False, "Erdős–Turán"), (2021, 0.998, False, "Balogh–Füredi–Roy"), (2022, 0.99703, False, "O'Bryant"),
       (2025.0, 0.98183, False, "Carter–Hunter–O'Bryant"), (2025.5, 0.97633, False, "AlphaEvolve team"),
       (2026.13, 0.98173, True, ""), (2026.5, 0.9435, False, "Hou–Zhao"), (2026.63, 0.94325, True, ""),
       (2026.76, 0.9428095, True, "Akwei"), (2026.82, 0.94304, False, "Carter–O'Bryant–Tao"), (2026.88, 0.942809048611, True, "")]
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw=dict(width_ratios=[1, 1.35]))
for x, y, star, lab in pts:
    a.plot(x if x > 2000 else 2019.4, y, "o", mfc="white" if star else BLUE, mec=BLUE, ms=4.5)
a.text(2019.4, 1.0015, "1941: 1", fontsize=7, color=GREY, ha="left", va="bottom")
a.axhline(2*math.sqrt(2)/3, color=RED, ls="--", lw=1)
a.set_xlim(2019, 2027.3); a.set_ylim(0.935, 1.006)
a.set_xticks([2020, 2022, 2024, 2026]); a.set_xlabel("year"); a.set_ylabel("constant c on N^(1/4)")
a.set_title("The constant fell")
for yy in (math.sqrt(1119963/1250000), math.sqrt(0.9)):
    a.plot([2026.3, 2027.2], [yy, yy], color=GOLD, lw=1.4)
a.text(2026.2, 0.9477, "5- and 6-piece limits", fontsize=7, color=GOLD, ha="right", va="center")
a.text(2019.2, 2*math.sqrt(2)/3 - 0.0045, "2√2/3 smoothing floor", color=RED, fontsize=7)
# zoom
zz = [p for p in pts if p[1] < 0.95]
for i, (x, y, star, lab) in enumerate(sorted(zz, key=lambda p: -p[1])):
    b.plot(i, y, "o", mfc="white" if star else BLUE, mec=BLUE, ms=5)
    b.text(i + 0.12, y + 0.00004, lab if lab else ("[Mad26]" if abs(y-0.94325) < 1e-6 else "[Nutz26]"), fontsize=7, color="k", va="bottom")
b.plot(4.6, 0.9429214987, "D", color=GOLD, ms=5)
b.text(4.45, 0.9429214987 + 0.00004, "light-ledger\ndiameter cert.", fontsize=7, color=GOLD, va="bottom", ha="center")
b.axhline(2*math.sqrt(2)/3, color=RED, ls="--", lw=1)
b.text(-0.2, 2*math.sqrt(2)/3 - 0.00018, "2√2/3 = 0.9428090", fontsize=7, color=RED)
b.set_xticks([]); b.set_xlim(-0.4, 5.3); b.set_ylim(0.9424, 0.9441)
b.set_ylabel("c"); b.set_title("2026 entries crowd the floor")
for L, A_ in zip("ab", (a, b)): panel_letter(A_, L)
fig.tight_layout(); fig.savefig("fig_e30_1_constant_v2.png"); check(fig, "fig_e30_1_constant_v2.png"); plt.close(fig)

# ---- Figure 2 ----
# Methods: fig_e30_2_record_gaps_v2.png
# 1. Record largest cyclic gap G over all unit dilates of the trace-zero Singer set, q = 16 to 1024 recomputed here (ERDOS30_PAPER_CHECKS_01), q = 2048 in two fields (ERDOS30_Q2048_EXTRA_01, SBB_ROLE_SWAP_CHECKS_01); q = 4096 from one source (open marker).
# 2. Panel a: G divided by the window length (v/k) ln k. Panel b: G divided by the random model of the maximum over dilate classes, (v/k)(ln k + ln M + 0.5772) with M classes up to translation and reflection.
qs = [16, 32, 64, 128, 256, 512, 1024, 2048]
GW = [C[str(q)]["G_over_window"] for q in qs[:-1]] + [X["G_over_window"]]
GR = [C[str(q)]["G_over_random"] for q in qs[:-1]] + [X["G_over_random"]]
fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.7))
a.plot(qs, GW, "o-", color=BLUE, ms=4, lw=1)
def win(q): v = q*q+q+1; k = q+1; return v/k*math.log(k)
a.plot([4096], [112664/win(4096)], "o", mfc="white", mec=BLUE, ms=4.5)
a.text(4096*0.93, 112664/win(4096) - 0.28, "q = 4096: single\nsource, not rechecked", fontsize=7, color=GREY, va="top", ha="right")
a.set_xscale("log", base=2); a.set_xticks([16, 64, 256, 1024, 4096]); a.set_xticklabels(["16", "64", "256", "1024", "4096"])
a.set_xlabel("q"); a.set_ylabel("G / ((v/k) ln k)"); a.set_title("Record gap in window lengths")
a.margins(0.06)
b.plot(qs, GR, "o-", color=GOLD, ms=4, lw=1); b.axhline(1, color=GREY, lw=0.8, ls=":")
b.set_xscale("log", base=2); b.set_xticks([16, 64, 256, 1024, 2048]); b.set_xticklabels(["16", "64", "256", "1024", "2048"])
b.set_xlabel("q"); b.set_ylabel("G / random-model maximum"); b.set_title("Above the random model from q = 512")
b.margins(0.08)
for L, A_ in zip("ab", (a, b)): panel_letter(A_, L)
fig.tight_layout(); fig.savefig("fig_e30_2_record_gaps_v2.png"); check(fig, "fig_e30_2_record_gaps_v2.png"); plt.close(fig)

# ---- Figure 3 ----
# Methods: fig_e30_3_pairs_v2.png
# 1. Singer sets rebuilt from x^27+x^5+x^2+x+1 (q = 512) and x^30+x^6+x^4+x+1 (q = 1024), as in ERDOS30_PAPER_CHECKS_01.
# 2. Each panel shows every cyclic gap of one dilate in circle order; the dashed line is the window length r = ceil((v/k) ln k); the shaded part of a gap above r is its count of empty starts.
# 3. Panels a and b: units 1229 and 515 at q = 512 (0 and 416 empty starts). Panel c: unit 18079 at q = 1024, whose record gap 22134 forces the gap 11067 (halving lemma).
src = open("/home/claude/periodic-primes-private/research/erdos30-full-paper-2026-12-05/scripts/paper_checks.py").read()
from sympy import factorint, isprime
exec(src[src.index("POLYS = "):src.index("out = {}")])
def gaps(m, u):
    B = build(m); v = B["v"]; S = np.sort((u*B["D"]) % v); return np.diff(np.append(S, S[0] + v)), v
fig, axs = plt.subplots(3, 1, figsize=(7.2, 5.4))
for ax, (m, u, r, title) in zip(axs, [(9, 1229, 3196, "q = 512, unit 1229: largest gap 2229, no empty window of length 3196"),
                                      (9, 515, 3196, "q = 512, unit 515: largest gap 3612, 416 empty starts"),
                                      (10, 18079, 7099, "q = 1024, unit 18079: record gap 22134 and its forced half 11067")]):
    g, v = gaps(m, u); x = np.arange(len(g))
    ax.bar(x, g, width=1.0, color=BLUE, lw=0)
    over = np.clip(g - r, 0, None)
    ax.bar(x, over, bottom=np.minimum(g, r), width=1.0, color=GOLD, lw=0)
    ax.axhline(r, color=RED, ls="--", lw=0.9)
    ax.text(len(g)*0.02, r*1.04, f"window r = {r}", color=RED, fontsize=7, va="bottom")
    for i in np.where(g > r)[0]:
        if m == 10 and g[i] == 11067: continue
        ax.annotate(f"{int(g[i])}", (i, g[i]), xytext=(4, 2), textcoords="offset points", fontsize=7, color=GOLD)
    if m == 10:
        i2 = int(np.where(g == 11067)[0][0]); ax.annotate("11067 = 22134 / 2", (i2, g[i2]), xytext=(4, 2), textcoords="offset points", fontsize=7, color=GOLD)
    ax.set_title(title); ax.set_ylabel("gap length"); ax.set_xlim(-2, len(g)*1.08)
    ax.set_ylim(0, max(g.max(), r)*1.15)
axs[-1].set_xlabel("gap index around the circle")
for L, A_ in zip("abc", axs): panel_letter(A_, L, dx=-0.09)
fig.tight_layout(); fig.savefig("fig_e30_3_pairs_v2.png"); check(fig, "fig_e30_3_pairs_v2.png"); plt.close(fig)
