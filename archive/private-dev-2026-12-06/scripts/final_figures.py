# SCRIPT: ERDOS30_FINAL_FIGURES_01
# Figures for the final paper "Erdős Problem 30: What the Ruler Must Keep" (version 3, 5 December 2026).
# Every figure is drawn twice from the same data: a dark plate for the HTML edition (suffix _dark) and a light
# plate for the PDF (suffix _light).  Data: paper_checks.json (ERDOS30_PAPER_CHECKS_01), q2048_extra.json
# (ERDOS30_Q2048_EXTRA_01), builder_breaker_checks.json (SBB_ROLE_SWAP_CHECKS_01), Tao's table 5a (read 5 Dec 2026).
# Also writes singer_sets.json (trace-zero Singer sets q = 16..256) for the live clock in the HTML edition.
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
from sympy import factorint

SCR = "/home/claude/periodic-primes-private/research/erdos30-full-paper-2026-12-05/scripts/paper_checks.py"
OUT = "/home/claude/periodic-primes-private/research/erdos30-full-paper-2026-12-05/outputs/"
C = json.load(open(OUT + "paper_checks.json"))
X = json.load(open(OUT + "q2048_extra.json"))
BB = json.load(open(OUT + "builder_breaker_checks.json"))
src = open(SCR).read()
exec(src[src.index("POLYS = "):src.index("out = {}")])          # defines POLYS and build(m)
scratch = pathlib.Path(os.environ.get("CS_WORKDIR", ".")).absolute() / ".cache"; scratch.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": dict(bg="#060b1a", fg="#e6dfcd", muted="#a9b0c0", blue="#7fa6e8", gold="#e2bd6c", red="#ef8a7a",
                 grid="#22304f", violet="#9d86f0"),
    "light": dict(bg="white", fg="#1a1a1a", muted="#6f6f6f", blue="#1f5fa8", gold="#c07a17", red="#b2182b",
                  grid="#dddddd", violet="#6a51a3"),
}
FLOOR = 2 * math.sqrt(2) / 3
OURS = 0.9429214987
SINGER = {}
for m in range(4, 11):
    SINGER[m] = build(m)

def theme(T):
    apply_figure_style(sizes=(9, 8, 7))
    plt.rcParams.update({"figure.facecolor": T["bg"], "axes.facecolor": T["bg"], "savefig.facecolor": T["bg"],
                         "text.color": T["fg"], "axes.labelcolor": T["fg"], "axes.edgecolor": T["muted"],
                         "xtick.color": T["muted"], "ytick.color": T["muted"], "axes.titlecolor": T["fg"]})

def check(fig, name, final_w=7.2):
    found = render_check(fig, final_width_in=final_w, min_pt=7)
    f = {k: v for k, v in found.items() if v}
    print(name, f if f else "nothing found")
    im = Image.open(name); W = round(final_w * 100)
    im.resize((W, round(im.height * W / im.width))).save(scratch / (name.rsplit('.', 1)[0] + "_whole.png"))

def gaps_of(m, u):
    B = SINGER[m]; v = B["v"]; S = np.sort((u * B["D"]) % v); return np.diff(np.append(S, S[0] + v)), S, v

for tname, T in THEMES.items():
    theme(T)
    BLUE, GOLD, GREY, RED, FG = T["blue"], T["gold"], T["muted"], T["red"], T["fg"]

    # ---- Figure 1: the constant ----
    # Methods: fig_f1_constant
    # 1. Upper constants c in h(N) <= sqrt(N) + c N^(1/4) + O(1) from Tao's optimisation table 5a, read 5 Dec 2026 (after the Umaru row was added); starred, unrefereed entries are open markers.
    # 2. Gold diamond: half the light-ledger diameter constant 1.885843 (replayed in exact arithmetic); it holds for every k >= 85 and is best on 112 <= k <= 3216.
    # 3. Dashed line: 2*sqrt(2)/3, the smoothing floor; the star on it is Umaru's Lean-verified closed-form bound for N >= 10^7.
    pts = [(1941, 1, False, "Erdős–Turán"), (2021, 0.998, False, "Balogh–Füredi–Roy"), (2022, 0.99703, False, "O'Bryant"),
           (2025.0, 0.98183, False, "Carter–Hunter–O'Bryant"), (2025.5, 0.97633, False, "AlphaEvolve team"),
           (2026.13, 0.98173, True, ""), (2026.5, 0.9435, False, "Hou–Zhao"), (2026.63, 0.94325, True, "[Mad26]"),
           (2026.76, 0.9428095, True, "[Akw26]"), (2026.82, 0.94304, False, "Carter–O'Bryant–Tao"),
           (2026.88, 0.942809048611, True, "[Nutz26]")]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw=dict(width_ratios=[1, 1.35]))
    for x, y, star, lab in pts:
        a.plot(x if x > 2000 else 2019.4, y, "o", mfc=T["bg"] if star else BLUE, mec=BLUE, ms=4.5)
    a.plot(2026.93, FLOOR, "*", color=GOLD, ms=9)
    a.text(2019.4, 1.0015, "1941: 1", fontsize=7, color=GREY, ha="left", va="bottom")
    a.axhline(FLOOR, color=RED, ls="--", lw=1)
    a.set_xlim(2019, 2027.4); a.set_ylim(0.935, 1.006)
    a.set_xticks([2020, 2022, 2024, 2026]); a.set_xlabel("year"); a.set_ylabel("constant c on N^(1/4)")
    a.set_title("From 1 to the floor")
    a.text(2019.2, FLOOR - 0.0045, "2√2/3 smoothing floor", color=RED, fontsize=7)
    zz = sorted([p for p in pts if p[1] < 0.95], key=lambda p: -p[1])
    for i, (x, y, star, lab) in enumerate(zz):
        b.plot(i, y, "o", mfc=T["bg"] if star else BLUE, mec=BLUE, ms=5)
        b.text(i + 0.12, y + 0.00004, lab, fontsize=7, color=FG, va="bottom")
    b.plot(5.0, FLOOR, "*", color=GOLD, ms=11)
    b.text(5.0, FLOOR - 0.00012, "Umaru, 5 Dec 2026\nLean, N ≥ 10⁷", fontsize=7, color=GOLD, ha="center", va="top")
    b.plot(2.0, OURS, "D", color=GOLD, ms=5)
    b.text(1.8, OURS, "ours: best on\n112 ≤ k ≤ 3216", fontsize=7, color=GOLD, va="center", ha="right")
    b.axhline(FLOOR, color=RED, ls="--", lw=1)
    b.text(-0.2, FLOOR - 0.00018, "2√2/3 = 0.9428090", fontsize=7, color=RED)
    b.set_xticks([]); b.set_xlim(-0.4, 5.6); b.set_ylim(0.9424, 0.9438)
    b.set_ylabel("c"); b.set_title("The 2026 entries, and the certified floor")
    for L, A_ in zip("ab", (a, b)): panel_letter(A_, L)
    fig.tight_layout(); n = f"fig_f1_constant_{tname}.png"; fig.savefig(n); check(fig, n); plt.close(fig)

    # ---- Figure 2: record gaps ----
    # Methods: fig_f2_record_gaps
    # 1. Record largest cyclic gap G over all unit dilates of the trace-zero Singer set: q = 16-1024 (ERDOS30_PAPER_CHECKS_01), q = 2048 in two fields (ERDOS30_Q2048_EXTRA_01, SBB_ROLE_SWAP_CHECKS_01); q = 4096 one source, open marker.
    # 2. Panel a: G over the window (v/k) ln k. Panel b: G over the random model of the maximum, (v/k)(ln k + ln M + 0.5772), M = classes.
    qs = [16, 32, 64, 128, 256, 512, 1024, 2048]
    GW = [C[str(q)]["G_over_window"] for q in qs[:-1]] + [X["G_over_window"]]
    GR = [C[str(q)]["G_over_random"] for q in qs[:-1]] + [X["G_over_random"]]
    def win(q): v = q * q + q + 1; k = q + 1; return v / k * math.log(k)
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.8))
    a.plot(qs, GW, "o-", color=BLUE, ms=4, lw=1)
    a.plot([4096], [112664 / win(4096)], "o", mfc=T["bg"], mec=BLUE, ms=4.5)
    a.text(4096 * 0.93, 112664 / win(4096) - 0.28, "q = 4096: single\nsource, not rechecked", fontsize=7, color=GREY, va="top", ha="right")
    a.set_xscale("log", base=2); a.set_xticks([16, 64, 256, 1024, 4096]); a.set_xticklabels(["16", "64", "256", "1024", "4096"])
    a.set_xlabel("q"); a.set_ylabel("G / ((v/k) ln k)"); a.set_title("Record gap in window lengths"); a.margins(0.06)
    b.plot(qs, GR, "o-", color=GOLD, ms=4, lw=1); b.axhline(1, color=GREY, lw=0.8, ls=":")
    b.set_xscale("log", base=2); b.set_xticks([16, 64, 256, 1024, 2048]); b.set_xticklabels(["16", "64", "256", "1024", "2048"])
    b.set_xlabel("q"); b.set_ylabel("G / random-model maximum"); b.set_title("Above the random model from q = 512"); b.margins(0.08)
    for L, A_ in zip("ab", (a, b)): panel_letter(A_, L)
    fig.tight_layout(); n = f"fig_f2_record_gaps_{tname}.png"; fig.savefig(n); check(fig, n); plt.close(fig)

    # ---- Figure 3: the pairs ----
    # Methods: fig_f3_pairs
    # 1. Singer sets rebuilt as in ERDOS30_PAPER_CHECKS_01; each panel shows every cyclic gap of one dilate in circle order.
    # 2. Dashed line: window length r = ceil((v/k) ln k); the gold part of a gap above r counts its empty starts.
    # 3. Units 1229 and 515 at q = 512 (0 and 416 empty starts); unit 18079 at q = 1024, whose record 22134 forces 11067 (halving lemma).
    fig, axs = plt.subplots(3, 1, figsize=(7.2, 5.4))
    for ax, (m, u, r, title) in zip(axs, [(9, 1229, 3196, "q = 512, unit 1229: largest gap 2229, no empty window of length 3196"),
                                          (9, 515, 3196, "q = 512, unit 515: largest gap 3612, 416 empty starts"),
                                          (10, 18079, 7099, "q = 1024, unit 18079: record gap 22134 and its forced half 11067")]):
        g, S, v = gaps_of(m, u); x = np.arange(len(g))
        ax.bar(x, g, width=1.0, color=BLUE, lw=0)
        ax.bar(x, np.clip(g - r, 0, None), bottom=np.minimum(g, r), width=1.0, color=GOLD, lw=0)
        ax.axhline(r, color=RED, ls="--", lw=0.9)
        ax.text(len(g) * 0.02, r * 1.04, f"window r = {r}", color=RED, fontsize=7, va="bottom")
        for i in np.where(g > r)[0]:
            if m == 10 and g[i] == 11067: continue
            ax.annotate(f"{int(g[i])}", (i, g[i]), xytext=(4, 2), textcoords="offset points", fontsize=7, color=GOLD)
        if m == 10:
            i2 = int(np.where(g == 11067)[0][0]); ax.annotate("11067 = 22134 / 2", (i2, g[i2]), xytext=(4, 2), textcoords="offset points", fontsize=7, color=GOLD)
        ax.set_title(title); ax.set_ylabel("gap length"); ax.set_xlim(-2, len(g) * 1.08); ax.set_ylim(0, max(g.max(), r) * 1.15)
    axs[-1].set_xlabel("gap index around the circle")
    for L, A_ in zip("abc", axs): panel_letter(A_, L, dx=-0.09)
    fig.tight_layout(); n = f"fig_f3_pairs_{tname}.png"; fig.savefig(n); check(fig, n); plt.close(fig)

    # ---- Figure 4: floor and orbit tree ----
    # Methods: fig_f4_floor_tree
    # 1. Panel a: the universal floor 3q/2 + sqrt(q)/3 - O(1) from the forced short-gap theorem (exact value per q from SBB_ROLE_SWAP_CHECKS_01) against the least record gap over all dilates and the record gap.
    # 2. Panel b: coefficients needed to fix a dilate up to translation: one full bispectrum row (v - 2) against one per doubling orbit (orbit counts checked in SBB_ORBIT_COUNT_CHECK_01).
    qf = [16, 32, 64, 128, 256, 512, 1024]
    flo = [BB["B_short_gap"][str(q)]["universal_bound"] for q in qf]
    lst = [BB["B_short_gap"][str(q)]["least_G"] for q in qf]
    rec = [C[str(q)]["G"] for q in qf]
    orb = [26, 72, 236, 788, 2756, 9728, 35026, 127164]
    qo = [16, 32, 64, 128, 256, 512, 1024, 2048]
    full = [q * q + q - 1 for q in qo]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.8))
    a.plot(qf, [y / q for y, q in zip(rec, qf)], "o-", color=GOLD, ms=4, lw=1, label="record gap")
    a.plot(qf, [y / q for y, q in zip(lst, qf)], "s-", color=BLUE, ms=4, lw=1, label="least largest gap")
    a.plot(qf, [y / q for y, q in zip(flo, qf)], "--", color=RED, lw=1.1, label="proved floor")
    a.set_xscale("log", base=2); a.set_yscale("log"); a.set_xticks(qf[::2]); a.set_xticklabels([str(q) for q in qf[::2]])
    a.set_xlabel("q"); a.set_ylabel("gap / q"); a.set_title("Every dilate keeps a gap above the floor")
    a.legend(loc="upper left", fontsize=7, labelcolor=FG)
    b.plot(qo, full, "o-", color=GREY, ms=4, lw=1, label="one full row (v − 2)")
    b.plot(qo, orb, "o-", color=GOLD, ms=4, lw=1, label="one per doubling orbit")
    b.set_xscale("log", base=2); b.set_yscale("log"); b.set_xticks(qo[::2]); b.set_xticklabels([str(q) for q in qo[::2]])
    b.set_xlabel("q"); b.set_ylabel("coefficients"); b.set_title("The orbit tree compresses the bispectrum")
    b.legend(loc="upper left", fontsize=7, labelcolor=FG)
    for L, A_ in zip("ab", (a, b)): panel_letter(A_, L)
    fig.tight_layout(); n = f"fig_f4_floor_tree_{tname}.png"; fig.savefig(n); check(fig, n); plt.close(fig)

    # ---- Figure 5: the Singer clock ----
    # Methods: fig_f5_singer_clock
    # 1. The trace-zero Singer set at q = 64 (v = 4161, 65 marks) placed on the circle Z_v, for the unit 1 and for the record unit of ERDOS30_PAPER_CHECKS_01.
    # 2. Each mark is a dot; the largest cyclic gap is the gold arc; the residue 0 is the white tick; faint chords join every pair of marks (all 4160 nonzero differences occur exactly once).
    m = 6; B = SINGER[m]; v = B["v"]
    u_rec = C["64"]["G_units"][0] if isinstance(C["64"]["G_units"], list) else C["64"]["G_units"]
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.7), subplot_kw=dict(aspect="equal"))
    for ax, u, ttl in zip(axs, [1, u_rec], ["unit 1", f"record unit {u_rec}"]):
        g, S, _ = gaps_of(m, u); th = 2 * np.pi * S / v
        xy = np.c_[np.sin(th), np.cos(th)]
        for i in range(len(S)):
            for j in range(i + 1, len(S)):
                ax.plot(xy[[i, j], 0], xy[[i, j], 1], color=BLUE, lw=0.25, alpha=0.10)
        tt = np.linspace(0, 2 * np.pi, 400); ax.plot(np.sin(tt), np.cos(tt), color=GREY, lw=0.6)
        i = int(np.argmax(g)); t0 = th[i]; t1 = t0 + 2 * np.pi * g[i] / v; ta = np.linspace(t0, t1, 100)
        ax.plot(1.06 * np.sin(ta), 1.06 * np.cos(ta), color=GOLD, lw=3)
        ax.plot(xy[:, 0], xy[:, 1], "o", color=GOLD, ms=2.6)
        ax.plot([0, 0], [1.0, 1.13], color=FG, lw=1.2)
        tm = (t0 + t1) / 2
        ax.text(1.25 * np.sin(tm), 1.25 * np.cos(tm), f"gap {int(g[i])}", color=GOLD, fontsize=8, ha="center", va="center")
        ax.set_title(f"q = 64, {ttl}"); ax.set_xlim(-1.45, 1.45); ax.set_ylim(-1.45, 1.45); ax.axis("off")
    for L, A_ in zip("ab", axs): panel_letter(A_, L, dx=-0.02, dy=1.08)
    fig.tight_layout(); n = f"fig_f5_singer_clock_{tname}.png"; fig.savefig(n, dpi=220); check(fig, n); plt.close(fig)

# live data for the HTML clock: q = 16 .. 256
live = {}
for m in range(4, 9):
    B = SINGER[m]; q = B["q"]
    units = C[str(q)]["G_units"]; units = units if isinstance(units, list) else [units]
    live[str(q)] = dict(v=int(B["v"]), D=[int(d) for d in B["D"]], record_unit=int(units[0]), G=int(C[str(q)]["G"]),
                        least_G=int(C[str(q)]["Gmin"]), r=int(C[str(q)]["r"]))
json.dump(live, open("singer_sets.json", "w"))
print("singer_sets.json", {q: (d["v"], len(d["D"]), d["record_unit"], d["G"]) for q, d in live.items()})
