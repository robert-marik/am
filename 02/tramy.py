"""Stropní trám a trám nesoucí balkon: složky tenzoru deformace metodou konečných prvků.

Používá řešič mkp_2d.py z případové studie (složka mkp).
Spuštění:  python tramy.py   (potřebuje numpy, scipy, matplotlib)
Jednotky: mm, N, MPa. Osa x vede podél trámu (podél vláken), osa y svisle vzhůru.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "mkp"))
import mkp_2d as m

SIRKA, VYSKA = 100.0, 200.0        # průřez trámu [mm]
ULOZENI = 100.0                    # délka uložení na podpoře [mm]
Q = 2.5                            # zatížení [N/mm] = [kN/m]
# konstrukční smrkové dřevo třídy C24
E_X, E_Y, G_XY = 11000.0, 370.0, 690.0
NU = 0.4                           # Poissonova čísla nu_xy, nu_xz, nu_yz

STROP = dict(delka=4100.0, podpory=(50.0, 4050.0), zatizeni=(0.0, 4100.0))
BALKON = dict(delka=4550.0, podpory=(50.0, 3050.0), zatizeni=(0.0, 4550.0))
BALKON_JEN_VENKU = dict(BALKON, zatizeni=(3050.0, 4550.0))


def reakce(podpory, zatizeni, **_):
    """Reakce v podporách z rovnováhy sil a momentů [N]."""
    a, b = podpory
    z0, z1 = zatizeni
    F = Q * (z1 - z0)
    Rb = F * ((z0 + z1) / 2 - a) / (b - a)
    return F - Rb, Rb


def moment(x, podpory, zatizeni, **_):
    """Ohybový moment z nosníkové teorie; kladný táhne spodní vlákna [N mm]."""
    R = reakce(podpory, zatizeni)
    M = sum(r * np.maximum(x - p, 0) for r, p in zip(R, podpory))
    z0, z1 = zatizeni
    return M - Q * (np.maximum(x - z0, 0) ** 2 - np.maximum(x - z1, 0) ** 2) / 2


def spojite(uzly, y, x0, x1, p):
    """Uzlové síly od svislého zatížení p [N/mm] na úseku (x0, x1) hrany ve výšce y."""
    f = np.zeros(2 * len(uzly))
    hrana = np.flatnonzero(np.isclose(uzly[:, 1], y)
                           & (uzly[:, 0] > x0 - 1e-6) & (uzly[:, 0] < x1 + 1e-6))
    hrana = hrana[np.argsort(uzly[hrana, 0])]
    d = np.diff(uzly[hrana, 0])
    f[2 * hrana[:-1] + 1] += p * d / 2
    f[2 * hrana[1:] + 1] += p * d / 2
    return f


def spocitej(uloha, prvek=5.0):
    """Vyřeší trám na síti čtverců o straně `prvek`, vrátí složky deformace v prvcích."""
    delka = uloha["delka"]
    uzly, prvky = m.sit_obdelnik(delka, VYSKA, round(delka / prvek), round(VYSKA / prvek))
    C = m.material(E_X, E_Y, NU, G_XY)
    K = m.sestav(uzly, prvky, C, SIRKA)
    f = spojite(uzly, VYSKA, *uloha["zatizeni"], -Q)
    # podpora tlačí na trám rovnoměrně po celé délce uložení
    for r, p in zip(reakce(**uloha), uloha["podpory"]):
        f += spojite(uzly, 0, p - ULOZENI / 2, p + ULOZENI / 2, r / ULOZENI)
    # síly jsou v rovnováze, uchycení jen brání pohybu trámu jako celku
    a, b = (m.uzel(uzly, p, 0) for p in uloha["podpory"])
    u, zbytek = m.vyres(K, f, [2 * a, 2 * a + 1, 2 * b + 1])

    s = m.napeti(uzly, prvky, C, u)
    ex = s[:, 0] / E_X - NU * s[:, 1] / E_X
    ey = -NU * s[:, 0] / E_X + s[:, 1] / E_Y
    ez = -NU * s[:, 0] / E_X - NU * s[:, 1] / E_Y
    gxy = s[:, 2] / G_XY
    stred = (ex + ey + ez) / 3
    # von Misesova ekvivalentní deformace: jedno číslo z deviátoru
    eq = np.sqrt(2 / 3 * ((ex - stred) ** 2 + (ey - stred) ** 2 + (ez - stred) ** 2
                          + gxy ** 2 / 2))
    return dict(uzly=uzly, prvky=prvky, u=u, s=s, ex=ex, ey=ey, gxy=gxy, eq=eq,
                teziste=uzly[prvky].mean(axis=1), zbytek=np.abs(zbytek).max())


def kraj(v, x, nahore, co="ex"):
    """Hodnota na horním nebo dolním povrchu: extrapolace z průměrů dvou krajních vrstev."""
    t, e = v["teziste"], v[co]
    h = v["uzly"][1, 0]
    vrstvy = [VYSKA - h / 2, VYSKA - 1.5 * h] if nahore else [h / 2, 1.5 * h]
    a, b = (e[(abs(t[:, 0] - x) < 2 * h) & (abs(t[:, 1] - y) < h / 2)].mean() for y in vrstvy)
    return a + (a - b) / 2


def zprava(nazev, uloha, v, mista):
    W = SIRKA * VYSKA ** 2 / 6
    print(f"{nazev}: reakce {np.round(reakce(**uloha))} N, zbytek {v['zbytek']:.1e} N")
    for x, nahore in mista:
        teorie = moment(x, **uloha) / W / E_X * (-1 if nahore else 1)
        print(f"  x={x:6.0f} {'nahoře' if nahore else 'dole  '} eps_x = {1e3 * kraj(v, x, nahore):6.3f} ‰"
              f"  (nosník {1e3 * teorie:6.3f} ‰, sigma {teorie * E_X:5.2f} MPa)")
    uy = v["u"][1::2]
    print(f"  nejmenší a největší u_y v ose: "
          f"{uy[np.isclose(v['uzly'][:, 1], VYSKA / 2)].min():.2f}, "
          f"{uy[np.isclose(v['uzly'][:, 1], VYSKA / 2)].max():.2f} mm")
    for co in ("ex", "ey", "gxy", "eq"):
        for k in (np.argmin(v[co]), np.argmax(v[co])):
            print(f"  {co:3s} {1e3 * v[co][k]:7.3f} ‰ v {np.round(v['teziste'][k])}", end="")
        print()


# --------------------------------------------------------------------------- obrázky
MODRA, ORANZOVA, SEDA, TMAVA = "#2a78d6", "#d9660b", "#5f6b7a", "#1f2933"


def kresli_pole(fig, ax, v, uloha, hodnoty, mez, zvetseni=0, cmap="RdBu_r", vmin=None):
    X = v["uzly"][:, 0] + zvetseni * v["u"][0::2]
    Y = v["uzly"][:, 1] + zvetseni * v["u"][1::2]
    obr = ax.tripcolor(X / 1000, Y, v["prvky"], facecolors=1e3 * hodnoty, cmap=cmap,
                       vmin=-mez if vmin is None else vmin, vmax=mez, rasterized=True)
    for p in uloha["podpory"]:
        ax.plot(p / 1000, -8, marker="^", ms=11, color=TMAVA, clip_on=False, mec="white")
    ax.set_xlim(-0.05, uloha["delka"] / 1000 + 0.05)
    ax.axis("off")
    cb = fig.colorbar(obr, ax=ax, pad=0.015, extend="both" if vmin is None else "max")
    cb.set_label("‰")


def obrazek_slozky(v):
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(4, 1, figsize=(10, 6.6), layout="constrained")
    pole = [("ex", 0.7, r"$\varepsilon_{11}$: podél vláken"),
            ("ey", 1.4, r"$\varepsilon_{22}$: napříč vlákny"),
            ("gxy", 0.7, r"$\gamma_{12}=2\varepsilon_{12}$: zkos"),
            ("eq", 1.4, "ekvivalentní (von Misesova) deformace")]
    for ax, (co, mez, nazev) in zip(axs, pole):
        je_eq = co == "eq"
        kresli_pole(fig, ax, v, STROP, v[co], mez, cmap="viridis" if je_eq else "RdBu_r",
                    vmin=0 if je_eq else None)
        ax.set_ylim(-25, VYSKA + 5)
        ax.set_title(nazev, loc="left", fontsize=11)
    fig.savefig("tram_slozky.png", dpi=150)
    plt.close(fig)


def obrazek_tramy(strop, balkon):
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(2, 1, figsize=(10, 6.4), layout="constrained")
    zv = 10
    for ax, v, uloha, nazev in [(axs[0], strop, STROP, "Stropní trám"),
                                (axs[1], balkon, BALKON, "Trám nesoucí balkon")]:
        kresli_pole(fig, ax, v, uloha, v["ex"], 0.7, zvetseni=zv)
        for x in np.linspace(0.1, uloha["delka"] / 1000 - 0.1, 15):
            ax.annotate("", xy=(x, VYSKA + 25), xytext=(x, VYSKA + 65),
                        arrowprops=dict(arrowstyle="-|>", color=SEDA, lw=1))
        ax.set_ylim(-190, VYSKA + 75)
        ax.set_title(nazev, loc="left", fontsize=12)
    sipka = dict(arrowstyle="-|>", color=TMAVA, lw=1.5)
    axs[0].annotate("největší tah: dole uprostřed rozpětí\nkvalitnější strana DOLŮ", xy=(2.05, -112),
                    xytext=(0.9, -150), ha="center", va="center", arrowprops=sipka)
    axs[1].annotate("největší tah: nahoře nad obvodovou zdí\nkvalitnější strana NAHORU",
                    xy=(3.05, VYSKA - 3), xytext=(2.2, -120), ha="center", va="center",
                    arrowprops=sipka)
    axs[1].text(1.5, VYSKA + 78, "interiér", ha="center", color=SEDA)
    axs[1].text(3.8, VYSKA + 78, "balkon", ha="center", color=SEDA)
    fig.savefig("tramy_deformace.png", dpi=150)
    plt.close(fig)


def obrazek_ctverec():
    """Význam složek: co se stane s malým čtvercem."""
    import matplotlib.pyplot as plt
    e = 0.22
    stavy = [(r"$\varepsilon_{11}>0$" + "\nprodloužení ve směru $x_1$", [[e, 0], [0, 0]]),
             (r"$\varepsilon_{22}>0$" + "\nprodloužení ve směru $x_2$", [[0, 0], [0, e]]),
             (r"$\varepsilon_{12}>0$" + "\nzkosení pravého úhlu", [[0, e / 1.4], [e / 1.4, 0]]),
             (r"$\varepsilon=0,\ \omega>0$" + "\npootočení beze změny tvaru", None)]
    fig, axs = plt.subplots(1, 4, figsize=(11, 3.3), layout="constrained")
    ctverec = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]], float)
    for ax, (nazev, J) in zip(axs, stavy):
        A = (np.array([[np.cos(e), -np.sin(e)], [np.sin(e), np.cos(e)]]) if J is None
             else np.eye(2) + np.array(J))
        novy = ctverec @ A.T
        ax.fill(*ctverec.T, fc="none", ec=SEDA, ls="--", lw=1.3)
        ax.fill(*novy.T, fc="#f6c9a3", ec=ORANZOVA, lw=2, alpha=0.8)
        for t in (0.25, 0.5, 0.75):      # vlákna původně rovnoběžná s osou x1
            ax.plot(*(np.array([[0, t], [1, t]]) @ A.T).T, color="#b07a45", lw=1)
        ax.set_aspect("equal")
        ax.set_xlim(-0.3, 1.35)
        ax.set_ylim(-0.1, 1.35)
        ax.axis("off")
        ax.set_title(nazev, fontsize=11)
    fig.savefig("slozky_deformace.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    prvek = float(sys.argv[1]) if len(sys.argv) > 1 else 5.0
    strop, balkon, venku = (spocitej(x, prvek) for x in (STROP, BALKON, BALKON_JEN_VENKU))
    zprava("STROP", STROP, strop, [(2050, False), (2050, True)])
    zprava("BALKON", BALKON, balkon, [(3050, True), (1125, False)])
    zprava("BALKON, zatížen jen venku", BALKON_JEN_VENKU, venku, [(3050, True), (1500, True)])
    if len(sys.argv) == 1:
        import matplotlib
        matplotlib.use("Agg")
        obrazek_ctverec()
        obrazek_slozky(strop)
        obrazek_tramy(strop, balkon)
