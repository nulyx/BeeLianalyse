import pandas as pd

from beelianalyse.pipeline.networks import plant_genus_groups


def test_genus_counts_as_food_if_any_species_is_food():
    p = pd.DataFrame({"plant": ["malus domestica", "malus aa", "rosa bb", "rosa cc"],
                      "food_class": ["gida", "diger", "diger", "belirsiz"]})
    assert plant_genus_groups(p).to_dict() == {"malus": "gida", "rosa": "diger"}
