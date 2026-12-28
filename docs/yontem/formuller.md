# Formüller

Projede kullanılan formüller, **en önemliden en önemsize**. Önem, formülün H1 ve H2 kararındaki payına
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
çıktığı için H2 desteklenmiyor. $Y$, aşağıdaki dayanıklılık $R$ ya da eğri altı alan $A$'dır.

<sub>Kod: `analysis/hypotheses.py`</sub>

### 4. Dayanıklılık

```math
R = \frac{\max_{b \,\in\, \text{ortaklar}} r_b}{B}
```

Arı türleri teker teker silinirken bitki son arısını ne zaman kaybediyor? 0,76, arıların %76'sı
gidene kadar en az bir arısı kaldı demektir. $r_b$, $b$ arısının silinme sırasıdır; tekrarların
ortalaması alınır.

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

## Sonucu sınayan formüller

Aynı sorulara başka yoldan bakar; kararın ne kadar sağlam olduğunu gösterir.

### 6. Seyreltme

```math
k_{10} = \frac{1}{20} \sum_{t=1}^{20} \left| \text{t. çekilişteki farklı arı türleri} \right|
```

Her bitkiye eşit şans verir: en az 10 kaydı olan her bitkiden rastgele 10 kayıt çekilir ve içinde
kaç farklı arı olduğu sayılır. İşlem 20 kez yinelenip ortalaması alınır. Böylece çok gözlenmiş
bitkinin avantajı kalkar.

<sub>Kod: `analysis/stats.py`</sub>

### 7. Eşleştirme

```math
\left| \log n_{\text{gıda}} - \log n_{\text{diğer}} \right| \le \log 2
```

Her gıda bitkisine, aynı familyadan ve kayıt sayısı en yakın bir "ikiz" bulunur. Kayıt sayıları
arasında en fazla 2 kat fark olabilir. İkizler Wilcoxon işaretli sıra testiyle karşılaştırılır.

<sub>Kod: `analysis/stats.py`</sub>

### 8. Rastgele kayıpta beklenen dayanıklılık

```math
E[R] = \frac{k}{k+1} \cdot \frac{B+1}{B} \approx \frac{k}{k+1}
```

Arılar rastgele silinirse dayanıklılık neredeyse yalnızca arı sayısına bağlıdır: 1 arısı olan
bitkide yaklaşık 0,50, 4 arısı olanda 0,80. Bu yüzden rastgele senaryo H2 için ayrı bir kanıt
sayılmaz, H1'i tekrarlar.

<sub>Kod: `analysis/simulate.py`</sub>

### 9. Korunan bağlantı

```math
c(x) = \frac{k_{\text{kalan}}(x)}{k}
\qquad
\text{rastgele kayıpta } E[c(x)] = 1 - x
```

Arıların bir bölümü silindiğinde bitkinin arılarının ne kadarı duruyor? 10 arısından 4'ü kalan
bitkide 0,4'tür. Grafiklerdeki "en az bir bağlantısı kalan" ($c > 0$) ve "yarısından fazlasını
kaybeden" ($c < 0{,}5$) bitki oranları bundan hesaplanır.

<sub>Kod: `analysis/simulate.py`</sub>

### 10. Eğri altı alan

```math
A = \int_0^1 c(x)\,dx \approx \sum_i \frac{c(x_i) + c(x_{i+1})}{2} \, (x_{i+1} - x_i)
```

Korunan bağlantı eğrisinin tamamını tek sayıya indirir (`retained_auc`). Büyük olması, bitkinin
arılarını kayıp süreci boyunca daha uzun koruduğunu gösterir.

<sub>Kod: `analysis/simulate.py`</sub>

## Ham farkı gösteren formüller

Gözlem miktarını hesaba katmaz; tek başlarına karar için kullanılmaz.

### 11. Mann-Whitney U

```math
U = \sum_{i=1}^{n_1} \sum_{j=1}^{n_2} \left( [x_i > y_j] + \tfrac{1}{2}[x_i = y_j] \right)
```

Her gıda bitkisi ($x$) her diğer bitkiyle ($y$) karşılaştırılır ve kaç kez önde olduğu sayılır;
eşitlik yarım puandır. Birkaç aşırı yüksek değer sonucu bozamaz.

<sub>Kod: `analysis/stats.py`</sub>

### 12. Cliff's δ

```math
\delta = \frac{2U}{n_1 n_2} - 1
```

Farkın ne kadar büyük olduğunu söyler. 0 fark yok, 1 gıda hep önde, −1 hep geride demektir. Ana
ağdaki 0,17 küçük bir farktır.

<sub>Kod: `analysis/stats.py`</sub>

### 13. Kolmogorov-Smirnov

```math
D = \max_x \left| F_1(x) - F_2(x) \right|
```

İki grubun birikimli eğrileri arasındaki en geniş açıklığı ölçer. Yalnızca ortadaki değere değil,
dağılımın bütününe bakar.

<sub>Kod: `analysis/stats.py`</sub>

## Betimleyen ve denetleyen formüller

Hipotezleri sınamaz; veriyi tanımaya, denetlemeye ve çizmeye yarar.

### 14. Cins doluluğu

```math
\text{doluluk} = \frac{\text{arının bağlı olduğu tür sayısı}}{\text{cinsin kaynaktaki tür sayısı}}
```

Şüpheli veri kaynaklarını yakalar. Bir arı, bir bitki cinsinin bütün türlerine bağlı görünüyorsa
kayıt büyük olasılıkla tek tek gözlenmemiş, cinsten türetilmiştir. En az 5 türü olan cinslere
bakılır; Reji Chacko derlemesi ana ağdan bu denetimle çıkarıldı.

<sub>Kod: `data/overview.py`</sub>

### 15. Bal arısı payı

```math
\text{pay} = \frac{n_{\text{Apis mellifera}}}{n}
```

Bitkinin kayıtlarının ne kadarı bal arısına ait? 0,25, her dört kayıttan birinin bal arısı olduğunu
gösterir.

<sub>Kod: `network/build.py`</sub>

### 16. Ortak bitki sayısı

```math
O_{ab} = \left| P_a \cap P_b \right|
```

İki arının (tür ya da cins) ikisinin de gittiği bitkiler sayılır. $P_a$, $a$ arısının bitkileridir.
Arı grafiklerindeki çizgi kalınlığı budur.

<sub>Kod: `analysis/bee_overlap.py`</sub>

### 17. Jaccard oranı

```math
J_{ab} = \frac{\left| P_a \cap P_b \right|}{\left| P_a \cup P_b \right|}
```

Ortak bitkilerin, iki arının gittiği bütün bitkilere oranıdır: 0 hiç ortak yok, 1 bitkileri tamamen
aynı. Çok bitkiye giden arıların herkesle ortak görünmesini büyük ölçüde dengeler.

<sub>Kod: `analysis/bee_overlap.py`</sub>

### 18. Daire yarıçapı

```math
r_a = r_{\max} \sqrt{\frac{n_a}{n_{\max}}}
```

Yalnızca çizim içindir. Kaydı 4 kat olan arının dairesi 4 kat alan kaplasın diye karekök alınır;
yoksa büyük daireler olduğundan çok daha büyük görünürdü.

<sub>Kod: `reporting/bee_network.py`</sub>

## Hepsi için geçerli iki not

- **Standart hata:** Regresyonlarda familyaya göre kümelenir. Akraba bitkiler birbirine benzediği için
  bağımsız kanıt sayılmazlar.
- **Belirsizlik bandı:** Simülasyon grafiklerindeki gölge, tekrarların %2,5 ile %97,5 yüzdelikleri
  arasıdır; tekrarların %95'i bu aralığa düşer.
