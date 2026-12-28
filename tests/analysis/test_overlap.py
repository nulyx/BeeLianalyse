import pandas as pd

from beelianalyse.analysis.overlap import (
    BEES,
    PLANTS,
    genus_edges,
    shared_partners,
    top_nodes,
)


def _edges():
    # P1: A ; P2: A,B ; P3: A,B,C
    return pd.DataFrame({"plant": ["P1", "P2", "P2", "P3", "P3", "P3"],
                         "bee_species": ["A", "A", "B", "A", "B", "C"],
                         "n_records": [1, 1, 5, 1, 5, 1]})


def test_top_nodes_ranks_by_records():
    t = top_nodes(_edges(), BEES, n=2)
    assert t["bee_species"].tolist() == ["B", "A"]
    assert t["n_records"].tolist() == [10, 3]
    assert t["n_plants"].tolist() == [2, 3]


def test_shared_plants_of_each_bee_pair():
    e = _edges()
    t = shared_partners(e, top_nodes(e, BEES), BEES)
    got = {frozenset((r.bee_1, r.bee_2)): (r.shared_plants, r.jaccard) for r in t.itertuples()}
    assert got == {frozenset("AB"): (2, 0.6667), frozenset("AC"): (1, 0.3333),
                   frozenset("BC"): (1, 0.5)}


def test_shared_bees_of_each_plant_pair():
    e = _edges()
    nodes = top_nodes(e, PLANTS)
    assert nodes["plant"].tolist() == ["P3", "P2", "P1"]
    assert nodes["n_bees"].tolist() == [3, 2, 1]
    t = shared_partners(e, nodes, PLANTS)
    got = {frozenset((r.plant_1, r.plant_2)): (r.shared_bees, r.jaccard) for r in t.itertuples()}
    assert got == {frozenset(("P3", "P2")): (2, 0.6667), frozenset(("P3", "P1")): (1, 0.3333),
                   frozenset(("P2", "P1")): (1, 0.5)}


def test_pairs_without_common_partners_are_kept():
    e = pd.DataFrame({"plant": ["P1", "P2"], "bee_species": ["A", "B"], "n_records": 1})
    assert shared_partners(e, top_nodes(e, BEES), BEES)["shared_plants"].tolist() == [0]


def test_genus_edges_merges_species_without_double_counting_partners():
    e = pd.DataFrame({"plant": ["P1", "P1", "P2", "P1"],
                      "bee_species": ["Osmia aa", "Osmia bb", "Osmia aa", "Apis mm"],
                      "n_records": [2, 3, 1, 4]})
    g = genus_edges(e, BEES)
    bees = top_nodes(g, BEES)
    assert bees.set_index("bee_species").loc["Osmia"].to_dict() == {
        "n_records": 6, "n_plants": 2, "n_species": 2}
    t = shared_partners(g, bees, BEES)
    assert t["shared_plants"].tolist() == [1]
    assert t["jaccard"].tolist() == [0.5]
