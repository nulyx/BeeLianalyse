"""Arılar arasındaki ilişki: iki türün (ya da cinsin) ortak bağlandığı bitki sayısı.

Cins düzeyi için genus_edges çıktısı kullanılır; bu tabloda bee_species sütunu cins adını taşır,
böylece aynı işlevler iki düzeyde de çalışır.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from beelianalyse.network.build import Incidence

TOP_BEES = 30  # grafikte okunabilir kalan daire sayısı


def genus_edges(e: pd.DataFrame) -> pd.DataFrame:
    """Kenar listesini arı cinsine toplar; n_species: cinsin ağdaki tür sayısı."""
    genus = e["bee_species"].str.split().str[0]
    n_species = e.groupby(genus)["bee_species"].nunique()
    g = (e.assign(bee_species=genus).groupby(["plant", "bee_species"])["n_records"].sum()
         .reset_index())
    return g.assign(n_species=g["bee_species"].map(n_species))


def top_bees(e: pd.DataFrame, n: int = TOP_BEES) -> pd.DataFrame:
    """En çok kaydı olan n arı: kayıt sayısı, bağlandığı bitki sayısı, cinslerde tür sayısı."""
    cols = {"n_records": ("n_records", "sum"), "n_plants": ("plant", "nunique")}
    if "n_species" in e:
        cols["n_species"] = ("n_species", "first")
    return (
        e.groupby("bee_species")
        .agg(**cols)
        .reset_index()
        .sort_values(["n_records", "bee_species"], ascending=[False, True])
        .head(n)
        .reset_index(drop=True)
    )


def shared_plants(inc: Incidence, bees: pd.DataFrame) -> pd.DataFrame:
    """top_bees arılarının bütün çiftleri, ortak bitki sayısına göre azalan sırada.

    jaccard: ortak bitkilerin, ikisinin bağlandığı bütün bitkilere oranı.
    """
    m = inc.m[:, inc.bees.get_indexer(bees["bee_species"])].astype(np.int64)
    shared = (m.T @ m).toarray()
    i, j = np.triu_indices(len(bees), k=1)
    a, b = bees.iloc[i].reset_index(drop=True), bees.iloc[j].reset_index(drop=True)
    t = pd.DataFrame({
        "bee_1": a["bee_species"], "bee_2": b["bee_species"], "shared_plants": shared[i, j],
        "n_plants_1": a["n_plants"], "n_plants_2": b["n_plants"],
        "n_records_1": a["n_records"], "n_records_2": b["n_records"],
    })
    if "n_species" in bees:
        t["n_species_1"], t["n_species_2"] = a["n_species"], b["n_species"]
    union = t["n_plants_1"] + t["n_plants_2"] - t["shared_plants"]
    t.insert(3, "jaccard", (t["shared_plants"] / union).round(4))
    return t.sort_values("shared_plants", ascending=False, kind="stable", ignore_index=True)
