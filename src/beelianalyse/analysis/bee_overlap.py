"""Arı türleri arasındaki ilişki: iki türün ortak bağlandığı bitki sayısı."""

from __future__ import annotations

import numpy as np
import pandas as pd

from beelianalyse.network.build import Incidence

TOP_BEES = 30  # grafikte okunabilir kalan tür sayısı


def top_bees(e: pd.DataFrame, n: int = TOP_BEES) -> pd.DataFrame:
    """En çok kaydı olan n arı türü: kayıt sayısı ve bağlandığı bitki sayısı."""
    return (
        e.groupby("bee_species")
        .agg(n_records=("n_records", "sum"), n_plants=("plant", "nunique"))
        .reset_index()
        .sort_values(["n_records", "bee_species"], ascending=[False, True])
        .head(n)
        .reset_index(drop=True)
    )


def shared_plants(inc: Incidence, bees: pd.DataFrame) -> pd.DataFrame:
    """top_bees türlerinin bütün çiftleri, ortak bitki sayısına göre azalan sırada.

    jaccard: ortak bitkilerin, iki türün bağlandığı bütün bitkilere oranı.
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
    union = t["n_plants_1"] + t["n_plants_2"] - t["shared_plants"]
    t.insert(3, "jaccard", (t["shared_plants"] / union).round(4))
    return t.sort_values("shared_plants", ascending=False, kind="stable", ignore_index=True)
