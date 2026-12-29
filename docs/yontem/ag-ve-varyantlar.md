# <img src="../gorsel/simge/varyant.svg" width="32" align="top" alt=""> Ağ ve varyantlar

Ağ iki parçalıdır: bir yanda bitki türleri, öbür yanda arı türleri. Bir bitkinin **bağlantı sayısı**,
kaydı olan farklı arı türlerinin sayısıdır.

Aşağıda bitkiler, ortak arı türlerine göre birbirine bağlanmış hâlde görünüyor (en çok kaydı olan 30 tür):

![Ana ağda bitki türleri arasındaki ilişkiler](../../results/bitki_turleri/ana.png)

## Varyantlar

Tanımlar `pipeline/variants.py` içindedir.

| Varyant | Fark |
|---|---|
| `ana` | Ana analiz |
| `apis_haric` | Bal arısı çıkarılmış |
| `genis_etkilesim` | `interactswith` ve `hashost` dahil |
| `genis_etkilesim_apis_haric` | Geniş etkileşim, bal arısı çıkarılmış |
| `en_az_5_kayit` | En az 5 kaydı olan bitkiler |
| `reji_chacko_dahil` | Reji Chacko ve ark. 2024 (trophiCH) derlemesi eklenmiş |
| `kuzey_amerika`, `avrupa` | Bölgesel ek analizler, yalnızca koordinatlı kayıtlar |

Her varyantın grafikleri: [`results.md`](../../results.md).

Bütün varyantlarda kesin kopya kayıtlar çıkarılmıştır.

`reji_chacko_dahil` dışındaki hiçbir varyant trophiCH derlemesini içermez. Gerekçe:
[Veri ve ana ağ](../raporlar/01-veri-ve-ana-ag.md).

## Genişletilmiş kaynak denetimi

`genus_filling` (`data/overview.py`), her kaynakta arıların bağlı oldukları cinslerin ne kadarına
bağlandığını ölçer. Gözlem verisinde bir arının cinsin bütün türlerine bağlanması enderdir. Yüksek
oran, bağlantıların cins düzeyinden türlere genişletildiğini düşündürür.
