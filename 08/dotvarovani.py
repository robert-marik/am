"""Obrázek: konečný průhyb ze tří měření.  Spuštění: python dotvarovani.py  (numpy, matplotlib)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

MODRA, ORANZOVA, SEDA = "#2a78d6", "#d9660b", "#5f6b7a"


def konecny(w1, w2, w3):
    q = (w3 - w2) / (w2 - w1)
    return w1 + (w2 - w1) / (1 - q), q


fig, ax = plt.subplots(figsize=(8.5, 4.2), layout="constrained")
t = np.linspace(0, 7, 200)
w, q = konecny(12, 14, 15)
ax.plot(t, w - (w - 12) * q ** t, color=MODRA, lw=2.2, label="řešení diferenciální rovnice")
ax.plot([0, 1, 2], [12, 14, 15], "o", color=ORANZOVA, ms=9, label="měření", zorder=3)
ax.axhline(w, color=SEDA, ls="--", lw=1.3)
ax.text(6.95, w + 0.1, r"konečný průhyb $w_\infty$", ha="right", color=SEDA)
for i, (a, b) in enumerate(((12, 14), (14, 15))):
    ax.plot([i, i + 1], [a, a], color=SEDA, lw=1)
    ax.annotate("", xy=(i + 1, b), xytext=(i + 1, a), arrowprops=dict(arrowstyle="<->", color=SEDA))
    ax.text(i + 1.08, (a + b) / 2 - 0.15, f"$d_{i + 1}$", color=SEDA, fontsize=12)
ax.set(xlabel="čas (počet intervalů mezi měřeními)", ylabel="průhyb [mm]", ylim=(11.5, 16.8), xlim=(-0.2, 7))
ax.grid(color="#e3e6ea")
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="lower right")
fig.savefig("dotvarovani.png", dpi=150)
print("w_inf, q:", konecny(12, 14, 15), " vzorec:", (12 * 15 - 14 ** 2) / (12 + 15 - 28))
print("chyba 0.2 mm ve tretim mereni:", konecny(12, 14, 15.2)[0], konecny(12, 14, 14.8)[0])
