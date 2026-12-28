# Arı türleri ve cinsleri arasındaki ilişkiler

İki arı türünün ilişkisi, ikisinin de bağlandığı **ortak bitki türü sayısıyla** ölçülür. Bu bölüm
betimleyicidir; H1 ve H2 testlerine girmez.

![Ana ağda arı türleri arasındaki ilişkiler](../../results/ari_turleri/ana.png)

## Nasıl okunur?

- Her daire bir arı türüdür. Dairenin **alanı** türün kayıt sayısıyla doğru orantılıdır.
- Çizgi kalınlığı iki türün ortak bitki sayısıyla doğru orantılıdır; ortak bitkisi olmayan çiftlere
  çizgi çizilmez.
- Okunabilir kalması için en çok kaydı olan 30 tür gösterilir (ana ağda 3.538 arı türü var).
- Daire büyüklüğü ve çizgi kalınlığı her varyantın kendi en büyük değerine göredir; farklı varyantların
  grafikleri gözle karşılaştırılmaz, tablolara bakılır.

## Ana ağda ne görülüyor?

- **En çok ortak bitki** bal arısı ile *Bombus terrestris* arasında: 709 bitki. Ardından
  *Bombus impatiens* (695) ve *Bombus pascuorum* (564) geliyor.
- **Bal arısının üstünlüğü büyüklüğünden geliyor.** 3.239 bitkiye bağlı olduğu için herkesle çok ortağı
  var, ama *B. terrestris* ile ortak bitkilerin toplam içindeki payı (Jaccard) yalnızca 0,21.
- **Oranca en benzer türler** birkaç *Bombus* türü: *B. lapidarius* – *B. lucorum* (0,52) ve
  *B. pascuorum* – *B. lapidarius* (0,51).
- *Trigona corvina* neredeyse yalnız: hiçbir türle 13'ten fazla ortak bitkisi yok.

## Cinsler arasında

![Ana ağda arı cinsleri arasındaki ilişkiler](../../results/ari_cinsleri/ana.png)

Tür grafiğindeki 30 türün 23'ü *Bombus* olduğu için öbür arılar orada az görünür. Cins grafiği bütün
türleri cinslerinde toplar; bir bitki, cinsin kaç türüyle bağlantılı olursa olsun bir kez sayılır.

- **En çok ortak bitki** *Bombus* ile *Apis* arasında: 1.870 bitki. Oranca en benzer çift de bu
  (Jaccard 0,36).
- Onları oranca *Lasioglossum* – *Halictus* (0,35) ve *Andrena* – *Lasioglossum* (0,33) izliyor.
- *Bombus* 106.561 kayıtla ağın en çok gözlenen cinsi; ikinci sıradaki *Apis* 30.701 kayıtta.

## Dikkat

- Çok türü olan cinsler, sırf tür sayıları yüzünden daha çok bitkiye bağlı görünür. Örneğin
  *Andrena* 420, *Apis* 5 türle temsil ediliyor; tür sayısı grafikte adın yanında yazar.
- Kayıt sayısı türün doğadaki bolluğu değil, ne kadar sık **gözlendiğidir**.
- Çok gözlenen türlerin daha çok bitkisi, dolayısıyla daha çok ortak bitkisi görünür. Benzerlik için
  tablodaki `jaccard` sütununa da bakılmalı.
- Farklı kıtalarda yaşayan türler de aynı bitkiyi paylaşabilir; ortak bitki, türlerin aynı yerde
  birlikte bulunduğunu ya da rekabet ettiğini göstermez.

Tablolar: [`ari_turleri/ana.csv`](../../results/ari_turleri/ana.csv),
[`ari_cinsleri/ana.csv`](../../results/ari_cinsleri/ana.csv)
