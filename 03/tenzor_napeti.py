"""Obrázek k tenzoru napětí a rovnováze sil na malém elementu.

Spuštění:  python tenzor_napeti.py   (potřebuje matplotlib)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

MODRA, ORANZOVA, SEDA, TMAVA = "#2a78d6", "#d9660b", "#5f6b7a", "#1f2933"


def sipka(ax, z, do, barva):
    ax.annotate("", xy=do, xytext=z, arrowprops=dict(arrowstyle="-|>", color=barva, lw=2.2,
                                                     shrinkA=0, shrinkB=0, mutation_scale=15))


def ctverec(ax, nazev):
    ax.add_patch(Rectangle((0, 0), 1, 1, fc="#f3e6d3", ec=TMAVA, lw=1.4))
    ax.set_aspect("equal")
    ax.set_xlim(-0.95, 2.05)
    ax.set_ylim(-0.62, 1.65)
    ax.axis("off")
    ax.set_title(nazev, fontsize=12)


fig, axs = plt.subplots(1, 2, figsize=(12, 4.8), layout="constrained")
t = dict(fontsize=13, va="center")

ax = axs[0]
ctverec(ax, "Kladné směry komponent napětí")
o = 0.07                                       # odstup smykových šipek od stěny
sipka(ax, (1, 0.5), (1.45, 0.5), MODRA)
sipka(ax, (0, 0.5), (-0.45, 0.5), MODRA)
sipka(ax, (0.5, 1), (0.5, 1.4), MODRA)
sipka(ax, (0.5, 0), (0.5, -0.4), MODRA)
sipka(ax, (1 + o, 0.12), (1 + o, 0.88), ORANZOVA)
sipka(ax, (-o, 0.88), (-o, 0.12), ORANZOVA)
sipka(ax, (0.12, 1 + o), (0.88, 1 + o), ORANZOVA)
sipka(ax, (0.88, -o), (0.12, -o), ORANZOVA)
ax.text(1.48, 0.5, r"$\sigma_{11}$", color=MODRA, **t)
ax.text(-0.48, 0.5, r"$\sigma_{11}$", color=MODRA, ha="right", **t)
ax.text(0.5, 1.5, r"$\sigma_{22}$", color=MODRA, ha="center", **t)
ax.text(0.5, -0.5, r"$\sigma_{22}$", color=MODRA, ha="center", **t)
ax.text(1.12, 0.86, r"$\sigma_{21}$", color=ORANZOVA, **t)
ax.text(-0.12, 0.14, r"$\sigma_{21}$", color=ORANZOVA, ha="right", **t)
ax.text(0.92, 1.12, r"$\sigma_{12}$", color=ORANZOVA, **t)
ax.text(0.08, -0.12, r"$\sigma_{12}$", color=ORANZOVA, ha="right", **t)
sipka(ax, (-0.85, -0.5), (-0.5, -0.5), SEDA)
sipka(ax, (-0.85, -0.5), (-0.85, -0.15), SEDA)
ax.text(-0.47, -0.5, "$x_1$", color=SEDA, **t)
ax.text(-0.85, -0.07, "$x_2$", color=SEDA, ha="center", **t)

ax = axs[1]
ctverec(ax, "Rovnováha sil ve směru $x_1$")
sipka(ax, (0, 0.5), (-0.4, 0.5), MODRA)
sipka(ax, (1, 0.5), (1.55, 0.5), MODRA)
sipka(ax, (0.12, 1 + o), (0.98, 1 + o), ORANZOVA)
sipka(ax, (0.88, -o), (0.25, -o), ORANZOVA)
sipka(ax, (0.35, 0.5), (0.65, 0.5), SEDA)
ax.text(0.5, 0.62, "$f_1$", color=SEDA, ha="center", **t)
ax.text(-0.44, 0.5, r"$\sigma_{11}$", color=MODRA, ha="right", **t)
ax.text(1.12, 0.68, r"$\sigma_{11}+\frac{\partial\sigma_{11}}{\partial x_1}\Delta x_1$",
        color=MODRA, **t)
ax.text(0.5, 1.26, r"$\sigma_{12}+\frac{\partial\sigma_{12}}{\partial x_2}\Delta x_2$",
        color=ORANZOVA, ha="center", **t)
ax.text(0.16, -0.12, r"$\sigma_{12}$", color=ORANZOVA, ha="right", **t)
ax.annotate("", xy=(1, -0.3), xytext=(0, -0.3), arrowprops=dict(arrowstyle="<->", color=SEDA))
ax.text(0.5, -0.42, r"$\Delta x_1$", color=SEDA, ha="center", **t)
fig.savefig("tenzor_napeti.png", dpi=150)
