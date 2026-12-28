"""Tür ve cins ağı grafikleri: daire = arı ya da bitki, çizgi = ortak bağlantılar."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Circle  # noqa: E402

from beelianalyse.analysis.overlap import Side  # noqa: E402
from beelianalyse.reporting.plots import COLORS  # noqa: E402


@dataclass(frozen=True)
class Style:
    """Grafiğin arıya ya da bitkiye göre değişen yazıları ve renkleri."""

    unit: str  # "arı türü"
    link: str  # "ortak bitki sayısı"
    whole: str  # "farklı bitki sayısı"
    color_title: str
    legend: dict[str, tuple[str, str]]  # grup -> (lejant yazısı, renk)


BEE_LEGEND = {"Bombus": ("Bombus (bombus arıları)", "#257de0"),
              "Apis": ("Apis (bal arısı)", "#f47230"),
              "diger": ("Diğer cinsler", "#00b894")}
PLANT_LEGEND = {g: (t, COLORS[g]) for g, t in (
    ("gida", "Gıda bitkisi"), ("diger", "Diğer bitki"), ("belirsiz", "Belirsiz"))}
PLANT_GENUS_LEGEND = {"gida": ("En az bir gıda türü olan cins", COLORS["gida"]),
                      "diger": ("Gıda türü olmayan cins", COLORS["diger"])}

BEE_SPECIES = Style("arı türü", "ortak bitki sayısı", "farklı bitki sayısı",
                    "Renk: cins", BEE_LEGEND)
BEE_GENERA = Style("arı cinsi", "ortak bitki sayısı", "farklı bitki sayısı",
                    "Renk: cins", BEE_LEGEND)
PLANT_SPECIES = Style("bitki türü", "ortak arı türü sayısı", "farklı arı türü sayısı",
                      "Renk: kullanım", PLANT_LEGEND)
PLANT_GENERA = Style("bitki cinsi", "ortak arı türü sayısı", "farklı arı türü sayısı",
                      "Renk: kullanım", PLANT_GENUS_LEGEND)

INK, MUTED, EDGE = "#191919", "#666666", "#5b6470"
MAX_RADIUS = 0.17  # en büyük dairenin yarıçapı (halka yarıçapı 1)
EQUAL_RADIUS = 0.055  # oran grafiğinde bütün dairelerin yarıçapı
MAX_WIDTH = 13.0  # en kalın çizgi (punto)
MEAN_WIDTH = 2.0  # ortalama kalınlık bunu aşarsa bütün çizgiler aynı oranda incelir
MAX_LABEL = 32  # daha uzun etiket varsa yazılar küçülür (harf)
GAP = 0.035  # komşu daireler arasındaki boşluk


def _need(radius: np.ndarray) -> np.ndarray:
    """Dairelerin halkada kapladığı açı."""
    return 2 * np.arcsin(np.minimum(radius + GAP / 2, 1))


def _fit_radius(share: np.ndarray) -> np.ndarray:
    """Alanı share ile orantılı yarıçaplar; halkaya sığmazsa hepsi aynı oranda küçülür."""
    radius = MAX_RADIUS * np.sqrt(share)
    while _need(radius).sum() > 2 * np.pi:
        radius = radius * 0.98
    return radius


def _angles(radius: np.ndarray) -> np.ndarray:
    """Daireleri halkaya, büyüklükleriyle orantılı yer ayırarak dizer."""
    need = _need(radius)
    need = need + max(0.0, 2 * np.pi - need.sum()) / len(need)
    need *= 2 * np.pi / need.sum()
    return np.pi / 2 - (np.cumsum(need) - need / 2 - need[0] / 2)


def _round_steps(top: float, whole: bool = True) -> list[float]:
    """Lejant için en büyük değere yakın üç yuvarlak sayı."""
    steps = []
    for share in (0.1, 0.4, 0.9):
        v = max(top * share, 1) if whole else top * share
        digits = -int(np.floor(np.log10(v)))
        steps.append(round(np.floor(v * 10.0**digits) / 10.0**digits, max(digits, 0)))
    return sorted({int(x) for x in steps} if whole else set(steps))


def bee_groups(names: pd.Series) -> pd.Series:
    genus = names.str.split().str[0]
    return genus.where(genus.isin(["Bombus", "Apis"]), "diger")


def plot_network(nodes: pd.DataFrame, pairs: pd.DataFrame, side: Side, groups: pd.Series,
                 style: Style, path: Path, title: str, ratio: bool = False):
    """Daire alanı kayıt, çizgi kalınlığı ortak bağlantı sayısıyla doğru orantılıdır.

    ratio=True: bütün daireler eşit, çizgi kalınlığı Jaccard oranıyla doğru orantılıdır.
    groups: nodes ile aynı sırada, her dairenin style.legend içindeki renk grubu.
    """
    names, common = nodes[side.node], "jaccard" if ratio else f"shared_{side.partners}"
    top_records = nodes["n_records"].max()
    top_shared = pairs[common].max() or 1
    share = nodes["n_records"].to_numpy() / top_records
    radius = np.full(len(nodes), EQUAL_RADIUS) if ratio else _fit_radius(share)
    max_width = min(MAX_WIDTH, MEAN_WIDTH * top_shared / max(pairs[common].mean(), 1e-9))
    angle = _angles(radius)
    xy = np.column_stack([np.cos(angle), np.sin(angle)])
    pos = dict(zip(names, xy, strict=True))

    fig, ax = plt.subplots(figsize=(13, 13.6))
    cols = [f"{side.prefix}_1", f"{side.prefix}_2", common]
    drawn = pairs.loc[pairs[common] > 0, cols].iloc[::-1]  # kalınlar üstte
    for n1, n2, k in drawn.itertuples(index=False):
        w = k / top_shared
        (x1, y1), (x2, y2) = pos[n1], pos[n2]
        ax.plot([x1, x2], [y1, y2], color=EDGE, lw=max_width * w, alpha=0.12 + 0.5 * w,
                solid_capstyle="butt", zorder=1)
    labels = [f"{name[0].upper()}{name[1:]}" for name in names]
    if not ratio:
        labels = [f"{t} ({n:,})".replace(",", ".")
                  for t, n in zip(labels, nodes["n_records"], strict=True)]
    if "n_species" in nodes:
        labels = [f"{t} · {k} tür" for t, k in zip(labels, nodes["n_species"], strict=True)]
    fontsize = 11 * min(1, MAX_LABEL / max(map(len, labels)))
    for label, group, (x, y), rad, a in zip(labels, groups, xy, radius, angle, strict=True):
        color = style.legend[group][1]
        ax.add_patch(Circle((x, y), rad, facecolor=color, edgecolor="white", lw=1.5, zorder=2))
        right = np.cos(a) >= 0
        d = 1 + rad + 0.025
        ax.text(d * np.cos(a), d * np.sin(a), label,
                rotation=np.degrees(a) + (0 if right else 180), rotation_mode="anchor",
                ha="left" if right else "right", va="center", fontsize=fontsize, color=INK,
                zorder=3)
    ax.set(xlim=(-1.72, 1.72), ylim=(-1.76, 1.72), aspect="equal")
    ax.axis("off")

    dots = [entry for g, entry in style.legend.items() if (groups == g).any()]
    look = {"frameon": False, "fontsize": 11, "title_fontsize": 11, "labelcolor": INK,
             "alignment": "left"}
    ax.add_artist(ax.legend(
        [Line2D([], [], marker="o", ls="", ms=10, color=c) for _, c in dots],
        [t for t, _ in dots], title=style.color_title, loc="lower left", **look))
    steps = _round_steps(top_shared, whole=not ratio)
    ax.legend([Line2D([], [], color=EDGE, lw=max_width * s / top_shared,
                      alpha=0.12 + 0.5 * s / top_shared) for s in steps],
              [str(s).replace(".", ",") for s in steps],
              title="Çizgi: " + ("ortaklık oranı" if ratio else style.link), loc="lower right",
              handlelength=3, labelspacing=0.8, **look)
    fig.suptitle(title, fontsize=17, color=INK, y=0.975)
    note = ("Daireler eşit. Çizgi kalınlığı: "
            f"{style.link} / ikisinin toplam {style.whole} (Jaccard)."
            if ratio else
            f"Daire alanı ve parantez içi: kayıt sayısı. Çizgi kalınlığı: {style.link}.")
    fig.text(0.5, 0.935, f"En çok kaydı olan {len(nodes)} {style.unit}. {note}",
             ha="center", fontsize=12, color=MUTED)
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.02, top=0.93)
    fig.savefig(path, dpi=130, facecolor="white")
    plt.close(fig)
