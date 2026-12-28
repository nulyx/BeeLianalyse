"""Ağın bir yanındaki türlerin (ya da cinslerin) ortak bağlantıları.

İki arının ilişkisi ortak bitki, iki bitkinin ilişkisi ortak arı türü sayısıyla ölçülür. Side hangi
yana bakıldığını söyler. genus_edges kenar listesini cinse toplar; bu tabloda ad sütunu cins adını
taşır, böylece öbür işlevler iki düzeyde de çalışır.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

TOP_N = 30  # grafikte okunabilir kalan daire sayısı


@dataclass(frozen=True)
class Side:
    """Ağın incelenen yanı ve çıktı tablolarındaki sütun adları."""

    node: str  # kenar listesinde incelenen sütun
    partner: str  # karşı yanın sütunu
    prefix: str  # bee_1, bee_2
    partners: str  # n_plants, shared_plants


BEES = Side("bee_species", "plant", "bee", "plants")
PLANTS = Side("plant", "bee_species", "plant", "bees")


def genus_edges(e: pd.DataFrame, side: Side) -> pd.DataFrame:
    """Kenar listesini cinse toplar; n_species: cinsin ağdaki tür sayısı."""
    genus = e[side.node].str.split().str[0]
    n_species = e.groupby(genus)[side.node].nunique()
    g = (e.assign(**{side.node: genus}).groupby([side.partner, side.node])["n_records"].sum()
         .reset_index())
    return g.assign(n_species=g[side.node].map(n_species))


def top_nodes(e: pd.DataFrame, side: Side, n: int = TOP_N) -> pd.DataFrame:
    """En çok kaydı olan n tür ya da cins: kayıt sayısı, ortak sayısı, cinslerde tür sayısı."""
    cols = {"n_records": ("n_records", "sum"), f"n_{side.partners}": (side.partner, "nunique")}
    if "n_species" in e:
        cols["n_species"] = ("n_species", "first")
    return (
        e.groupby(side.node)
        .agg(**cols)
        .reset_index()
        .sort_values(["n_records", side.node], ascending=[False, True])
        .head(n)
        .reset_index(drop=True)
    )


def shared_partners(e: pd.DataFrame, nodes: pd.DataFrame, side: Side) -> pd.DataFrame:
    """top_nodes satırlarının bütün çiftleri, ortak bağlantı sayısına göre azalan sırada.

    jaccard: ortak bağlantıların, ikisinin bağlandığı her şeye oranı.
    """
    sub = e[e[side.node].isin(nodes[side.node])]
    m = pd.crosstab(sub[side.partner], sub[side.node]).reindex(columns=nodes[side.node])
    m = (m.to_numpy() > 0).astype(np.int64)
    shared = m.T @ m
    i, j = np.triu_indices(len(nodes), k=1)
    a, b = nodes.iloc[i].reset_index(drop=True), nodes.iloc[j].reset_index(drop=True)
    count, common = f"n_{side.partners}", f"shared_{side.partners}"
    t = pd.DataFrame({
        f"{side.prefix}_1": a[side.node], f"{side.prefix}_2": b[side.node], common: shared[i, j],
        f"{count}_1": a[count], f"{count}_2": b[count],
        "n_records_1": a["n_records"], "n_records_2": b["n_records"],
    })
    if "n_species" in nodes:
        t["n_species_1"], t["n_species_2"] = a["n_species"], b["n_species"]
    union = t[f"{count}_1"] + t[f"{count}_2"] - t[common]
    t.insert(3, "jaccard", (t[common] / union).round(4))
    return t.sort_values(common, ascending=False, kind="stable", ignore_index=True)
