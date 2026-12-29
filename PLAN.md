# <img src="docs/gorsel/simge/plan.svg" width="32" align="top" alt=""> PLAN

Yapılacak işler, önem sırasıyla. Biten iş buradan silinir ve [`DEVLOG.md`](DEVLOG.md)'ye yazılır.

## Öncelikli

- [ ] **Sonuç raporunu yayınla.** Hazır `results.md`, `sonuclar-v1` etiketiyle GitHub sürümü olarak
      yayınlanmalı; bulut oturumunun sürüm oluşturma izni yok.
- [ ] **Denetim tablolarını onayla.** `data/audit/gida_denetimi.csv` ve `gida_urun_turu.csv`
      taslaktır; bir proje üyesi `onay` sütununu doldurmalı.
- [ ] **Ana gıda tanımına karar ver.** Kullanım kaydı olmayan 2.800 bitki "diğer" grubunda mı kalsın,
      "belirsiz" mi sayılsın? Taşınırsa H1'in regresyondaki farkı anlamlılığını yitiriyor
      ([rapor](docs/raporlar/06-gida-tanimi.md)).
- [ ] **Redhead ve ark. 2018 kaynağına karar ver.** Bağlantıları cinsten türlere genişletilmiş
      görünüyor. Yöntemini oku; gerekirse ana ağdan çıkar.

## Analiz

- [ ] **H3 (yeni hipotez): Gıda bitkileri birbirine daha benzer arılara dayanıyor.** H2 kaç arı
      kaldığına bakıyor, bu arıların ne kadar farklı olduğuna bakmıyor. Ana test sonuçlara bakılmadan,
      28 Aralık 2026'da belirlendi:
  - Ölçü: arı cinsi çeşitliliği, Shannon H = −Σ pⱼ·ln pⱼ (pⱼ: bitkinin arı türlerinden j cinsinde
    olanların payı).
  - Ana test: H ~ gıda + log(bağlantı) + log(kayıt), familyaya göre kümelenmiş standart hata. Ana ağ,
    gıda ve diğer bitkiler (belirsizler hariç), en az 2 arı türü olanlar.
  - Karar: gıda katsayısı negatif ve iki yönlü p < 0,05 ise desteklenir.
  - Öbür varyantlar ve ölçüler yalnızca sağlamlık kontrolüdür.
- [ ] Tozlayıcıya bağımlı gıda bitkilerini ayrı incele (Klein ve ark. 2007 bağımlılık sınıfları).
- [ ] Familya yerine filogenetik ağaçla akrabalık kontrolü yap (ör. V.PhyloMaker).
- [ ] Bölgesel farkları incele: Kuzey Amerika ve Avrupa'da H1 farkı neden görünmüyor?
- [ ] Çoklu test düzeltmesi ekle ya da ana testi önceden tek bir test olarak belirle.

## Kod

- [ ] `--variants` ya da düşük tekrar sayısı `--out` olmadan verildiğinde `results/` üzerine
      yazılmasını engelle.
- [ ] Okuma (`data/load.py`), sınıflandırma (`classify`) ve eşleştirme (`matched_pairs`) için test yaz.
- [ ] `run_meta.json`'a paket sürümlerini, veri md5'ini ve rastgelelik tohumunu ekle.
- [ ] GRIN sürümünü sabitle ya da indirilen dosyanın tarihini ve özetini kaydet.
- [ ] `beelianalyse` komutu yalnızca sürüm yazdırıyor; pipeline'ı çalıştırsın ya da kaldırılsın.

## Depo

- [ ] GitHub Actions ile `pytest` ve `ruff` çalıştır.
