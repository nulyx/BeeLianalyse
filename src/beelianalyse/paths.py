"""Projede kullanılan dosya ve klasör yolları (tek yerden yönetilir)."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
GRIN_DIR = DATA_DIR / "external" / "grin"

INTERACTIONS_PARQUET = PROCESSED_DIR / "interactions.parquet"
FOOD_CLASS_CSV = PROCESSED_DIR / "plant_food_class.csv"

# Gıda sınıflandırmasının elle denetimi
AUDIT_DIR = DATA_DIR / "audit"
FOOD_AUDIT_CSV = AUDIT_DIR / "gida_denetimi.csv"
FOOD_KIND_CSV = AUDIT_DIR / "gida_urun_turu.csv"

RESULTS_DIR = ROOT / "results"

# Belgelerin kullandığı sonuçlar; results/ ile aynı düzende
DOC_RESULTS_DIR = ROOT / "docs" / "sonuclar"


class ResultPaths:
    """Çıktı klasörünün düzeni: her konu bir klasör, her varyant o klasörde bir dosya."""

    def __init__(self, root: Path = RESULTS_DIR):
        self.root = root
        self.meta = root / "run_meta.json"
        self.data = root / "veri"
        self.plants = root / "bitkiler"
        self.h1 = root / "h1_baglanti"
        self.h2 = root / "h2_dayaniklilik"
        self.bee_species = root / "ari_turleri"
        self.bee_genera = root / "ari_cinsleri"
        self.plant_species = root / "bitki_turleri"
        self.plant_genera = root / "bitki_cinsleri"
        self.sensitivity = root / "duyarlilik"

    def make_dirs(self) -> None:
        for folder in (self.data, self.plants, self.h1, self.h2, self.bee_species,
                       self.bee_genera, self.plant_species, self.plant_genera, self.sensitivity):
            folder.mkdir(parents=True, exist_ok=True)
