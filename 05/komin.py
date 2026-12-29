"""Obrázek: komínový efekt v domě.  Spuštění: python komin.py  (matplotlib)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MODRA, ORANZOVA, SEDA, TMAVA = "#2a78d6", "#d9660b", "#5f6b7a", "#1f2933"
fig, axs = plt.subplots(1, 2, figsize=(11, 4.8), layout="constrained",
                        gridspec_kw=dict(width_ratios=[1.7, 1]))
ax = axs[0]
ax.fill([0, 5, 5, 2.5, 0], [0, 0, 6, 7.6, 6], fc="#fbe3cf", ec="none")
for X, Y in (([0, 0], [0, 6]), ([5, 5], [0.85, 5.15]), ([0, 5], [0, 0]), ([0, 2.5, 5], [6, 7.6, 6]),
             ([0, 5], [6, 6]), ([5, 5], [0, 0.35]), ([5, 5], [5.65, 6])):
    ax.plot(X, Y, color=TMAVA, lw=3, solid_capstyle="butt")
ax.plot([0, 3.0], [3, 3], color=SEDA, lw=1.5)
s = dict(arrowstyle="-|>", color=ORANZOVA, lw=2.4, shrinkA=0, shrinkB=0, mutation_scale=16)
m = dict(s, color=MODRA)
ax.annotate("", xy=(4, 5.4), xytext=(4, 0.6), arrowprops=s)
ax.annotate("", xy=(6.6, 5.4), xytext=(4, 5.4), arrowprops=s)
ax.annotate("", xy=(6.6, 0.6), xytext=(6.6, 5.4), arrowprops=m)
ax.annotate("", xy=(4, 0.6), xytext=(6.6, 0.6), arrowprops=m)
ax.text(3.8, 3.9, "$C$", ha="right", fontsize=14, color=ORANZOVA)
ax.text(1.5, 4.4, "teplý lehký\nvzduch", ha="center", color=ORANZOVA)
ax.text(6.85, 3, "studený těžký\nvzduch", va="center", color=MODRA)
ax.annotate("", xy=(-0.7, 5.4), xytext=(-0.7, 0.6), arrowprops=dict(arrowstyle="<->", color=SEDA))
ax.text(-0.9, 3, "$H$", ha="right", va="center", fontsize=14, color=SEDA)
ax.text(5.2, 5.75, "netěsnost: teplo a vlhkost ven", fontsize=9, color=SEDA)
ax.text(5.2, 0.05, "netěsnost: chlad dovnitř", fontsize=9, color=SEDA)
ax.set_aspect("equal")
ax.set_xlim(-1.6, 9.4)
ax.set_ylim(-0.3, 7.8)
ax.axis("off")

ax = axs[1]
H = 6.0
dp = 9.81 * H * (353 / 263.15 - 353 / 293.15)
ax.axvline(0, color=SEDA, lw=1)
ax.fill_betweenx([H / 2, H], [0, dp / 2], 0, color=ORANZOVA, alpha=0.35, lw=0)
ax.fill_betweenx([0, H / 2], [-dp / 2, 0], 0, color=MODRA, alpha=0.35, lw=0)
ax.plot([-dp / 2, dp / 2], [0, H], color=TMAVA, lw=2)
ax.set(xlabel="tlak uvnitř minus tlak venku [Pa]", ylabel="výška nad spodní netěsností [m]",
       title="Rozdíl tlaků na stěně\n(stejné netěsnosti dole a nahoře)")
ax.grid(color="#e3e6ea")
ax.spines[["top", "right"]].set_visible(False)
fig.savefig("komin.png", dpi=150)
print(f"rho_e={353/263.15:.3f} rho_i={353/293.15:.3f} dp(6 m)={dp:.2f} Pa, dp(3 m)={dp/2:.2f} Pa")
