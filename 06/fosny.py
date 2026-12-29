"""Obrázek: volně položené a slepené fošny.  Spuštění: python fosny.py  (numpy, matplotlib)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SEDA, TMAVA = "#5f6b7a", "#1f2933"
fig, axs = plt.subplots(2, 2, figsize=(11, 5), layout="constrained",
                        gridspec_kw=dict(width_ratios=[2.6, 1]))
x = np.linspace(-1, 1, 300)
h = 0.13
tvar = (1 - x ** 2) * (5 - x ** 2) / 5          # průhyb prostého nosníku, spojité zatížení
sklon = np.gradient(tvar, x)
krivost = 1 - x ** 2
for r, (nazev, w0, vrstvy) in enumerate((
        ("Volně položené: každá fošna se ohýbá sama", 0.22, ((-h, 0), (0, h))),
        ("Slepené: jeden dvakrát vyšší průřez", 0.055, ((-h, h),)))):
    ax = axs[r, 0]
    for a, b in vrstvy:
        s = (a + b) / 2                          # neutrální osa vrstvy
        yy = np.linspace(a, b, 40)[:, None]
        X = x + (yy - s) * w0 * sklon
        Y = yy - w0 * tvar
        if b == 0:                               # spodní fošna se dotýká horní
            Y = Y - h * (np.sqrt(1 + (w0 * sklon) ** 2) - 1)
        E = -(yy - s) * w0 * krivost
        ax.pcolormesh(X, Y, E, cmap="RdBu_r", vmin=-0.015, vmax=0.015, shading="gouraud")
        ax.plot(np.r_[X[0], X[-1][::-1], X[0][0]], np.r_[Y[0], Y[-1][::-1], Y[0][0]],
                color=TMAVA, lw=1.2)
    ax.plot([-0.97, 0.97], [-h - 0.035] * 2, "^", color=TMAVA, ms=9)
    ax.set_xlim(-1.08, 1.08)
    ax.set_ylim(-0.4, 0.2)
    ax.axis("off")
    ax.set_title(nazev, loc="left", fontsize=11)
    ax = axs[r, 1]
    for a, b in vrstvy:
        s = (a + b) / 2
        e = np.array([-(a - s), -(b - s)]) * w0
        ax.fill_betweenx([a, b], e, 0, color="#f6c9a3", lw=0)
        ax.plot(e, [a, b], color=TMAVA, lw=2)
    ax.axvline(0, color=SEDA, lw=1)
    ax.set_xlim(-0.018, 0.018)
    ax.set_xticks([])
    ax.set_yticks([-h, 0, h], ["dole", "spára", "nahoře"])
    ax.spines[["top", "right", "bottom"]].set_visible(False)
    ax.set_title(r"$\varepsilon_{11}$ uprostřed rozpětí", fontsize=11)
fig.savefig("fosny.png", dpi=150)
