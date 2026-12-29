# <img src="../gorsel/simge/kod.svg" width="32" align="top" alt=""> Kod yapısı

```text
src/beelianalyse/
├── paths.py              dosya yolları ve results/ düzeni
├── data/                 veri
│   ├── download.py       Zenodo'dan indirme, md5 doğrulama
│   ├── load.py           CSV okuma, koordinat denetimi, parquet
│   ├── foodplants.py     GRIN ile gıda sınıflandırması
│   ├── duplicates.py     tekrarlı kayıtları bulma
│   └── overview.py       temizleme dökümü, kaynak denetimi
├── network/              ağ
│   ├── spec.py           ağa hangi kayıtların gireceği
│   ├── labels.py         gıda / diğer / belirsiz etiketleri
│   └── build.py          bağlantılar, bitki tablosu, matris
├── analysis/             hesaplamalar
│   ├── simulate.py       arı kaybı senaryoları
│   ├── stats.py          istatistiksel testler
│   ├── hypotheses.py     H1 ve H2 sonuç satırları
│   ├── label_variants.py gıda etiketinin farklı tanımları
│   └── overlap.py        türlerin ve cinslerin ortak bağlantıları
├── reporting/
│   ├── plots.py          bağlantı ve simülasyon grafikleri
│   └── network_plot.py   tür ve cins ağı grafikleri
└── pipeline/
    ├── variants.py       çalıştırılan varyantlar
    ├── run.py            tüm analizin akışı
    ├── networks.py       tür ve cins ağlarını yazar
    ├── repeat_tests.py   testleri farklı bitki tablolarıyla yineleyen ortak kod
    ├── label_sensitivity.py      gıda tanımı duyarlılığı
    ├── duplicate_sensitivity.py  tekrarlı kayıt duyarlılığı
    └── update_docs.py            docs/sonuclar/ dosyalarını yeniler
```

`tests/` aynı klasörleri izler; ortak örnek veriler `tests/helpers.py` içindedir.

## Bağımlılık yönü

`paths` → `data` → `network` → `analysis` → `reporting` → `pipeline`. Bir modül yalnızca
solundakileri kullanır; ortak bir şey gerekiyorsa sola taşınır.

## Yeni kod nereye?

- Yeni varyant: `pipeline/variants.py`
- Yeni test ya da ölçüt: `analysis/`
- Yeni grafik: `reporting/` altında, konusuna göre ayrı bir dosya
- Yeni veri kaynağı: `data/` altında ayrı bir dosya
