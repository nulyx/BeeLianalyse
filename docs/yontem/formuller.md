# Formüller

Projede kullanılan formüller ve amaçları. Testlerin anlatımı: [İstatistiksel testler](istatistik.md),
[Arı kaybı simülasyonu](simulasyon.md).

| Simge | Anlamı |
|---|---|
| $k$ | Bitkinin bağlantı sayısı (farklı arı türü) |
| $n$ | Bitkinin kayıt sayısı |
| $s$ | Bitkinin geçtiği veri kaynağı sayısı |
| $g$ | Gıda bitkisi ise 1, değilse 0 |
| $B$ | Ağdaki toplam arı türü sayısı |

## Ağ (`network/build.py`)

**Bal arısı payı.** Bitkinin kayıtlarının ne kadarı bal arısına ait?

```math
\text{pay} = \frac{n_{\text{Apis mellifera}}}{n}
```

## H1: bağlantı sayısı (`analysis/stats.py`)

**Mann-Whitney U.** Ham farkı ortalamaya dayanmadan sınar. $x$ gıda, $y$ diğer bitkilerin değeridir.

```math
U = \sum_{i=1}^{n_1} \sum_{j=1}^{n_2} \left( [x_i > y_j] + \tfrac{1}{2}[x_i = y_j] \right)
```

**Cliff's δ.** Farkın büyüklüğü: 0 fark yok, 1 gıda hep önde, −1 hep geride.

```math
\delta = \frac{2U}{n_1 n_2} - 1
```

**Kolmogorov-Smirnov.** İki dağılımın birikimli eğrileri arasındaki en büyük uzaklık.

```math
D = \max_x \left| F_1(x) - F_2(x) \right|
```

**Seyreltme.** Gözlem miktarını eşitler. En az 10 kaydı olan her bitkiden yerine koymadan 10 kayıt
çekilir, farklı arı türleri sayılır; sonuç 20 tekrarın ortalamasıdır.

```math
k_{10} = \frac{1}{20} \sum_{t=1}^{20} \left| \text{t. çekilişteki farklı arı türleri} \right|
```

**Tabakalı permütasyon.** Gıda etiketleri aynı familya ve benzer kayıt sayısındaki (10 dilim) bitkiler
arasında $M$ kez karıştırılır. $d$ grup ortalamaları farkıdır; H1'de $\log k$ üzerinden hesaplanır.

```math
d_{\text{düzeltilmiş}} = d_{\text{gözlenen}} - \bar d_{\text{karıştırma}}
\qquad
p = \frac{1 + \sum_{m=1}^{M} \left[ |d_m - \bar d| \ge |d_{\text{gözlenen}} - \bar d| \right]}{M + 1}
```

**Negatif binom regresyon.** Aynı kayıt sayısında gıda bitkisinin kaç kat fazla arısı var? İkinci modelde
kaynak sayısı da kontrol edilir ($\beta_3$ terimi).

```math
\log E[k] = \beta_0 + \beta_1 g + \beta_2 \log n \; (+ \, \beta_3 \log s)
\qquad
\mathrm{Var}(k) = \mu + \alpha \mu^2
\qquad
\text{oran} = e^{\beta_1}
```

**Eşleştirme.** Her gıda bitkisi, aynı familyadan kayıt sayısı en yakın diğer bitkiyle eşlenir; fark en
fazla 2 kat olabilir. Çiftler Wilcoxon işaretli sıra testiyle karşılaştırılır.

```math
\left| \log n_{\text{gıda}} - \log n_{\text{diğer}} \right| \le \log 2
```

## H2: arı kaybı (`analysis/simulate.py`, `analysis/hypotheses.py`)

**Dayanıklılık.** Bitki son arısını kaybettiğinde çıkarılmış arı oranı. $r_b$, $b$ arısının çıkarılma
sırasıdır; tekrarların ortalaması alınır.

```math
R = \frac{\max_{b \,\in\, \text{ortaklar}} r_b}{B}
```

**Rastgele kayıpta beklenen değer.** Bu senaryonun esasen bağlantı sayısını ölçtüğünü gösterir.

```math
E[R] = \frac{k}{k+1} \cdot \frac{B+1}{B} \approx \frac{k}{k+1}
```

**Korunan bağlantı.** $x$ oranında arı çıkarıldığında bitkinin kalan bağlantılarının oranı. Grup
ölçütleri bundan türer: `connected` $c > 0$, `lost_half` $c < 0{,}5$ olan bitkilerin oranı.

```math
c(x) = \frac{k_{\text{kalan}}(x)}{k}
\qquad
\text{rastgele kayıpta } E[c(x)] = 1 - x
```

**Eğri altı alan** (`retained_auc`). Bütün kayıp sürecini tek sayıya indirir; %5'lik adımlarda yamuk
kuralıyla hesaplanır.

```math
A = \int_0^1 c(x)\,dx \approx \sum_i \frac{c(x_i) + c(x_{i+1})}{2} \, (x_{i+1} - x_i)
```

**Belirsizlik bandı.** Simülasyon tekrarlarının %2,5 ve %97,5 yüzdelikleri.

**Kontrollü model.** H2'nin asıl sınavı: aynı bağlantı ve kayıt sayısında gıda bitkisi daha mı dayanıklı?
$Y$, $R$ ya da $A$'dır; $\beta_1$ tablolarda `ayni_baglanti_coef` sütunudur.

```math
Y = \beta_0 + \beta_1 g + \beta_2 \log k + \beta_3 \log n + \varepsilon
```

Bütün regresyonlarda standart hatalar familyaya göre kümelenir.

## Arı ilişkileri (`analysis/bee_overlap.py`, `reporting/bee_network.py`)

$P_a$, $a$ arısının (tür ya da cins) bağlandığı bitkilerin kümesidir.

**Ortak bitki sayısı.** Grafikteki çizgi kalınlığı bununla doğru orantılıdır.

```math
O_{ab} = \left| P_a \cap P_b \right|
```

**Jaccard oranı.** Benzerliği, çok bitkiye bağlı arıların büyüklük etkisinden büyük ölçüde arındırır.

```math
J_{ab} = \frac{\left| P_a \cap P_b \right|}{\left| P_a \cup P_b \right|}
```

**Daire yarıçapı.** Kayıt sayısıyla yarıçap değil, dairenin alanı doğru orantılı olsun diye karekök alınır.

```math
r_a = r_{\max} \sqrt{\frac{n_a}{n_{\max}}}
```

## Kaynak denetimi (`data/overview.py`)

**Cins doluluğu.** Bir arı, kaynağın listesindeki bir bitki cinsinin ne kadarına bağlı? 1'e yakın değerler,
bağlantıların cins düzeyinden türlere genişletildiğini düşündürür. En az 5 türü olan cinslere bakılır.

```math
\text{doluluk} = \frac{\text{arının bağlı olduğu tür sayısı}}{\text{cinsin kaynaktaki tür sayısı}}
```
