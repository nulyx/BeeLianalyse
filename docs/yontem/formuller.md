# <img src="../gorsel/simge/analiz.svg" width="32" align="top" alt=""> Formüller

Projenin dokuz ana formülü, **en önemliden en önemsize**. Önem, formülün H1 ve H2 kararındaki payına
göre belirlendi. Her formülün altında ne anlattığı sade bir dille yazar.

Testlerin anlatımı: [İstatistiksel testler](istatistik.md),
[Arı kaybı simülasyonu](simulasyon.md).

| Simge | Anlamı |
|---|---|
| $k$ | Bitkinin bağlantı sayısı (farklı arı türü) |
| $n$ | Bitkinin kayıt sayısı |
| $s$ | Bitkinin geçtiği veri kaynağı sayısı |
| $g$ | Gıda bitkisi ise 1, değilse 0 |
| $B$ | Ağdaki toplam arı türü sayısı |
| $\beta$ | Modelin veriden hesapladığı katsayı |
| $\mu$, $\alpha$ | Modelin beklediği bağlantı sayısı; verinin bunun çevresinde ne kadar saçıldığı |

## Sonucu belirleyen formüller

H1 ve H2 hakkındaki kararlar bunlara dayanır.

### 1. Bağlantı sayısı

```math
k = \text{bitkide kaydı olan farklı arı türü sayısı}
```

Bir bitkiye kaç çeşit arı geliyor? Aynı arı yüz kez görülse de bir sayılır. Projedeki hemen her
hesap bu sayıyla başlar.

![Bağlantı sayısının dağılımı ve kayıt sayısıyla ilişkisi](../../results/h1_baglanti/ana.png)

<sub>Kod: `network/build.py`</sub>

### 2. Negatif binom regresyon (H1)

```math
\log E[k] = \beta_0 + \beta_1 g + \beta_2 \log n \; (+ \, \beta_3 \log s)
\qquad
\mathrm{Var}(k) = \mu + \alpha \mu^2
\qquad
\text{oran} = e^{\beta_1}
```

Çok gözlenen bitkide doğal olarak çok arı bulunur. Bu model, kayıt sayısı aynı olan bitkilerde gıda
olmanın fark yaratıp yaratmadığını sorar. Oran 1 ise fark yoktur; ana ağdaki 1,09, gıda bitkilerinde
%9 daha fazla arı türü demektir. Parantezdeki terim yalnızca veri kaynağı sayısının da eşitlendiği
ikinci modelde vardır.

<sub>Kod: `analysis/stats.py`</sub>

### 3. Kontrollü dayanıklılık modeli (H2)

```math
Y = \beta_0 + \beta_1 g + \beta_2 \log k + \beta_3 \log n + \varepsilon
```

H2'nin asıl sınavıdır. Arı sayısı ve kayıt sayısı aynı olan iki bitkiden gıda olanı arı kaybına daha
mı dayanıklı? $\beta_1$ bu farkı verir (tablolarda `ayni_baglanti_coef`). Ana ağda neredeyse sıfır
çıktığı için H2 desteklenmiyor. $Y$, aşağıdaki dayanıklılık $R$'dir.

<sub>Kod: `analysis/hypotheses.py`</sub>

### 4. Dayanıklılık

```math
R = \frac{\max_{b \,\in\, \text{ortaklar}} r_b}{B}
```

Arı türleri teker teker silinirken bitki son arısını ne zaman kaybediyor? 0,76, arıların %76'sı
gidene kadar en az bir arısı kaldı demektir. $r_b$, $b$ arısının silinme sırasıdır; tekrarların
ortalaması alınır.

Bundan iki şey daha çıkar:

- **Korunan bağlantı:** arıların bir bölümü silindiğinde bitkinin arılarının ne kadarı duruyor? 10
  arısından 4'ü kalan bitkide 0,4'tür. Simülasyon grafiklerinin alt iki satırı bununla çizilir.
- **Rastgele kayıpta** dayanıklılık yaklaşık $k/(k+1)$ olur: 1 arısı olan bitkide 0,50, 4 arısı olanda
  0,80. Bu yüzden rastgele senaryo H2 için ayrı bir kanıt sayılmaz, H1'i tekrarlar.

![Üç arı kaybı senaryosu](../../results/h2_dayaniklilik/ana.png)

<sub>Kod: `analysis/simulate.py`</sub>

### 5. Tabakalı permütasyon (H1)

```math
d_{\text{düzeltilmiş}} = d_{\text{gözlenen}} - \bar d_{\text{karıştırma}}
\qquad
p = \frac{1 + \sum_{m=1}^{M} \left[ |d_m - \bar d| \ge |d_{\text{gözlenen}} - \bar d| \right]}{M + 1}
```

"Bu fark şans eseri çıkabilir miydi?" sorusunu yanıtlar. Gıda etiketleri, aynı familyadan ve benzer
kayıt sayısındaki bitkiler arasında $M$ kez karıştırılır. Gerçek fark, karışık hâllerin çoğundan
büyükse şansla açıklanamaz. $d$, iki grubun ortalama farkıdır; H1'de $\log k$ üzerinden hesaplanır.

<sub>Kod: `analysis/stats.py`</sub>

## Destekleyen formüller

Kararın sağlamlığını ve verinin güvenilirliğini gösterir.

### 6. Seyreltme (H1)

```math
k_{10} = \frac{1}{20} \sum_{t=1}^{20} \left| \text{t. çekilişteki farklı arı türleri} \right|
```

Her bitkiye eşit şans verir: en az 10 kaydı olan her bitkiden rastgele 10 kayıt çekilir ve içinde
kaç farklı arı olduğu sayılır. İşlem 20 kez yinelenip ortalaması alınır. Böylece çok gözlenmiş
bitkinin avantajı kalkar.

<sub>Kod: `analysis/stats.py`</sub>

### 7. Cliff's δ (H1)

```math
U = \sum_{i=1}^{n_1} \sum_{j=1}^{n_2} \left( [x_i > y_j] + \tfrac{1}{2}[x_i = y_j] \right)
```

```math
\delta = \frac{2U}{n_1 n_2} - 1
```

Her gıda bitkisi ($x$) her diğer bitkiyle ($y$) karşılaştırılır ve kaç kez önde olduğu sayılır; eşitlik
yarım puandır. Bu sayı ($U$) Mann-Whitney testinin de temelidir. $\delta$ onu kolay okunur hâle getirir:
0 fark yok, 1 gıda hep önde, −1 hep geride demektir. Ana ağdaki 0,17 küçük bir farktır. Gözlem miktarını
hesaba katmadığı için tek başına karar vermez.

<sub>Kod: `analysis/stats.py`</sub>

### 8. Cins doluluğu

```math
\text{doluluk} = \frac{\text{arının bağlı olduğu tür sayısı}}{\text{cinsin kaynaktaki tür sayısı}}
```

Şüpheli veri kaynaklarını yakalar. Bir arı, bir bitki cinsinin bütün türlerine bağlı görünüyorsa
kayıt büyük olasılıkla tek tek gözlenmemiş, cinsten türetilmiştir. En az 5 türü olan cinslere
bakılır; Reji Chacko derlemesi ana ağdan bu denetimle çıkarıldı.

<sub>Kod: `data/overview.py`</sub>

### 9. Jaccard oranı

```math
J_{ab} = \frac{\left| P_a \cap P_b \right|}{\left| P_a \cup P_b \right|}
```

İki arının ortak bitkilerinin, gittikleri bütün bitkilere oranıdır: 0 hiç ortak yok, 1 bitkileri
tamamen aynı. $P_a$, $a$ arısının (tür ya da cins) bitkileridir. Üstteki sayı, yani ortak bitki sayısı,
arı grafiklerindeki çizgi kalınlığıdır. Oran, çok bitkiye giden arıların herkesle ortak görünmesini
büyük ölçüde dengeler. Bitki grafiklerinde aynı hesap ortak arı türleriyle yapılır.
`_oran.png` grafiklerindeki çizgi kalınlığı bu orandır.

![Arı türlerinin Jaccard oranları](../../results/ari_turleri/ana_oran.png)

<sub>Kod: `analysis/overlap.py`</sub>

## Ek kontroller

Yeni bir soruya cevap vermezler; "başka yöntemle de baktık" demek için hesaplanmaya devam ederler.

- **Eşleştirme (H1):** her gıda bitkisi, aynı familyadan ve kayıt sayısı en yakın (en fazla 2 kat farklı)
  bir bitkiyle eşlenir. Çiftler Wilcoxon işaretli sıra testiyle karşılaştırılır. Permütasyonla aynı
  şeyleri eşitler; ana ağda sonucu sınırda (p = 0,050).
- **Eğri altı alan (H2, `retained_auc`):** korunan bağlantı eğrisinin altındaki alan. Kontrollü modelde
  $R$ yerine bu konunca da H2 desteklenmiyor.

## Hepsi için geçerli iki not

- **Standart hata:** Regresyonlarda familyaya göre kümelenir. Akraba bitkiler birbirine benzediği için
  bağımsız kanıt sayılmazlar.
- **Belirsizlik bandı:** Simülasyon grafiklerindeki gölge, tekrarların %2,5 ile %97,5 yüzdelikleri
  arasıdır; tekrarların %95'i bu aralığa düşer.
