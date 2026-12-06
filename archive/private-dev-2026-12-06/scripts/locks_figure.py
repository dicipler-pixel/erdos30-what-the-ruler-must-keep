# SCRIPT: ERDOS30_LOCKS_FIGURE_01
# Plate 6 of the final paper, version 4: locks, detours and the next wall. Drawn light (PDF) and dark (HTML).
# Data: the wall-count theorem (computed from its formula and checked by FACE_LAB_NEXT_WALL_CHECK_01 for k = 4..12),
# the noise-cancelled probe residuals (SIDON_TWIN_LADDER_NOISECANCEL_01, saved as twin_ladder_noisecancel.json),
# and the two-step shortening route (REARRANGE_THEN_SHORTEN_ROLE_SWAP_01).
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
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from math import comb
J = json.load(open("/home/claude/periodic-primes-private/research/sidon-fft-next-obstruction-2026-12-05/twin_ladder_noisecancel.json"))
THEMES = {"dark": dict(bg="#060b1a", fg="#e6dfcd", muted="#a9b0c0", blue="#7fa6e8", gold="#e2bd6c", red="#ef8a7a", violet="#9d86f0"),
          "light": dict(bg="white", fg="#1a1a1a", muted="#6f6f6f", blue="#1f5fa8", gold="#c07a17", red="#b2182b", violet="#6a51a3")}
route = [(0, 2, 11, 12, 18, 32, 37, 40), (0, 1, 10, 12, 18, 33, 37, 40), (0, 1, 10, 13, 18, 33, 37, 39)]
for tname, T in THEMES.items():
    apply_figure_style(sizes=(9, 8, 7))
    plt.rcParams.update({"figure.facecolor": T["bg"], "axes.facecolor": T["bg"], "savefig.facecolor": T["bg"], "text.color": T["fg"],
                         "axes.labelcolor": T["fg"], "axes.edgecolor": T["muted"], "xtick.color": T["muted"], "ytick.color": T["muted"], "axes.titlecolor": T["fg"]})
    # Methods: fig_f6_locks
    # 1. Panel a: distinct wall directions C(k+1,4)+k-3 of the k-mark gap space at fixed diameter (walls minus the two end pairs), from the proved count, k = 4..16.
    # 2. Panel b: mean repeated distances a one-tick probe creates on the optimal ruler, minus the chance background (changed distances x used distances / D); single, twin and ladder probes.
    # 3. Panel c: the three rulers of one verified two-step route from span 40 to span 39; moved marks in gold.
    fig = plt.figure(figsize=(7.2, 5.6)); gs = fig.add_gridspec(2, 2, height_ratios=[1, 0.9])
    a = fig.add_subplot(gs[0, 0]); b = fig.add_subplot(gs[0, 1]); c = fig.add_subplot(gs[1, :])
    ks = list(range(4, 17)); dirs = [comb(k + 1, 4) + k - 3 for k in ks]
    a.plot(ks, dirs, "o-", color=T["blue"], ms=3.5, lw=1); a.set_yscale("log")
    a.plot([5], [17], "o", color=T["gold"], ms=7)
    a.annotate("5 marks: 17 directions\n= the 34-face solid", (5, 17), xytext=(7.2, 9), fontsize=7, color=T["gold"], arrowprops=dict(arrowstyle="-", color=T["gold"], lw=0.7))
    a.set_xlabel("marks k"); a.set_ylabel("wall directions"); a.set_title("Walls grow like k^4/24"); a.margins(0.06)
    names = ["8", "9", "10", "11A", "12", "13", "14", "15", "16"]; xs = [8, 9, 10, 11, 12, 13, 14, 15, 16]
    for kind, col, mk in (("single", T["muted"], "o"), ("twin", T["blue"], "s"), ("ladder", T["gold"], "D")):
        b.plot(xs, [J[n][kind]["mean_residual"] for n in names], mk + "-", color=col, ms=3.5, lw=1, label=kind)
    b.axhline(0, color=T["muted"], lw=0.7, ls=":")
    b.set_xlabel("marks k (optimal rulers)"); b.set_ylabel("cost minus chance"); b.set_title("Runs slide quieter than chance")
    b.legend(fontsize=7, loc="lower left", labelcolor=T["fg"]); b.margins(0.06)
    for r, (x, lab) in enumerate(zip(route, ["start, span 40", "step 1: marks 2, 3, 6 move", "step 2: mark 4 and the end move, span 39"])):
        y = 2 - r; c.plot([0, 40], [y, y], color=T["muted"], lw=1)
        prev = route[r - 1] if r else x
        for i, v in enumerate(x):
            moved = r > 0 and v != prev[i]
            c.plot(v, y, "o", color=T["gold"] if moved else T["blue"], ms=6 if moved else 4.5)
        c.text(41.0, y, lab, fontsize=7, color=T["fg"], va="center")
    c.set_xlim(-1, 58); c.set_ylim(-0.6, 2.6); c.set_yticks([]); c.set_xlabel("position"); c.set_title("A locked ruler shortens after one rearranging step")
    for s in ("left", "right", "top"): c.spines[s].set_visible(False)
    for L, A_ in zip("abc", (a, b, c)): panel_letter(A_, L)
    fig.tight_layout(); n = f"fig_f6_locks_{tname}.png"; fig.savefig(n)
    f = {k: v for k, v in render_check(fig, final_width_in=7.2, min_pt=7).items() if v}; print(n, f or "nothing found"); plt.close(fig)
