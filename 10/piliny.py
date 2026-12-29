"""Samovznícení hromady pilin: rovnice u' = delta*exp(u) - u.

Spuštění: python piliny.py  (numpy, matplotlib)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

MODRA, ORANZOVA, SEDA, TMAVA = "#2a78d6", "#d9660b", "#5f6b7a", "#1f2933"


def reseni(delta, u0=0.0, konec=30.0, dt=0.001, strop=8.0):
    """Metoda Runge-Kutta, výpočet končí při překročení hodnoty `strop`."""
    f = lambda u: delta * np.exp(u) - u
    t, u = [0.0], [u0]
    while t[-1] < konec and u[-1] < strop:
        k1 = f(u[-1]); k2 = f(u[-1] + dt * k1 / 2)
        k3 = f(u[-1] + dt * k2 / 2); k4 = f(u[-1] + dt * k3)
        u.append(u[-1] + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6)
        t.append(t[-1] + dt)
    return np.array(t), np.array(u)


def stacionarni(delta):
    """Dolní (stabilní) a horní (nestabilní) stacionární bod půlením intervalu."""
    f = lambda u: delta * np.exp(u) - u
    vysledek = []
    for a, b in ((0.0, 1.0), (1.0, 20.0)):
        for _ in range(80):
            s = (a + b) / 2
            a, b = (s, b) if f(a) * f(s) > 0 else (a, s)
        vysledek.append(a)
    return vysledek


if __name__ == "__main__":
    kriticke = np.exp(-1)
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.4), layout="constrained")
    u = np.linspace(0, 3, 200)
    axs[0].plot(u, u, color=TMAVA, lw=2)
    axs[0].text(2.55, 2.28, "ztráty $u$", color=TMAVA)
    for nasobek, barva, popis in ((0.6, MODRA, "malá hromada"), (1, SEDA, "kritická velikost"),
                                  (1.1, ORANZOVA, "velká hromada")):
        d = nasobek * kriticke
        axs[0].plot(u, d * np.exp(u), color=barva, lw=2, label=popis)
        t, r = reseni(d)
        axs[1].plot(t, r, color=barva, lw=2, label=popis)
        if r[-1] >= 8:
            print(f"{popis}: nekontrolovaný růst v čase {t[-1]:.2f}")
        else:
            print(f"{popis}: hodnota na konci {r[-1]:.3f}")
    s = stacionarni(0.6 * kriticke)
    print("stacionární body pro 0.6 násobek kritické velikosti:", np.round(s, 3))
    axs[0].plot(s[0], s[0], "o", color=MODRA, ms=9)
    axs[0].plot(s[1], s[1], "o", color=MODRA, ms=9, mfc="white", mew=2)
    axs[0].annotate("stabilní", (s[0], s[0]), (0.02, 0.95), color=MODRA,
                    arrowprops=dict(arrowstyle="-", color=MODRA))
    axs[0].annotate("nestabilní", (s[1], s[1]), (2.3, 1.45), color=MODRA,
                    arrowprops=dict(arrowstyle="-", color=MODRA))
    t, r = reseni(0.6 * kriticke, u0=s[1] + 0.05)
    axs[1].plot(t, r, color=MODRA, lw=2, ls="--", label="malá, ale navršená horká")
    axs[0].set(xlabel="bezrozměrné přehřátí $u$", ylim=(0, 3), xlim=(0, 3),
               title=r"Výroba tepla $\delta e^u$ a ztráty")
    axs[1].set(xlabel=r"bezrozměrný čas $\tau$", ylabel="bezrozměrné přehřátí $u$", ylim=(0, 5),
               xlim=(0, 15), title="Vývoj teploty")
    for ax in axs:
        ax.grid(color="#e3e6ea")
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(frameon=False, loc="upper left" if ax is axs[0] else "upper center", fontsize=9)
    fig.savefig("piliny.png", dpi=150)
    dT = 10 / np.log(2)
    u1 = 3 / dT
    print(f"Delta T = {dT:.1f}, u1 = {u1:.3f}, L_krit/L = {np.exp(u1 - 1) / u1:.2f}")
