import pandas as pd

from beelianalyse.analysis.bee_overlap import genus_edges, shared_plants, top_bees
from beelianalyse.network.build import Incidence
from tests.helpers import toy


def _edges():
    # toy(): P1: A ; P2: A,B ; P3: A,B,C
    return pd.DataFrame({"plant": ["P1", "P2", "P2", "P3", "P3", "P3"],
                         "bee_species": ["A", "A", "B", "A", "B", "C"],
                         "n_records": [1, 1, 5, 1, 5, 1]})


def test_top_bees_ranks_by_records():
    t = top_bees(_edges(), n=2)
    assert t["bee_species"].tolist() == ["B", "A"]
    assert t["n_records"].tolist() == [10, 3]
    assert t["n_plants"].tolist() == [2, 3]


def test_shared_plants_counts_common_plants_of_each_pair():
    t = shared_plants(toy(), top_bees(_edges()))
    got = {frozenset((r.bee_1, r.bee_2)): (r.shared_plants, r.jaccard) for r in t.itertuples()}
    assert got == {frozenset("AB"): (2, 0.6667), frozenset("AC"): (1, 0.3333),
                   frozenset("BC"): (1, 0.5)}


def test_shared_plants_keeps_pairs_without_common_plants():
    e = pd.DataFrame({"plant": ["P1", "P2"], "bee_species": ["A", "B"], "n_records": 1})
    t = shared_plants(Incidence(e, ["P1", "P2"]), top_bees(e))
    assert t["shared_plants"].tolist() == [0]


def test_genus_edges_merges_species_without_double_counting_plants():
    e = pd.DataFrame({"plant": ["P1", "P1", "P2", "P1"],
                      "bee_species": ["Osmia aa", "Osmia bb", "Osmia aa", "Apis mm"],
                      "n_records": [2, 3, 1, 4]})
    g = genus_edges(e)
    bees = top_bees(g)
    assert bees.set_index("bee_species").loc["Osmia"].to_dict() == {
        "n_records": 6, "n_plants": 2, "n_species": 2}
    t = shared_plants(Incidence(g, ["P1", "P2"]), bees)
    assert t["shared_plants"].tolist() == [1]
    assert t["jaccard"].tolist() == [0.5]
