"""Tür ve cins ağlarının tabloları ile grafikleri: arılar ve bitkiler, tür ve cins düzeyi."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from beelianalyse.analysis.overlap import (
    BEES,
    PLANTS,
    Side,
    genus_edges,
    shared_partners,
    top_nodes,
)
from beelianalyse.paths import ResultPaths
from beelianalyse.reporting import network_plot as plot


def plant_genus_groups(p: pd.DataFrame) -> pd.Series:
    """Cins -> "gida" (ağda en az bir gıda türü var) ya da "diger"."""
    genus = p["plant"].str.split().str[0]
    has_food = (p["food_class"] == "gida").groupby(genus).any()
    return has_food.map({True: "gida", False: "diger"})


def _write(e: pd.DataFrame, side: Side, group_of, style: plot.Style, stem: Path, title: str):
    nodes = top_nodes(e, side)
    pairs = shared_partners(e, nodes, side)
    pairs.to_csv(stem.with_suffix(".csv"), index=False)
    groups = group_of(nodes[side.node])
    plot.plot_network(nodes, pairs, side, groups, style, stem.with_suffix(".png"), title)
    plot.plot_network(nodes, pairs, side, groups, style, stem.with_name(f"{stem.name}_oran.png"),
                      title.replace("ilişkiler", "benzerlik"), ratio=True)


def write_networks(e: pd.DataFrame, p: pd.DataFrame, out: ResultPaths, name: str, desc: str):
    """e: kenar listesi, p: bitki tablosu (gıda sınıfı renk için), name: varyant adı."""
    food = p.set_index("plant")["food_class"]
    genus_food = plant_genus_groups(p)
    _write(e, BEES, plot.bee_groups, plot.BEE_SPECIES, out.bee_species / name,
           f"Arı türleri arasındaki ilişkiler: {desc}")
    _write(genus_edges(e, BEES), BEES, plot.bee_groups, plot.BEE_GENERA, out.bee_genera / name,
           f"Arı cinsleri arasındaki ilişkiler: {desc}")
    _write(e, PLANTS, lambda n: n.map(food), plot.PLANT_SPECIES, out.plant_species / name,
           f"Bitki türleri arasındaki ilişkiler: {desc}")
    _write(genus_edges(e, PLANTS), PLANTS, lambda n: n.map(genus_food), plot.PLANT_GENERA,
           out.plant_genera / name, f"Bitki cinsleri arasındaki ilişkiler: {desc}")
