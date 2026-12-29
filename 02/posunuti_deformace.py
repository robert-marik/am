"""Obrázek: proč deformaci nepopisuje posunutí.  Spuštění: python posunuti_deformace.py  (numpy, matplotlib)

Dole konzola zatížená silou na volném konci, řešení z nosníkové teorie (vliv smyku zanedbán).
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

MODRA, ORANZOVA, SEDA, TMAVA = "#2a78d6", "#d9660b", "#5f6b7a", "#1f2933"
fig = plt.figure(figsize=(11, 7.4), layout="constrained")
g = fig.add_gridspec(2, 6, height_ratios=[1.15, 1])

# --- čtverec materiálu ---------------------------------------------------------------
fi = np.radians(14)
R = np.array([[np.cos(fi), -np.sin(fi)], [np.sin(fi), np.cos(fi)]])
c = np.array([0.5, 0.5])
pripady = (
    ("Posunutí", lambda X: X + [0.6, 0.3], MODRA, "všechny body se posunuly\ntvar se nezměnil",
     r"$\vec U\neq\vec 0,\quad \varepsilon=0$"),
    ("Pootočení", lambda X: (X - c) @ R.T + c, MODRA, "každý bod se posunul jinak\ntvar se nezměnil",
     r"$\vec U\neq\vec 0,\quad \varepsilon=0$"),
    ("Protažení", lambda X: X * [1.3, 1], ORANZOVA, "levý okraj zůstal na místě\ntvar se změnil",
     r"$\vec U\neq\vec 0,\quad \varepsilon\neq 0$"),
)
obvod = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], float)
body = np.array([[x, y] for x in (0, 0.5, 1) for y in (0, 0.5, 1)])
for i, (nazev, f, barva, popis, vzorec) in enumerate(pripady):
    ax = fig.add_subplot(g[0, 2 * i:2 * i + 2])
    ax.plot(*obvod.T, "--", color=SEDA, lw=1.2)
    N = f(obvod)
    ax.fill(*N.T, color=barva, alpha=0.18, lw=0)
    ax.plot(*N.T, color=barva, lw=2)
    for a, b in zip(body, f(body)):
        ax.plot(*a, "o", color=SEDA, ms=3)
        if np.hypot(*(b - a)) > 1e-6:
            ax.annotate("", xy=b, xytext=a, arrowprops=dict(arrowstyle="-|>", color=TMAVA, lw=1.3,
                                                            shrinkA=0, shrinkB=0, mutation_scale=9))
    ax.set_title(nazev, fontsize=12, weight="bold")
    ax.text(0.7, -0.27, vzorec, ha="center", va="top", fontsize=13)
    ax.text(0.7, -0.5, popis, ha="center", va="top", color=SEDA)
    ax.set(xlim=(-0.25, 1.75), ylim=(-0.85, 1.4), aspect="equal")
    ax.axis("off")

# --- konzola (délka 1, výška h, průhyb konce w) --------------------------------------
h, w = 0.16, 0.25
x, y = np.meshgrid(np.linspace(0, 1, 300), np.linspace(-h / 2, h / 2, 40))
v = -w * (3 * x ** 2 - x ** 3) / 2                 # průhyb
u = -y * (-w * (6 * x - 3 * x ** 2) / 2)           # posunutí podél osy
eps = -y * (-w * (6 - 6 * x) / 2)                  # derivace u podle x
velikost = np.hypot(u, v)
i, j = np.unravel_index(velikost.argmax(), v.shape), np.unravel_index(eps.argmax(), v.shape)
print("největší posunutí v x =", x[i], " největší protažení v x =", x[j], "y =", y[j],
      " kontrola derivace:", np.abs(np.gradient(u, x[0], axis=1) - eps)[:, 2:-2].max())
for k, (pole, mapa, meze, nazev) in enumerate((
        (velikost, "Purples", (0, velikost.max()), r"Velikost posunutí $|\vec U|$"),
        (eps, "RdBu_r", (-eps.max(), eps.max()), r"Deformace $\varepsilon_{11}$ (červená tah, modrá tlak)"))):
    ax = fig.add_subplot(g[1, 3 * k:3 * k + 3])
    ax.pcolormesh(x + u, y + v, pole, cmap=mapa, vmin=meze[0], vmax=meze[1], shading="gouraud")
    X, Y = x + u, y + v
    ax.plot(np.r_[X[0], X[:, -1], X[-1][::-1], X[::-1, 0]], np.r_[Y[0], Y[:, -1], Y[-1][::-1], Y[::-1, 0]],
            color=TMAVA, lw=1.2)
    ax.fill([-0.07, 0, 0, -0.07], [-0.2, -0.2, 0.2, 0.2], color="#c9ced6", hatch="///", ec=SEDA, lw=0)
    ax.plot([0, 0], [-0.2, 0.2], color=TMAVA, lw=2)
    ax.annotate("", xy=(X[-1, -1], Y[-1, -1]), xytext=(X[-1, -1], Y[-1, -1] + 0.17),
                arrowprops=dict(arrowstyle="-|>", color=TMAVA, lw=2.2, shrinkA=0, shrinkB=0))
    ax.set_title(nazev, fontsize=12, weight="bold")
    sip = dict(arrowstyle="-", color=SEDA)
    if k == 0:
        ax.annotate("největší hodnota", (0.98, -w - 0.03), (0.6, -0.36), color=TMAVA, arrowprops=sip)
        ax.annotate("téměř nula", (0.05, -0.03), (0.08, -0.25), color=TMAVA, arrowprops=sip)
    else:
        ax.annotate("téměř nula", (0.98, -w - 0.03), (0.6, -0.36), color=TMAVA, arrowprops=sip)
        ax.annotate("největší tah,\nzde hrozí zlomení", (0.02, h / 2 - 0.005), (0.16, 0.13), color=TMAVA,
                    arrowprops=sip)
    ax.set(xlim=(-0.09, 1.1), ylim=(-0.42, 0.24), aspect="equal")
    ax.axis("off")
fig.savefig("posunuti_deformace.png", dpi=150)
