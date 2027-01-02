"""Obrázek: prkno v kmeni před vyschnutím a po něm.  Spuštění: python prkno_sesychani.py  (numpy, matplotlib)

Zobrazení bez vnitřního napětí: vzdálenost od dřeně se zkrátí o sR, délka podél letokruhu o sT.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon
import numpy as np

CERVENA, MODRA, SEDA, TMAVA = "#b0300f", "#1f5fa8", "#5f6b7a", "#1f2933"
DREVO, LETOKRUH = "#f6d9a2", "#c48a45"
sR, sT = 0.04, 0.08
b, d, t = 160, 90, 25          # šířka prkna, vzdálenost od dřeně, tloušťka (mm)
K = 3                          # zvětšení deformace v obrázku


def vyschnuti(x, y, k=1):
    """Poloha bodu po vyschnutí, počátek je v dřeni."""
    r = np.hypot(x, y) * (1 - sR * k)
    fi = np.arctan2(x, y) * (1 - sT * k) / (1 - sR * k)
    return r * np.sin(fi), r * np.cos(fi)


def prohnuti(k=1):
    return vyschnuti(b / 2, d, k)[1] - vyschnuti(0, d, k)[1]


print("prohnutí přesněji", prohnuti(), "mm, odhad", (sT - sR) * b ** 2 / 4 / d, "mm")

s = np.linspace(-1, 1, 200)
obrys = np.array([np.r_[s * b / 2, s[::-1] * b / 2],
                  np.r_[0 * s + d, 0 * s + d + t]])
polomery = np.arange(8, 162, 9)
uhly = np.linspace(-np.pi, np.pi, 721)


def prkno(ax, k, posun=0):
    """Prkno s letokruhy a vlastními směry, k = 0 před vyschnutím."""
    X, Y = vyschnuti(*obrys, k)
    p = Polygon(np.c_[X, Y + posun], fc=DREVO, ec=TMAVA, lw=1.8, zorder=3)
    ax.add_patch(p)
    for r in polomery:
        x, y = vyschnuti(r * np.sin(uhly), r * np.cos(uhly), k)
        c, = ax.plot(x, y + posun, color=LETOKRUH, lw=1.8, zorder=4)
        c.set_clip_path(p)


def sipka(ax, a, c, text, kde, **kw):
    ax.annotate("", xy=a, xytext=c, zorder=6,
                arrowprops=dict(arrowstyle="<|-|>", color=TMAVA, lw=1.2, shrinkA=0, shrinkB=0, mutation_scale=9))
    ax.text(*kde, text, color=TMAVA, fontsize=13, zorder=7, **kw)


fig = plt.figure(figsize=(11, 5), layout="constrained")
g = fig.add_gridspec(2, 2, width_ratios=[1, 1.25])

# --- kmen ----------------------------------------------------------------------------
ax = fig.add_subplot(g[:, 0])
ax.add_patch(Circle((0, 0), 170, fc="#5b3a25", lw=0))
ax.add_patch(Circle((0, 0), 162, fc="#ead9c3", lw=0))
for r in polomery:
    ax.add_patch(Circle((0, 0), r, fill=False, ec="#c9ae8d", lw=1))
prkno(ax, 0)
ax.plot(0, 0, "o", color=TMAVA, ms=5, zorder=6)
bila = dict(fc="#ead9c3", ec="none", pad=1.5)
ax.text(0, -9, "dřeň", ha="center", va="top", color=TMAVA, fontsize=11, bbox=bila, zorder=7)
sipka(ax, (0, 0), (0, d), "$d$", (7, 42), va="center", bbox=bila)
sipka(ax, (-b / 2, d - 9), (b / 2, d - 9), "$b$", (42, d - 15), ha="center", va="top", bbox=bila)
ax.set_title("Poloha prkna v kmeni", fontsize=12, weight="bold")
ax.set(xlim=(-174, 174), ylim=(-174, 174), aspect="equal")
ax.axis("off")

# --- prkno před vyschnutím a po něm --------------------------------------------------
for i, (k, nazev) in enumerate(((0, "Před vyschnutím"), (K, f"Po vyschnutí (deformace {K}× zvětšena)"))):
    ax = fig.add_subplot(g[i, 1])
    posun = d - vyschnuti(0, d, k)[1]       # střed spodní plochy necháme na místě
    prkno(ax, k, posun)
    for x0 in (-0.36 * b, 0, 0.36 * b):
        x, y = vyschnuti(x0, d + t / 2, k)
        n = np.array([x, y]) / np.hypot(x, y)
        for (u, v), barva in (((n[0], n[1]), CERVENA), ((n[1], -n[0]), MODRA)):
            ax.plot([x - 8 * u, x + 8 * u], [y + posun - 8 * v, y + posun + 8 * v], color=barva, lw=3.2,
                    zorder=5, solid_capstyle="round")
    if k:
        ax.plot(*np.c_[obrys, obrys[:, :1]], "--", color=SEDA, lw=1.3, zorder=5)
        x, y = vyschnuti(b / 2, d, k)
        ax.plot([0, b / 2 + 8], [d, d], color=TMAVA, lw=0.8, zorder=6)
        ax.plot([x, b / 2 + 8], [y + posun] * 2, color=TMAVA, lw=0.8, zorder=6)
        sipka(ax, (b / 2 + 6, d), (b / 2 + 6, y + posun), "$p$", (b / 2 + 10, (d + y + posun) / 2), va="center")
    else:
        ax.text(-b / 2, d - 7, "směr $R$", color=CERVENA, fontsize=12, weight="bold", va="top")
        ax.text(-b / 2 + 36, d - 7, "směr $T$", color=MODRA, fontsize=12, weight="bold", va="top")
    ax.set_title(nazev, fontsize=12, weight="bold")
    ax.set(xlim=(-92, 102), ylim=(d - 20, d + t + 14), aspect="equal")
    ax.axis("off")
fig.savefig("prkno_sesychani.png", dpi=150, bbox_inches="tight", pad_inches=0.1)
