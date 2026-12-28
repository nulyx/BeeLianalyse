import pandas as pd

from beelianalyse.paths import ResultPaths
from beelianalyse.pipeline.networks import plant_genus_groups, write_networks


def test_genus_counts_as_food_if_any_species_is_food():
    p = pd.DataFrame({"plant": ["malus domestica", "malus aa", "rosa bb", "rosa cc"],
                      "food_class": ["gida", "diger", "diger", "belirsiz"]})
    assert plant_genus_groups(p).to_dict() == {"malus": "gida", "rosa": "diger"}


def test_every_network_gets_a_table_a_count_plot_and_a_ratio_plot(tmp_path):
    e = pd.DataFrame({"plant": ["malus aa", "malus aa", "rosa bb"],
                      "bee_species": ["Apis mm", "Osmia rr", "Apis mm"], "n_records": [5, 1, 2]})
    p = pd.DataFrame({"plant": ["malus aa", "rosa bb"], "food_class": ["gida", "diger"]})
    out = ResultPaths(tmp_path)
    out.make_dirs()
    write_networks(e, p, out, "ana", "deneme")
    for folder in (out.bee_species, out.bee_genera, out.plant_species, out.plant_genera):
        assert {f.name for f in folder.iterdir()} == {"ana.csv", "ana.png", "ana_oran.png"}
