# <img src="../gorsel/simge/klasor.svg" width="32" align="top" alt=""> Çıktılar (`results/`)

`results/` git'e eklenmez; [komutlarla üretilir](yeniden-uretme.md). Belgelerin kullandığı grafikler ve
küçük tablolar aynı düzende [`docs/sonuclar/`](../sonuclar/) altında durur, aşağıdaki bağlantılar oraya
gider.

Her konu bir klasördür; o konunun tabloları ve grafikleri yan yana durur. Dosya adı varyantın adıdır
(`ana.png`, `avrupa.csv`). Düzen `paths.py` içindeki `ResultPaths` sınıfında tanımlıdır.

```text
results/
├── veri/              veri temizleme ve ana ağın özeti
├── bitkiler/          bitki başına bütün ölçütler, varyant başına bir tablo
├── h1_baglanti/       H1 testleri ve bağlantı grafikleri
├── h2_dayaniklilik/   H2 testleri, simülasyon eğrileri ve grafikleri
├── ari_turleri/       arı türlerinin ortak bitkileri
├── ari_cinsleri/      arı cinslerinin ortak bitkileri
├── bitki_turleri/     bitki türlerinin ortak arıları
├── bitki_cinsleri/    bitki cinslerinin ortak arıları
├── duyarlilik/        gıda tanımı ve tekrarlı kayıt duyarlılığı
└── run_meta.json      çalıştırma ayarları
```

Örnek grafikler (ana ağ); ötekiler [`results.md`](../../results.md) içinde:

| `h1_baglanti/` | `h2_dayaniklilik/` | `ari_turleri/` |
|:-:|:-:|:-:|
| ![Bağlantı](../sonuclar/h1_baglanti/ana.png) | ![Simülasyon](../sonuclar/h2_dayaniklilik/ana.png) | ![Arı türleri](../sonuclar/ari_turleri/ana.png) |

| Dosya | İçerik |
|---|---|
| [`veri/veri_temizleme.csv`](../sonuclar/veri/veri_temizleme.csv) | Her temizleme adımından sonra kalan kayıt sayısı (7.1) |
| [`veri/veri_ozeti.csv`](../sonuclar/veri/veri_ozeti.csv) | Ana ağın büyüklüğü: kayıt, bağlantı, arı ve bitki sayıları (7.1) |
| [`veri/etkilesim_tipleri.csv`](../sonuclar/veri/etkilesim_tipleri.csv) | Etkileşim tiplerine göre kayıt sayısı ve ana analizde olup olmadığı |
| [`veri/gecersiz_isimler.csv`](../sonuclar/veri/gecersiz_isimler.csv) | Ad biçimine uymadığı için çıkarılan bitki adları |
| [`veri/kaynak_cins_dolulugu.csv`](../sonuclar/veri/kaynak_cins_dolulugu.csv) | Kaynak başına, arıların bir cinsin bütün türlerine bağlanma oranı; cinsten türlere genişletilmiş kaynakları gösterir |
| `bitkiler/<varyant>.csv` | Bitki başına tüm ölçütler: bağlantı ve kayıt sayısı, bal arısı payı, gıda sınıfı, seyreltilmiş bağlantı, her senaryoda dayanıklılık ve korunan bağlantı oranı |
| `h1_baglanti/<varyant>.png` | Sol: bağlantı sayısının birikimli dağılımı; sağ: kayıt sayısı – bağlantı sayısı ilişkisi (7.2) |
| `h2_dayaniklilik/<varyant>.png` | 3×3 panel: sütunlar kayıp senaryoları, satırlar ölçütler; bantlar %95 aralık (7.3–7.5) |
| `ari_turleri/<varyant>.png` | En çok kaydı olan 30 arı türü: daire alanı kayıt sayısı, çizgi kalınlığı ortak bitki sayısı ([rapor](../raporlar/08-tur-iliskileri.md)) |
| `ari_turleri/<varyant>.csv` | Bu 30 türün bütün çiftleri: ortak bitki sayısı (`shared_plants`), ortaklık oranı (`jaccard`), iki türün bitki ve kayıt sayıları |
| `ari_cinsleri/<varyant>.png`, `.csv` | Aynı grafik ve tablo, 30 arı cinsi için; `n_species` cinsin ağdaki tür sayısı |
| `bitki_turleri/<varyant>.png`, `.csv` | En çok kaydı olan 30 bitki türü; çizgi ortak arı türü sayısı (`shared_bees`), renk gıda sınıfı |
| `bitki_cinsleri/<varyant>.png`, `.csv` | Aynısı, 30 bitki cinsi için; renk cinste gıda türü olup olmadığı |
| `<dört ilişki klasörü>/<varyant>_oran.png` | Aynı türler ya da cinsler: daireler eşit, çizgi Jaccard oranı |
| [`h1_baglanti/h1_baglanti.csv`](../sonuclar/h1_baglanti/h1_baglanti.csv) | H1: her varyant ve gıda tanımı için ham, seyreltilmiş, permütasyon, NB regresyon ve eşleştirilmiş çift sonuçları (7.2) |
| [`h2_dayaniklilik/h2_kirilganlik.csv`](../sonuclar/h2_dayaniklilik/h2_kirilganlik.csv) | H2: her varyant, senaryo ve ölçüt için ham testler, permütasyon ve bağlantı + kayıt kontrollü model (`ayni_baglanti_coef`) (7.3–7.6) |
| `h2_dayaniklilik/h2_egriler.csv` | Simülasyon eğrileri: her çıkarma oranında grup ortalaması ve %95 aralık |
| [`duyarlilik/gida_h1.csv`](../sonuclar/duyarlilik/gida_h1.csv), [`gida_h2.csv`](../sonuclar/duyarlilik/gida_h2.csv) | Ana ağda H1 ve H2 testleri, yedi farklı gıda tanımıyla. `python -m beelianalyse.pipeline.label_sensitivity` üretir; ana komuttan sonra ayrıca çalıştırılır |
| [`duyarlilik/tekrar_kayit.csv`](../sonuclar/duyarlilik/tekrar_kayit.csv), [`tekrar_h1.csv`](../sonuclar/duyarlilik/tekrar_h1.csv), [`tekrar_h2.csv`](../sonuclar/duyarlilik/tekrar_h2.csv) | Kopya kayıtlar adım adım çıkarılınca kayıt sayıları ile H1 ve H2 testleri. `python -m beelianalyse.pipeline.duplicate_sensitivity` üretir |
