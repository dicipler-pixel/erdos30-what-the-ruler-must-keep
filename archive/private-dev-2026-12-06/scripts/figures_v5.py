# SCRIPT: ERDOS30_FIGURES_V5_01
# Figures for the final paper "Erdős Problem 30: What the Ruler Must Keep" (version 5, 5 December 2026): plates 1, 2 redrawn with the v5 wording and the larger Singer sizes, and the new plate 7..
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


os.chdir("/home/claude/periodic-primes-private/research/erdos30-full-paper-2026-12-05/paper")
BIG = {4096: (112664, 139968), 8192: (260834, 728208), 16384: (571140, 1820448), 32768: (1200222, 11748240)}
def win(q): v = q * q + q + 1; k = q + 1; return v / k * math.log(k)
def rnd(q, M): v = q * q + q + 1; k = q + 1; return v / k * (math.log(k) + math.log(M) + 0.5772)
for tname, T in THEMES.items():
    theme(T)
    BLUE, GOLD, GREY, RED, FG = T["blue"], T["gold"], T["muted"], T["red"], T["fg"]
    # ---- Plate 1 (v5): the constant ----
    # Methods: fig_f1_constant_v5
    # 1. Upper constants c in h(N) <= sqrt(N) + c N^(1/4) + O(1) from Tao's optimisation table 5a, read 5 Dec 2026; starred, unrefereed entries are open markers.
    # 2. Gold diamond: half the light-ledger diameter constant 1.885843, a replayed certificate valid for every k >= 85; its comparison with other bounds is a comparison inside the paper's tables.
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
    b.text(1.8, OURS, "replayed\ncertificate, k ≥ 85", fontsize=7, color=GOLD, va="center", ha="right")
    b.axhline(FLOOR, color=RED, ls="--", lw=1)
    b.text(-0.2, FLOOR - 0.00018, "2√2/3 = 0.9428090", fontsize=7, color=RED)
    b.set_xticks([]); b.set_xlim(-0.4, 5.6); b.set_ylim(0.9424, 0.9438)
    b.set_ylabel("c"); b.set_title("The 2026 entries, and the certified floor")
    for L, A_ in zip("ab", (a, b)): panel_letter(A_, L)
    fig.tight_layout(); n = f"fig_f1_constant_v5_{tname}.png"; fig.savefig(n); check(fig, n); plt.close(fig)

    # ---- Plate 2 (v5): record gaps ----
    # Methods: fig_f2_record_gaps_v5
    # 1. Record largest cyclic gap G over all unit dilates: q = 16-1024 (ERDOS30_PAPER_CHECKS_01), q = 2048 in two fields; q = 4096-16384 full searches from the follow-up runs; q = 32768 gaps through 0 only (open marker).
    # 2. Panel a: G over the window (v/k) ln k. Panel b: G over the random model of the maximum, (v/k)(ln k + ln M + 0.5772), M = classes up to translation and reflection.
    qs = [16, 32, 64, 128, 256, 512, 1024, 2048]
    GW = [C[str(q)]["G_over_window"] for q in qs[:-1]] + [X["G_over_window"]]
    GR = [C[str(q)]["G_over_random"] for q in qs[:-1]] + [X["G_over_random"]]
    qb = [4096, 8192, 16384]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.8))
    a.plot(qs + qb, GW + [BIG[q][0] / win(q) for q in qb], "o-", color=BLUE, ms=4, lw=1)
    a.plot([32768], [BIG[32768][0] / win(32768)], "o", mfc=T["bg"], mec=BLUE, ms=4.5)
    a.text(32768 * 0.9, BIG[32768][0] / win(32768) - 0.3, "q = 32768:\nthrough 0 only", fontsize=7, color=GREY, va="top", ha="right")
    a.set_xscale("log", base=2); a.set_xticks([16, 128, 1024, 8192]); a.set_xticklabels(["16", "128", "1024", "8192"])
    a.set_xlabel("q"); a.set_ylabel("G / ((v/k) ln k)"); a.set_title("Record gap in window lengths"); a.margins(0.06)
    b.plot(qs + qb, GR + [BIG[q][0] / rnd(q, BIG[q][1]) for q in qb], "o-", color=GOLD, ms=4, lw=1)
    b.plot([32768], [BIG[32768][0] / rnd(32768, BIG[32768][1])], "o", mfc=T["bg"], mec=GOLD, ms=4.5)
    b.axhline(1, color=GREY, lw=0.8, ls=":")
    b.set_xscale("log", base=2); b.set_xticks([16, 128, 1024, 8192]); b.set_xticklabels(["16", "128", "1024", "8192"])
    b.set_xlabel("q"); b.set_ylabel("G / random-model maximum"); b.set_title("Below the model to q = 128, above from 256"); b.margins(0.08)
    for L, A_ in zip("ab", (a, b)): panel_letter(A_, L)
    fig.tight_layout(); n = f"fig_f2_record_gaps_v5_{tname}.png"; fig.savefig(n); check(fig, n); plt.close(fig)

    # ---- Plate 7: labels ----
    # Methods: fig_f7_labels
    # 1. Panel a: least number of short gaps (length <= L) forced in a planar set, L = 1..16: the forced-short-gap staircase (largest j with 1 + C(j,2) <= L), the span-only several-centres minimum and the labelled exact-cover minimum (follow-up run, checked here to L = 15).
    # 2. Panel b: record gap through 0 over all dilates divided by the doubling model (gap through a point at half density, maximised over M independent classes), and the best gap avoiding 0 divided by the ordinary-gap model; heuristic, classes are not independent.
    Ls = list(range(1, 17))
    lab = [1, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6]
    spo = [1, 2, 2, 3, 3, 3, 4, 4, 4, 5, 5, 5, 5, 5, 6, 6]
    old = [max(j for j in range(1, 10) if 1 + j * (j - 1) // 2 <= L) for L in Ls]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.9))
    a.step(Ls, old, where="post", color=GREY, lw=1.1, label="1 + C(j,2) staircase")
    a.step(Ls, spo, where="post", color=BLUE, lw=1.4, label="span-only, several centres")
    a.step(Ls, lab, where="post", color=GOLD, lw=1.8, ls="--", label="labelled: each length once")
    a.annotate("L = 14: 5 gaps fail,\n6 are needed", (14, 6), xytext=(10.0, 2.0), fontsize=7, color=GOLD,
               arrowprops=dict(arrowstyle="-", color=GOLD, lw=0.7))
    a.set_xlabel("window L"); a.set_ylabel("short gaps forced"); a.set_title("Keeping the labels forces one more gap")
    a.set_xlim(0.5, 16.5); a.set_ylim(0.5, 6.9); a.legend(loc="upper left", fontsize=7, labelcolor=FG)
    qq = [4096, 8192, 16384, 32768]
    anc = [0.942, 0.974, 1.006, 0.949]
    b.plot(qq, anc, "o-", color=GOLD, ms=4, lw=1, label="gap through 0 / doubling model")
    b.plot([16384], [1.007], "s", mfc="none", mec=BLUE, mew=1.4, ms=9, label="best gap avoiding 0 / ordinary model")
    b.axhline(1, color=GREY, lw=0.8, ls=":")
    b.set_xscale("log", base=2); b.set_xticks(qq); b.set_xticklabels([str(q) for q in qq])
    b.set_ylim(0.85, 1.12); b.set_xlabel("q"); b.set_ylabel("record / model"); b.set_title("Doubling explains the zero address")
    b.legend(loc="lower left", fontsize=7, labelcolor=FG)
    for L, A_ in zip("ab", (a, b)): panel_letter(A_, L)
    fig.tight_layout(); n = f"fig_f7_labels_{tname}.png"; fig.savefig(n); check(fig, n); plt.close(fig)
