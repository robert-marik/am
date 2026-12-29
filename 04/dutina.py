"""Obrázek: vzduch v dutině stěny.  Spuštění: python dutina.py  (matplotlib)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

MODRA, ORANZOVA, SEDA, TMAVA = "#2a78d6", "#d9660b", "#5f6b7a", "#1f2933"


def sipka(ax, z, do, barva, lw=2):
    ax.annotate("", xy=do, xytext=z, arrowprops=dict(arrowstyle="-|>", color=barva, lw=lw,
                                                     shrinkA=0, shrinkB=0, mutation_scale=14))


fig, axs = plt.subplots(1, 2, figsize=(10, 4.8), layout="constrained")
x, y = np.meshgrid(np.linspace(0, 1, 60), np.linspace(0, 2, 60))
for ax, pole in ((axs[0], 1 - x), (axs[1], y / 2)):
    ax.imshow(pole, extent=(0, 1, 0, 2), origin="lower", cmap="RdBu_r", vmin=-0.7, vmax=1.7,
              alpha=0.55, aspect="equal")
    ax.set_xlim(-0.75, 1.75)
    ax.set_ylim(-0.1, 2.1)
    ax.axis("off")
ax = axs[0]
ax.set_title("Teplota se mění vodorovně:\nrotace tíhy je nenulová, vzduch se roztočí", fontsize=11)
for px in (0.14, 0.5, 0.86):
    d = 0.22 + 0.42 * px
    sipka(ax, (px, 1.0 + d / 2), (px, 1.0 - d / 2), TMAVA)
ax.text(0.57, 0.62, r"$\vec f$", color=TMAVA, fontsize=13)
for z, do in (((0.05, 0.3), (0.05, 1.7)), ((0.15, 1.88), (0.85, 1.88)),
              ((0.95, 1.7), (0.95, 0.3)), ((0.85, 0.12), (0.15, 0.12))):
    sipka(ax, z, do, ORANZOVA, 2.6)
ax.text(-0.06, 1.0, "teplá\nstrana", ha="right", va="center", color=SEDA)
ax.text(1.06, 1.0, "studená\nstrana", ha="left", va="center", color=SEDA)
ax = axs[1]
ax.set_title("Teplota se mění jen svisle:\nrotace tíhy je nulová, vzduch může stát", fontsize=11)
for py, d in ((1.65, 0.26), (1.05, 0.42), (0.4, 0.58)):
    for px in (0.2, 0.5, 0.8):
        sipka(ax, (px, py + d / 2), (px, py - d / 2), TMAVA)
ax.text(1.06, 1.85, "teplo", color=SEDA)
ax.text(1.06, 0.1, "chladno", color=SEDA)
fig.savefig("dutina.png", dpi=150, bbox_inches="tight", pad_inches=0.1)
