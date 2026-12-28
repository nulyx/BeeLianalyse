"""Arı ağı grafiği: daire = tür ya da cins, çizgi = ortak bitkiler."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Circle  # noqa: E402

GENUS_COLORS = {"Bombus": "#257de0", "Apis": "#f47230"}
OTHER_COLOR = "#00b894"
GENUS_TR = {"Bombus": "Bombus (bombus arıları)", "Apis": "Apis (bal arısı)"}
UNIT_TR = {"tür": "türü", "cins": "cinsi"}
INK, MUTED, EDGE = "#191919", "#666666", "#5b6470"
MAX_RADIUS = 0.17  # en büyük dairenin yarıçapı (halka yarıçapı 1)
MAX_WIDTH = 13.0  # en kalın çizgi (punto)
GAP = 0.035  # komşu daireler arasındaki boşluk


def _angles(radius: np.ndarray) -> np.ndarray:
    """Daireleri halkaya, büyüklükleriyle orantılı yer ayırarak dizer."""
    need = 2 * np.arcsin(np.minimum(radius + GAP / 2, 1))
    need = need + max(0.0, 2 * np.pi - need.sum()) / len(need)
    need *= 2 * np.pi / need.sum()
    return np.pi / 2 - (np.cumsum(need) - need / 2 - need[0] / 2)


def _round_steps(top: float) -> list[int]:
    """Lejant için en büyük değere yakın üç yuvarlak sayı."""
    steps = []
    for share in (0.1, 0.4, 0.9):
        v = max(top * share, 1)
        unit = 10 ** int(np.floor(np.log10(v)))
        steps.append(int(v // unit * unit))
    return sorted(set(steps))


def plot_bee_network(bees: pd.DataFrame, pairs: pd.DataFrame, path: Path, title: str,
                     unit: str = "tür"):
    """Daire alanı kayıt sayısıyla, çizgi kalınlığı ortak bitki sayısıyla doğru orantılıdır."""
    top_records = bees["n_records"].max()
    top_shared = max(pairs["shared_plants"].max(), 1)
    radius = MAX_RADIUS * np.sqrt(bees["n_records"].to_numpy() / top_records)
    angle = _angles(radius)
    xy = np.column_stack([np.cos(angle), np.sin(angle)])
    n_species = bees.set_index("bee_species")["n_species"] if "n_species" in bees else None
    pos = dict(zip(bees["bee_species"], xy, strict=True))

    fig, ax = plt.subplots(figsize=(13, 13.6))
    for r in pairs[pairs["shared_plants"] > 0].iloc[::-1].itertuples():  # kalınlar üstte
        w = r.shared_plants / top_shared
        (x1, y1), (x2, y2) = pos[r.bee_1], pos[r.bee_2]
        ax.plot([x1, x2], [y1, y2], color=EDGE, lw=MAX_WIDTH * w, alpha=0.12 + 0.5 * w,
                solid_capstyle="butt", zorder=1)
    for name, n, (x, y), rad, a in zip(bees["bee_species"], bees["n_records"], xy, radius, angle,
                                       strict=True):
        color = GENUS_COLORS.get(name.split()[0], OTHER_COLOR)
        ax.add_patch(Circle((x, y), rad, facecolor=color, edgecolor="white", lw=1.5, zorder=2))
        right = np.cos(a) >= 0
        d = 1 + rad + 0.025
        label = f"{name} ({n:,})".replace(",", ".")
        if n_species is not None:
            label += f" · {n_species[name]} tür"
        ax.text(d * np.cos(a), d * np.sin(a), label,
                rotation=np.degrees(a) + (0 if right else 180), rotation_mode="anchor",
                ha="left" if right else "right", va="center", fontsize=11, color=INK, zorder=3)
    ax.set(xlim=(-1.72, 1.72), ylim=(-1.62, 1.72), aspect="equal")
    ax.axis("off")

    genera = bees["bee_species"].str.split().str[0]
    dots = [(GENUS_TR[g], c) for g, c in GENUS_COLORS.items() if (genera == g).any()]
    if (~genera.isin(GENUS_COLORS)).any():
        dots.append(("Diğer cinsler", OTHER_COLOR))
    style = {"frameon": False, "fontsize": 11, "title_fontsize": 11, "labelcolor": INK,
             "alignment": "left"}
    ax.add_artist(ax.legend(
        [Line2D([], [], marker="o", ls="", ms=10, color=c) for _, c in dots],
        [t for t, _ in dots], title="Renk: cins", loc="lower left", **style))
    steps = _round_steps(top_shared)
    ax.legend([Line2D([], [], color=EDGE, lw=MAX_WIDTH * s / top_shared,
                      alpha=0.12 + 0.5 * s / top_shared) for s in steps],
              [str(s) for s in steps], title="Çizgi: ortak bitki sayısı", loc="lower right",
              handlelength=3, labelspacing=0.8, **style)
    fig.suptitle(title, fontsize=17, color=INK, y=0.975)
    fig.text(0.5, 0.935, f"En çok kaydı olan {len(bees)} arı {UNIT_TR[unit]}. Daire alanı ve "
             "parantez içi: kayıt sayısı. Çizgi kalınlığı: ortak bitki sayısı.",
             ha="center", fontsize=12, color=MUTED)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.02, top=0.93)
    fig.savefig(path, dpi=130, facecolor="white")
    plt.close(fig)
