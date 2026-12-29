# <img src="../gorsel/simge/ag.svg" width="32" align="top" alt=""> Tür ve cins ilişkileri: arılar ve bitkiler

İki arı türünün ilişkisi, ikisinin de bağlandığı **ortak bitki türü sayısıyla** ölçülür. İki bitkinin
ilişkisi ise **ortak arı türü sayısıyla** ölçülür. Bu bölüm
betimleyicidir; H1 ve H2 testlerine girmez.

![Ana ağda arı türleri arasındaki ilişkiler](../../results/ari_turleri/ana.png)

## Nasıl okunur?

- Her daire bir arı türüdür. Dairenin **alanı** türün kayıt sayısıyla doğru orantılıdır.
- Çizgi kalınlığı iki türün ortak bitki sayısıyla doğru orantılıdır; ortak bitkisi olmayan çiftlere
  çizgi çizilmez.
- Çizgiler çok sıklaşırsa hepsi aynı oranda inceltilir; daireler halkaya sığmazsa hepsi aynı oranda
  küçülür. Grafik içindeki oranlar değişmez.
- Okunabilir kalması için en çok kaydı olan 30 tür gösterilir (ana ağda 3.538 arı türü var).
- Daire büyüklüğü ve çizgi kalınlığı her varyantın kendi en büyük değerine göredir; farklı varyantların
  grafikleri gözle karşılaştırılmaz, tablolara bakılır.

## İki tür grafik

| Dosya | Daire | Çizgi | Soru |
|---|---|---|---|
| `<varyant>.png` | Kayıt sayısı | Ortak bağlantı sayısı | Ne kadar çok ortakları var? |
| `<varyant>_oran.png` | Hepsi eşit | Jaccard oranı | Ne kadar benziyorlar? |

Çok gözlenen türün ortak bağlantısı da çok görünür; oran grafiği bu etkiyi azaltır. Kayıt sayısına bölmek
denendi ve kullanılmadı: yeni kayıtlar giderek daha az yeni bağlantı getirdiği için en az gözlenen
cinsleri öne çıkarıyor. Jaccard oranı etkiyi **tamamen kaldırmaz**:

- Arı cinslerinde ortak bitki sayısının çiftin kayıt sayısıyla sıra korelasyonu 0,68, Jaccard'ınki 0,33.
- Büyüklükleri çok farklı iki türde oran yüksek çıkamaz. *Bombus terrestris*'in 928 bitkisinin %76'sı
  bal arısıyla ortak, ama bal arısının 3.239 bitkisi olduğu için oran 0,21; en fazla 0,29 olabilirdi.
- Az gözlenen türün bitkilerinin bir kısmı henüz kaydedilmediği için oranı olduğundan farklı çıkabilir.

## Arı türleri arasında

- **En çok ortak bitki** bal arısı ile *Bombus terrestris* arasında: 709 bitki. Ardından
  *Bombus impatiens* (695) ve *Bombus pascuorum* (564) geliyor.
- **Bal arısının üstünlüğü büyüklüğünden geliyor.** 3.239 bitkiye bağlı olduğu için herkesle çok ortağı
  var, ama *B. terrestris* ile ortak bitkilerin toplam içindeki payı (Jaccard) yalnızca 0,21.
- **Oranca en benzer türler** birkaç *Bombus* türü: *B. lapidarius* – *B. lucorum* (0,52) ve
  *B. pascuorum* – *B. lapidarius* (0,51).
- *Trigona corvina* neredeyse yalnız: hiçbir türle 13'ten fazla ortak bitkisi yok.

![Ana ağda arı türlerinin benzerliği](../../results/ari_turleri/ana_oran.png)

## Arı cinsleri arasında

![Ana ağda arı cinsleri arasındaki ilişkiler](../../results/ari_cinsleri/ana.png)

Tür grafiğindeki 30 türün 23'ü *Bombus* olduğu için öbür arılar orada az görünür. Cins grafiği bütün
türleri cinslerinde toplar; bir bitki, cinsin kaç türüyle bağlantılı olursa olsun bir kez sayılır.

- **En çok ortak bitki** *Bombus* ile *Apis* arasında: 1.870 bitki. Oranca en benzer çift de bu
  (Jaccard 0,36).
- Onları oranca *Lasioglossum* – *Halictus* (0,35) ve *Andrena* – *Lasioglossum* (0,33) izliyor.
- *Bombus* 106.561 kayıtla ağın en çok gözlenen cinsi; ikinci sıradaki *Apis* 30.701 kayıtta.

![Ana ağda arı cinslerinin benzerliği](../../results/ari_cinsleri/ana_oran.png)

## Bitki türleri arasında

![Ana ağda bitki türleri arasındaki ilişkiler](../../results/bitki_turleri/ana.png)

Renk bitkinin kullanımını gösterir: turuncu gıda, gri diğer, mavi belirsiz.

- En çok kaydı olan 30 bitkinin 5'i gıda: karahindiba, elma, ayçiçeği, yaban mersini
  (*Vaccinium corymbosum*) ve *Camassia quamash*.
- **En çok ortak arı** karahindiba ile elma arasında: 121 arı türü. İkisi de gıda sayılıyor.
- **Oranca en benzer çift** *Camassia quamash* – *C. leichtlinii* (Jaccard 0,54): aynı cinsten iki tür.
- 30 bitkinin ortak arısı olmayan hiçbir çifti yok; ortadaki çiftin 23 ortak arı türü var.

![Ana ağda bitki türlerinin benzerliği](../../results/bitki_turleri/ana_oran.png)

## Bitki cinsleri arasında

![Ana ağda bitki cinsleri arasındaki ilişkiler](../../results/bitki_cinsleri/ana.png)

Turuncu cinslerin ağda en az bir gıda türü var; cinsin öbür türleri gıda olmayabilir. 30 cinsin 13'ü böyle.

- **En çok ortak arı** *Ranunculus* – *Potentilla* (133), *Ranunculus* – *Taraxacum* (131) ve
  *Centaurea* – *Cirsium* (130) arasında.
- **Oranca en benzer çift** *Symphyotrichum* – *Rudbeckia* (Jaccard 0,42).

![Ana ağda bitki cinslerinin benzerliği](../../results/bitki_cinsleri/ana_oran.png)

## Dikkat

- Çok türü olan cinsler, sırf tür sayıları yüzünden daha çok bitkiye bağlı görünür. Örneğin
  *Andrena* 420, *Apis* 5 türle temsil ediliyor; tür sayısı grafikte adın yanında yazar.
- Kayıt sayısı türün doğadaki bolluğu değil, ne kadar sık **gözlendiğidir**.
- Çok gözlenen türlerin daha çok bitkisi, dolayısıyla daha çok ortak bitkisi görünür. Benzerlik için
  tablodaki `jaccard` sütununa da bakılmalı.
- Farklı kıtalarda yaşayan türler de aynı bitkiyi paylaşabilir; ortak bitki, türlerin aynı yerde
  birlikte bulunduğunu ya da rekabet ettiğini göstermez.

Tablolar: [`ari_turleri/ana.csv`](../../results/ari_turleri/ana.csv),
[`ari_cinsleri/ana.csv`](../../results/ari_cinsleri/ana.csv),
[`bitki_turleri/ana.csv`](../../results/bitki_turleri/ana.csv),
[`bitki_cinsleri/ana.csv`](../../results/bitki_cinsleri/ana.csv)
