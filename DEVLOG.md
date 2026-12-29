# <img src="docs/gorsel/simge/gunluk.svg" width="32" align="top" alt=""> DEVLOG

Yapılan işler, en yenisi üstte. Yapılacaklar: [`PLAN.md`](PLAN.md).

## 29 Aralık 2026

### `results/` depodan çıkarıldı
- Belgelerin kullandığı grafikler ve küçük tablolar `docs/sonuclar/` altına taşındı; öbür çıktılar silindi.
  Klasör 106 MB idi ve komutlarla birebir yeniden üretildiği temiz bir klonda doğrulandı.
- `pipeline.update_docs`, `docs/sonuclar/` içindeki dosyaları yeni sonuçlarla günceller.

### Sonuç raporu hazırlandı, belgeler görselleştirildi
- Bütün raporlar `sonuclar-v1` GitHub sürümü için tek belgede toplandı (yayınlanması `PLAN.md`'de). Depodaki `results.md` yalnızca grafikleri
  gösterir; README'deki varyant tablosu oraya taşındı.
- `docs/` belgelerinde anlatım, `results/` içindeki ilgili grafikle desteklendi.
- Emoji yerine logodaki petekten türetilen semboller kullanılıyor (`docs/gorsel/simge/`).

## 28 Aralık 2026

### Oranlı ilişki grafikleri eklendi
- Dört ilişki klasöründe `<varyant>_oran.png`: daireler eşit, çizgi Jaccard oranı. Çok gözlenen türlerin
  baskın görünmesini azaltır. Kayıt sayısına bölmek en az gözlenenleri öne çıkardığı için seçilmedi.

### Bitki türleri ve cinsleri için ilişki grafikleri eklendi
- `bitki_turleri/` ve `bitki_cinsleri/`: çizgi ortak arı türü sayısı, daire kayıt sayısı, renk gıda
  sınıfı. Arı kodu iki yan için ortak hâle getirildi (`analysis/overlap.py`, `pipeline/networks.py`).
- Sık grafiklerde çizgiler, sığmayan grafiklerde daireler aynı oranda küçülüyor; uzun adlar kesilmiyor.
  Arı tabloları değişmedi, bazı arı grafiklerinin çizgileri inceldi.

### Logo yenilendi
- Logo artık hem bitkiyi hem arıyı gösteriyor: petek içinde bir çiçek ve ona uçan bir arı.

### Formüller sadeleştirildi
- `formuller.md` 18 formülden 9'a indi. Eşleştirme ve eğri altı alan "ek kontroller" altında bir cümleye
  indi ama kodda ve tablolarda duruyor. Daire yarıçapı ve bal arısı payı belgeden çıktı, kodda duruyor.
- Kolmogorov-Smirnov testi koddan ve tablolardan çıkarıldı: ham farkı Mann-Whitney ve Cliff's δ zaten
  ölçüyor, hiçbir kararda kullanılmıyordu. Son sonucu (ana ağ, H1): D = 0,15, p = 3e-08.
- Seçim sonuca göre yapılmadı; H1'i en çok zayıflatan testler (kaynak sayılı regresyon, seyreltme) kaldı.
  Tablolardaki öbür bütün sayılar birebir aynı.

### Duyarlılık analizlerindeki yuvarlama düzeltildi
- `bitkiler/ana.csv` okunurken sayıların son basamağı yuvarlanıyor, eşit değerler ayrılıyor ve sıra
  testleri ana tablodan biraz farklı çıkıyordu (p farkı en çok 0,004). Dosya artık tam hassasiyetle
  okunuyor; tablolar depodakilerle birebir aynı.

### Logo eklendi
- `docs/gorsel/logo.svg`: petek içinde bir arı ve bağlandığı bitkiler. README başlığındaki emojinin
  yerini aldı.

### Formül belgesi eklendi
- `docs/yontem/formuller.md`: projedeki bütün formüller, amaçları ve hangi dosyada oldukları.
  Önem sırasına dizildi; her birinin altında sade bir açıklama var.

### Arı cinsleri arası ilişki grafiği eklendi
- Tür grafiğindeki 30 türün 23'ü *Bombus* olduğu için aynı grafik ve tablo cins düzeyinde de üretiliyor
  (`ari_cinsleri/<varyant>`). Tür sayısı cins adının yanında yazıyor.

### `results/` konu klasörlerine ayrıldı
- `tables/` ve `figures/` yerine her konunun kendi klasörü var; tablo ve grafik yan yana duruyor.
  Dosya adı artık yalnızca varyant adı (`tables/bitkiler_ana.csv` → `bitkiler/ana.csv`).
- Düzen `paths.ResultPaths` içinde tanımlı; belgelerdeki bağlantılar yeni yollara geçirildi.
- Ana komut aynı içeriği üretiyor. Duyarlılık tabloları o sırada yeniden üretilmedi, çünkü ham H2
  testlerinde ufak farklar çıkıyordu; nedeni sonradan bulundu (yukarıda).

### Arı türleri arası ilişki grafiği eklendi
- `analysis/bee_overlap.py` ve `reporting/bee_network.py` eklendi. Pipeline artık her varyant için
  `ari_turleri/<varyant>` grafiğini ve tablosunu üretiyor: daire alanı kayıt sayısı, çizgi kalınlığı
  ortak bitki sayısı, en çok kaydı olan 30 tür.
- Tam çalıştırmada ana komutun ürettiği eski tablo ve grafiklerin hepsi bayt bayt aynı kaldı.

## 25 Aralık 2026

### Lisans eklendi
- `LICENSE` dosyası eklendi (MIT, `pyproject.toml` ile aynı). Lisans kodu kapsar; veri CC BY 4.0 olarak kalır.

### README yeniden tasarlandı
- Rozetler, renkli sonuç tabloları, analiz akış şeması (Mermaid) ve GitHub not kutuları eklendi.
- H1 ve H2 raporlarının önemli kısımları ile ana ağın bağlantı ve simülasyon grafikleri README'ye
  girdi; diğer varyantların grafikleri açılır bölümde.

### Kopya kayıtlar ana analizden çıkarıldı
- Kesin kopyalar artık ağ kurulurken bütün varyantlardan çıkarılıyor; 8 varyant ve duyarlılık
  analizleri yeniden çalıştırıldı. Ana ağda 264.649 yerine 230.231 kayıt var, bağlantılar aynı.
- Varyantlar ayrı süreçlerde çalışıyor (`--workers`). Kopyalar bırakıldığında yeni kod eski sonuç
  tablolarını bayt bayt üretti.
- **Etkisi:** H1 oranı 1,11'den 1,09'a indi. Ana ağda seyreltme anlamlılığını yitirdi, eşleştirme sınırda
  kaldı; Avrupa'da kontrollü testlerin hiçbiri anlamlı değil. H2 yine desteklenmiyor.

### Tekrarlı kayıtlar incelendi
- Ana ağdaki kayıtların %13'ü (34.418) kesin kopya çıktı: yedi kaynak hem GitHub deposundan hem
  çatalından okunmuş, iNaturalist gözlemlerinin bir kısmı iki kez yazılmış, bazı araştırmalar iki
  derlemeye girmiş.
- `data/duplicates.py` ve `duplicate_sensitivity` eklendi. Duyarlılık analizlerinin ortak kodu
  `repeat_tests.py` dosyasına taşındı; gıda tanımı sonuçları bayt bayt aynı.
- **Etkisi:** H1 oranı 1,11'den 1,09'a iniyor, seyreltme anlamlılığını yitiriyor. H2 değişmiyor.

### Gıda sınıflandırması denetlendi
- 100 bitkilik rastgele örneklem ve bilinen yanlışlar `data/audit/` altına yazıldı; 401 gıda bitkisi
  "yetiştirilen ürün" ve "yabani ya da az kullanılan" diye ayrıldı. Tablolar onay bekliyor.
- `label_sensitivity` eklendi: ana ağdaki H1 ve H2 testlerini yedi gıda tanımıyla yineler.
- **Etkisi:** H2 hiçbir tanımda desteklenmiyor. H1'in kontrollü farkı, kullanım kaydı olmayan bitkiler
  çıkarılınca 1,11'den 1,07'ye iniyor (p = 0,095). Ana tanım değiştirilmedi.

### Modüler yapı ve belgeler
- Kod `data`, `network`, `analysis`, `reporting` ve `pipeline` alt paketlerine ayrıldı; testler aynı
  düzene geçti. Hesaplamalar değişmedi: 8 varyantın tam çalıştırması aynı tabloları
  ve grafikleri bayt bayt üretti.
- Komutlar değişti: `beelianalyse.data` → `beelianalyse.data.download`, `beelianalyse.load` →
  `beelianalyse.data.load`, `beelianalyse.foodplants` → `beelianalyse.data.foodplants`.
- `docs/` klasörü kuruldu. README'deki sonuçlar konu başına raporlara bölündü, `results/RAPOR.md`
  arşive taşındı.
- `PLAN.md` ve `DEVLOG.md` eklendi; `AGENTS.md` Türkçe proje özeti oldu.

### Ana ağ değişti
- Reji Chacko ve ark. 2024 (trophiCH) ana ağdan çıkarıldı. Eski ağdaki bağlantıların %53'ü yalnızca
  bu kaynaktan geliyordu ve kaynak, cins düzeyindeki kayıtlardan tür bağlantıları türetiyor.
- Eski ana ağ `reji_chacko_dahil` varyantı olarak kaldı.
- Kaynak denetimi eklendi: `kaynak_cins_dolulugu.csv`.
- **Etkisi:** H1'de kontrollü küçük fark kaldı (oran 1,11). H2'deki küçük avantaj kayboldu
  (+0,025 → −0,004).

### Depo incelemesi
- Ham verinin md5'i doğrulandı, 8 varyant yeniden çalıştırıldı, sonuçlar aynı çıktı.

## 21 Aralık 2026

- 8 varyantın hepsi tam ayarlarla çalıştırıldı (1000 tekrar, 2000 permütasyon). `reji_chacko_haric`,
  `kuzey_amerika` ve `avrupa` varyantları ile kontrollü test tabloları eklendi.
- README'ye permütasyon, regresyon ve eşleştirme sonuçları girdi. H2'nin bağlantı sayısının ötesinde
  desteklenmediği görüldü.
- Pipeline sonuçları her varyanttan sonra yazmaya başladı; önceden yarıda kalan çalıştırma kontrollü
  test tablolarını kaybediyordu.
- `numpy>=2.0` zorunlu oldu (`np.trapezoid` için).

## 19 Aralık 2026

- Depo kuruldu; kod, gıda sınıflandırması ve ilk sonuçlar eklendi.
- İndirilen veriler ve arşivler `.gitignore`'a alındı.
- README'ye ilk H1 ve H2 bulguları yazıldı. Bunlar yarıda kalan bir çalıştırmaya dayanıyordu.
- Ajan kuralları için `AGENTS.md` eklendi.
