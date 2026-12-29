<div align="center">

<img src="docs/gorsel/logo.svg" alt="BeeLianalyse logosu: petek içinde bir çiçek ve ona uçan bir arı" width="180">

# BeeLianalyse

### Gıda bitkileri arı–bitki ağında ayrıcalıklı mı?

*Dünya genelindeki arı–bitki etkileşim kayıtlarında, insan gıdası olarak kullanılan bitkilerin
daha çok arı türüyle bağlantılı ve arı kaybına daha dayanıklı olup olmadığını sınayan analiz.*

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
[![Lisans](https://img.shields.io/badge/Lisans-MIT-yellow?style=for-the-badge)](LICENSE)
![Veri](https://img.shields.io/badge/Veri-CC_BY_4.0-lightgrey?style=for-the-badge)

![H1](https://img.shields.io/badge/H1_bağlantı-zayıf_destek-F2A900?style=flat-square)
![H2](https://img.shields.io/badge/H2_dayanıklılık-desteklenmiyor-C0392B?style=flat-square)
![Kayıt](https://img.shields.io/badge/ana_ağ-230.231_kayıt-2E86C1?style=flat-square)
![Ağ](https://img.shields.io/badge/ağ-3.538_arı_×_7.757_bitki-D95F02?style=flat-square)

[<img src="docs/gorsel/simge/sonuc.svg" width="20" align="top" alt=""> Sonuçlar](#sonuclar) ·
[<img src="docs/gorsel/simge/h1.svg" width="20" align="top" alt=""> H1](#h1) ·
[<img src="docs/gorsel/simge/h2.svg" width="20" align="top" alt=""> H2](#h2) ·
[<img src="docs/gorsel/simge/kurulum.svg" width="20" align="top" alt=""> Kurulum](#kurulum) ·
[<img src="docs/gorsel/simge/grafik.svg" width="20" align="top" alt=""> Grafikler](results.md) ·
[<img src="docs/gorsel/simge/rapor.svg" width="20" align="top" alt=""> Sonuç raporu](https://github.com/nulyx/BeeLianalyse/releases) ·
[<img src="docs/gorsel/simge/belge.svg" width="20" align="top" alt=""> Belgeler](docs/README.md)

</div>

---

<a id="sonuclar"></a>

## <img src="docs/gorsel/simge/sonuc.svg" width="28" align="top" alt=""> Sonuçlar bir bakışta

| Hipotez | Sonuç | Kısaca |
|---|:-:|---|
| <img src="docs/gorsel/simge/h1.svg" width="20" align="top" alt=""> **H1:** Gıda bitkileri daha çok arı türüyle bağlantılı | <img src="docs/gorsel/simge/kismen.svg" width="20" align="top" alt=""> **Zayıf destek** | Ham veride medyan **5'e 3**. Ama farkın büyük kısmı gıda bitkilerinin daha sık gözlenmesinden geliyor; aynı kayıt sayısında yalnızca **~%9** fazlalık kalıyor. |
| <img src="docs/gorsel/simge/h2.svg" width="20" align="top" alt=""> **H2:** Gıda bitkileri arı kaybına daha dayanıklı | <img src="docs/gorsel/simge/hayir.svg" width="20" align="top" alt=""> **Desteklenmiyor** | Aynı sayıda arı ortağı olan bitkiler karşılaştırıldığında **anlamlı fark yok** (katsayı −0,003, p = 0,85). |

> [!IMPORTANT]
> **Ana bulgu:** Gıda bitkileri arı ağında ilk bakışta "daha bağlantılı" ve "daha dayanıklı"
> görünüyor. Ancak bu avantajın neredeyse tamamı **örnekleme yanlılığından** kaynaklanıyor:
> ekili bitkiler daha sık ve daha çok kaynakta gözlemleniyor, gözlem arttıkça da daha çok arı türü
> kaydediliyor.

### <img src="docs/gorsel/simge/ag.svg" width="28" align="top" alt=""> Ana ağ

<table>
<tr>
<td align="center"><img src="docs/gorsel/simge/rapor.svg" width="36" align="top" alt=""><br><b>230.231</b><br><sub>kayıt</sub></td>
<td align="center"><img src="docs/gorsel/simge/ag.svg" width="36" align="top" alt=""><br><b>51.937</b><br><sub>arı–bitki bağlantısı</sub></td>
<td align="center"><img src="docs/gorsel/simge/ari.svg" width="36" align="top" alt=""><br><b>3.538</b><br><sub>arı türü</sub></td>
<td align="center"><img src="docs/gorsel/simge/bitki.svg" width="36" align="top" alt=""><br><b>7.757</b><br><sub>bitki türü</sub></td>
</tr>
<tr>
<td align="center"><img src="docs/gorsel/simge/gida.svg" width="36" align="top" alt=""><br><b>401</b><br><sub>gıda bitkisi</sub></td>
<td align="center"><img src="docs/gorsel/simge/diger.svg" width="36" align="top" alt=""><br><b>5.364</b><br><sub>diğer bitki</sub></td>
<td align="center"><img src="docs/gorsel/simge/belirsiz.svg" width="36" align="top" alt=""><br><b>1.992</b><br><sub>belirsiz bitki</sub></td>
<td align="center"><img src="docs/gorsel/simge/varyant.svg" width="36" align="top" alt=""><br><b>8</b><br><sub>analiz varyantı</sub></td>
</tr>
</table>

<details>
<summary><b><img src="docs/gorsel/simge/temizleme.svg" width="20" align="top" alt=""> Veri temizleme adımları</b> (981.982 → 230.231 kayıt)</summary>

| Adım | Kalan kayıt |
|---|--:|
| Ham veri | 981.982 |
| Geçerli ad biçimi | 981.968 |
| Bitki tür düzeyinde tanımlı | 649.649 |
| Ana etkileşim tipleri (`visitsflowersof`, `pollinates`, `visits`) | 373.958 |
| Reji Chacko ve ark. 2024 derlemesi çıkarıldıktan sonra | 264.649 |
| Kesin kopya kayıtlar çıkarıldıktan sonra | **230.231** |

Ayrıntılar: [Veri ve ana ağ raporu](docs/raporlar/01-veri-ve-ana-ag.md)

</details>

---

## <img src="docs/gorsel/simge/analiz.svg" width="28" align="top" alt=""> Analiz akışı

```mermaid
flowchart LR
    A[("GloBI<br/>981.982 kayıt")]:::veri --> B["Temizleme<br/>tür düzeyi, etkileşim tipi,<br/>kaynak ve kopya filtresi"]:::adim
    G[("USDA GRIN<br/>gıda kullanımları")]:::veri --> C["Sınıflandırma<br/>gıda / diğer / belirsiz"]:::adim
    B --> D["İki parçalı ağ<br/>arı × bitki"]:::adim
    C --> D
    D --> H1["H1<br/>bağlantı sayısı"]:::hip
    D --> S["Arı kaybı<br/>simülasyonu"]:::adim
    S --> H2["H2<br/>dayanıklılık"]:::hip

    classDef veri fill:#FFF3C4,stroke:#F2A900,color:#000
    classDef adim fill:#E8F1FB,stroke:#2E86C1,color:#000
    classDef hip fill:#FCE4D6,stroke:#D95F02,color:#000
```

---

<a id="h1"></a>

## <img src="docs/gorsel/simge/h1.svg" width="28" align="top" alt=""> H1: Gıda bitkileri daha çok arı türüyle bağlantılı mı?

![Ana ağda bağlantı sayısı dağılımı ve kayıt sayısıyla ilişkisi](docs/sonuclar/h1_baglanti/ana.png)

<sub>**Sol:** Turuncu gıda eğrisi sağda, yani gıda bitkilerinin bağlantı sayısı daha yüksek.
**Sağ:** Bağlantı sayısı, kayıt sayısıyla (gözlem yoğunluğu) birlikte güçlü biçimde artıyor;
farkın asıl kaynağı bu.</sub>

| Ölçüt (ana ağ) | <img src="docs/gorsel/simge/gida.svg" width="20" align="top" alt=""> Gıda | <img src="docs/gorsel/simge/diger.svg" width="20" align="top" alt=""> Diğer | Sonuç |
|---|:-:|:-:|---|
| Medyan bağlantı (arı türü) | **5** | 3 | <img src="docs/gorsel/simge/evet.svg" width="20" align="top" alt="Evet"> Ham fark açık (Mann-Whitney p = 1·10⁻⁸) |
| Medyan kayıt sayısı | **7** | 4 | <img src="docs/gorsel/simge/uyari.svg" width="20" align="top" alt="Dikkat"> Gıda bitkileri ~2 kat daha sık gözlenmiş |
| Tek arı türüyle bağlantılı bitki | %27 | %33 | |
| Seyreltilmiş bağlantı (her bitkiden 10 kayıt) | 6,47 | 6,25 | <img src="docs/gorsel/simge/hayir.svg" width="20" align="top" alt="Hayır"> Anlamlı değil (p = 0,13) |

**Kontrollü testler** (aynı familya ve benzer kayıt sayısı):

| Test | Sonuç | |
|---|---|:-:|
| Permütasyon | Ham farkın (0,39 log) yalnızca **altıda biri** kalıyor: 0,065 | <img src="docs/gorsel/simge/evet.svg" width="20" align="top" alt="Anlamlı"> p < 0,001 |
| NB regresyon | Aynı kayıt sayısında **%9** daha fazla arı türü: 1,09 [1,01–1,18] | <img src="docs/gorsel/simge/evet.svg" width="20" align="top" alt="Anlamlı"> p = 0,02 |
| NB + veri kaynağı sayısı | Fark kayboluyor: 1,01 | <img src="docs/gorsel/simge/hayir.svg" width="20" align="top" alt="Anlamsız"> p = 0,77 |
| Eşleştirilmiş çiftler | +2,0 arı türü | <img src="docs/gorsel/simge/kismen.svg" width="20" align="top" alt="Sınırda"> p = 0,050 |
| Kuzey Amerika ve Avrupa | Hiçbir kontrollü testte fark yok | <img src="docs/gorsel/simge/hayir.svg" width="20" align="top" alt="Anlamsız"> |

> [!NOTE]
> **Yargı:** Gıda bitkileri biraz daha fazla arı türüyle bağlantılı görünüyor, ama ham farkın
> çoğu daha sık ve daha çok kaynakta gözlenmelerinden geliyor. Sonuç gıda tanımına da duyarlı:
> GRIN'de kullanım kaydı olmayan bitkiler çıkarılınca regresyondaki fark anlamsızlaşıyor
> (1,07, p = 0,12).
> <img src="docs/gorsel/simge/rapor.svg" width="20" align="top" alt=""> [Tam rapor](docs/raporlar/02-h1-baglanti.md)

---

<a id="h2"></a>

## <img src="docs/gorsel/simge/h2.svg" width="28" align="top" alt=""> H2: Gıda bitkileri arı kaybına daha mı dayanıklı?

Üç senaryo simüle edildi: <img src="docs/gorsel/simge/rastgele.svg" width="20" align="top" alt=""> **rastgele** kayıp (1000 tekrar), <img src="docs/gorsel/simge/genelci.svg" width="20" align="top" alt=""> **önce genelci** arılar ve
<img src="docs/gorsel/simge/uzman.svg" width="20" align="top" alt=""> **önce uzman** arılar (100'er tekrar).

![Ana ağda üç arı kaybı senaryosu ve üç ölçüt](docs/sonuclar/h2_dayaniklilik/ana.png)

<sub>**Sütunlar:** kayıp senaryoları. **Satırlar:** en az bir bağlantısı kalan bitki, korunan
bağlantı oranı, bağlantılarının yarısından fazlasını kaybeden bitki. Bantlar %95 aralık.</sub>

**Dayanıklılık:** Bir bitkinin bütün arı bağlantılarını kaybettiği anda çıkarılmış arı türlerinin
oranı (0–1, yüksek = daha dayanıklı). Ana ağ ortalamaları:

| Senaryo | <img src="docs/gorsel/simge/gida.svg" width="20" align="top" alt=""> Gıda | <img src="docs/gorsel/simge/diger.svg" width="20" align="top" alt=""> Diğer | <img src="docs/gorsel/simge/belirsiz.svg" width="20" align="top" alt=""> Belirsiz | Bağlantı sayısı kontrol edilince |
|---|:-:|:-:|:-:|---|
| <img src="docs/gorsel/simge/rastgele.svg" width="20" align="top" alt=""> Rastgele | **0,76** | 0,72 | 0,65 | Bilgi taşımıyor (≈ k/(k+1), yalnızca bağlantı sayısına bağlı) |
| <img src="docs/gorsel/simge/genelci.svg" width="20" align="top" alt=""> Önce genelciler | **0,28** | 0,23 | 0,26 | <img src="docs/gorsel/simge/hayir.svg" width="20" align="top" alt="Anlamsız"> Fark yok: −0,003, p = 0,85 |
| <img src="docs/gorsel/simge/uzman.svg" width="20" align="top" alt=""> Önce uzmanlar | **0,97** | 0,95 | 0,89 | <img src="docs/gorsel/simge/hayir.svg" width="20" align="top" alt="Anlamsız"> Hiçbir varyantta anlamlı değil |

> [!NOTE]
> **Yargı:** Gıda bitkileri bağlantısız kalmaya daha geç ulaşıyor, ama yalnızca daha çok arı
> ortakları olduğu için. Aynı sayıda ortağı olan bitkiler arasında, Reji Chacko derlemesinin
> çıkarıldığı varyantların **hiçbirinde** anlamlı fark yok. Eski ana ağdaki küçük avantaj (+0,025)
> bu derlemeden kaynaklanıyordu.
> <img src="docs/gorsel/simge/rapor.svg" width="20" align="top" alt=""> [Tam rapor](docs/raporlar/03-h2-kirilganlik.md)

---

## <img src="docs/gorsel/simge/ag.svg" width="28" align="top" alt=""> Arılar ve bitkiler arasındaki ilişkiler

![Ana ağda en çok kaydı olan 30 arı türü ve ortak bitkileri](docs/sonuclar/ari_turleri/ana.png)

<sub>Her daire bir arı türü. **Daire ne kadar büyükse** türün o kadar çok kaydı var; **çizgi ne kadar
kalınsa** iki türün o kadar çok ortak bitkisi var. En çok kaydı olan 30 tür gösteriliyor.</sub>

En çok ortak bitki bal arısı ile *Bombus terrestris* arasında (709). Oranca en benzer çift ise
*Bombus lapidarius* ile *Bombus lucorum*: bitkilerinin %52'si ortak.

Bu 30 türün 23'ü *Bombus*. Bütün arı çeşitliliğini görmek için aynı grafik **cinsler** arasında:

![Ana ağda en çok kaydı olan 30 arı cinsi ve ortak bitkileri](docs/sonuclar/ari_cinsleri/ana.png)

<sub>Adın yanındaki tür sayısına dikkat: çok türü olan cinsler doğal olarak daha çok bitkiye bağlı.</sub>

**Bitkiler** için de aynı grafik: çizgi kalınlığı iki bitkinin ortak arı türü sayısı, turuncu daireler
gıda bitkileri. En çok ortak arı karahindiba ile elma arasında (121 tür).

![Ana ağda en çok kaydı olan 30 bitki türü ve ortak arıları](docs/sonuclar/bitki_turleri/ana.png)

![Ana ağda en çok kaydı olan 30 bitki cinsi ve ortak arıları](docs/sonuclar/bitki_cinsleri/ana.png)

Çok gözlenen türlerin çizgisi doğal olarak kalın çıkar. **Oran grafikleri** bu etkiyi azaltır: daireler
eşit, çizgi ortak bağlantıların toplam içindeki payı (Jaccard).

Oran grafikleri: [Arı türleri](docs/sonuclar/ari_turleri/ana_oran.png) ·
[Arı cinsleri](docs/sonuclar/ari_cinsleri/ana_oran.png) ·
[Bitki türleri](docs/sonuclar/bitki_turleri/ana_oran.png) ·
[Bitki cinsleri](docs/sonuclar/bitki_cinsleri/ana_oran.png)

<img src="docs/gorsel/simge/rapor.svg" width="20" align="top" alt=""> [Tam rapor](docs/raporlar/08-tur-iliskileri.md) ·
<img src="docs/gorsel/simge/sonuc.svg" width="20" align="top" alt=""> [Arı türleri](docs/sonuclar/ari_turleri/ana.csv) · [Arı cinsleri](docs/sonuclar/ari_cinsleri/ana.csv) ·
[Bitki türleri](docs/sonuclar/bitki_turleri/ana.csv) · [Bitki cinsleri](docs/sonuclar/bitki_cinsleri/ana.csv)

---

## <img src="docs/gorsel/simge/kontrol.svg" width="28" align="top" alt=""> Sağlamlık kontrolleri

| Kontrol | Ne bulundu? | Rapor |
|---|---|:-:|
| <img src="docs/gorsel/simge/bal.svg" width="20" align="top" alt=""> **Bal arısı** çıkarıldı | Gıda bitkilerinde bal arısının payı daha yüksek (%25'e %17), ama çıkarılınca fark *büyüyor* (Cliff's δ 0,17 → 0,21). Avantaj bal arısından gelmiyor. | [Rapor](docs/raporlar/04-bal-arisi.md) |
| <img src="docs/gorsel/simge/belge.svg" width="20" align="top" alt=""> **Reji Chacko ve ark. 2024** çıkarıldı | Bu derleme cins düzeyindeki kayıtlardan tür bağlantıları türetiyor; eski ağdaki bağlantıların **%53'ü** yalnızca ondan geliyordu. | [Rapor](docs/raporlar/01-veri-ve-ana-ag.md) |
| <img src="docs/gorsel/simge/kopya.svg" width="20" align="top" alt=""> **Kopya kayıtlar** çıkarıldı | Kayıtların **%13'ü** (34.418) kesin kopyaydı. Çıkarılınca H1 oranı 1,11'den 1,09'a indi. | [Rapor](docs/raporlar/07-tekrarli-kayitlar.md) |
| <img src="docs/gorsel/simge/etiket.svg" width="20" align="top" alt=""> **Gıda tanımı** 7 farklı biçimde denendi | H2 hiçbir tanımda desteklenmiyor. H1, yedi tanımın dördünde regresyonda anlamlılığını yitiriyor. | [Rapor](docs/raporlar/06-gida-tanimi.md) |

<img src="docs/gorsel/simge/grafik.svg" width="20" align="top" alt=""> Bütün sonuç grafikleri: **[`results.md`](results.md)**

> [!WARNING]
> **Sınırlılıklar:** Bir arının bitkiyi ziyaret etmesi onu tozlaştırdığı anlamına gelmez. Veride
> sinek, kelebek gibi diğer tozlayıcılar yok. Simülasyonlar öngörü değil, senaryodur. Gıda
> sınıflandırması GRIN'in kapsamına bağlı.
> <img src="docs/gorsel/simge/rapor.svg" width="20" align="top" alt=""> [Tüm sınırlılıklar](docs/raporlar/05-sinirliliklar.md)

---

<a id="kurulum"></a>

## <img src="docs/gorsel/simge/kurulum.svg" width="28" align="top" alt=""> Kurulum

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## <img src="docs/gorsel/simge/kullanim.svg" width="28" align="top" alt=""> Kullanım

```bash
python -m beelianalyse.data.download  # ham veriyi indir ve doğrula
python -m beelianalyse.data.load      # CSV -> parquet
python -m beelianalyse.pipeline       # ana analiz -> results/

# duyarlılık tabloları -> results/duyarlilik/ (ana komuttan sonra)
python -m beelianalyse.pipeline.label_sensitivity
python -m beelianalyse.pipeline.duplicate_sensitivity

# belgelerdeki grafikleri yenile (isteğe bağlı)
python -m beelianalyse.pipeline.update_docs
```

> [!TIP]
> `results/` git'e eklenmez, bu komutlarla oluşur; yeniden çalıştırınca üzerine yazılır. Denemeler için ayrı klasör ve hızlı
> ayarlar: [Yeniden üretme](docs/gelistirme/yeniden-uretme.md).

## <img src="docs/gorsel/simge/varyant.svg" width="28" align="top" alt=""> Testler

```bash
pytest
ruff check src tests
```

## <img src="docs/gorsel/simge/klasor.svg" width="28" align="top" alt=""> Klasörler

| Yol | İçerik |
|---|---|
| <img src="docs/gorsel/simge/kod.svg" width="20" align="top" alt=""> `src/beelianalyse/` | Kod ([yapısı](docs/gelistirme/kod-yapisi.md)) |
| <img src="docs/gorsel/simge/varyant.svg" width="20" align="top" alt=""> `tests/` | Testler, kodla aynı klasör düzeninde |
| <img src="docs/gorsel/simge/veri.svg" width="20" align="top" alt=""> `data/` | Veri açıklaması ve işlenmiş gıda sınıflandırması |
| <img src="docs/gorsel/simge/sonuc.svg" width="20" align="top" alt=""> `results/` | Komutlarla üretilen tablolar ve grafikler; depoda yoktur ([açıklaması](docs/gelistirme/ciktilar.md)) |
| <img src="docs/gorsel/simge/belge.svg" width="20" align="top" alt=""> `docs/` | Raporlar, yöntem ve geliştirme belgeleri |
| <img src="docs/gorsel/simge/plan.svg" width="20" align="top" alt=""> [`PLAN.md`](PLAN.md) · <img src="docs/gorsel/simge/gunluk.svg" width="20" align="top" alt=""> [`DEVLOG.md`](DEVLOG.md) | Yapılacaklar · yapılanlar |

---

<div align="center">

**<img src="docs/gorsel/simge/belge.svg" width="20" align="top" alt=""> Veri kaynakları**

Noori, S., Seltmann, K., Orr, M. (2026). *A curated and integrated dataset for exploring global
bee-plant interactions.* Zenodo. [doi:10.5281/zenodo.18303036](https://doi.org/10.5281/zenodo.18303036) · CC BY 4.0
<br>
USDA, Agricultural Research Service, GRIN-Global Taxonomy · Ayrıntılar: [`data/README.md`](data/README.md)
<br>
Kod [MIT lisansıyla](LICENSE) dağıtılır; veri setleri kendi lisanslarına tabidir.

<sub><img src="docs/gorsel/simge/ari.svg" width="20" align="top" alt=""> Arılar olmadan sofralarımız eksik kalır.</sub>

</div>
