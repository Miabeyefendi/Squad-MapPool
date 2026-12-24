# Squad Map Pool

[English](../../README.md) · **Türkçe** · [Español](./README_ES.md) · [简体中文](./README_ZH.md) · [Русский](./README_RU.md)

Squad sunucuları için oylama pool'u ayarları ve her birinin simülasyonu.

Çoğu vanilla sunucuda bütün raundların yaklaşık üçte biri Narva, Mutaha ve Fallujah'tır. Biri oynandığında, sonraki 3 raund içinde çoğu zaman diğer ikisinden biri geri gelir. Buradaki pool'lar bu haritaları kaldırmadan araya mesafe koymaya çalışır ve yalnız sunucunun kendi cfg dosyalarını kullanır. Eklenti gerekmez.

![Art arda 30 raund](../../design/charts/sequence.svg)

## İndir

<!-- BEGIN:download -->
Her pool, [sürüm sayfasında](https://github.com/Miabeyefendi/Squad-MapPool/releases/latest) ayrı bir zip olarak durur. Hangisini alacağından emin değilsen **Recommended-Day-Evening.zip** dosyasını al. Her zip'te cfg dosyaları, VoteConfig satırları ve bir `HOW-TO-INSTALL.txt` var.

Zip'lerin içinde yalnız metin dosyaları (cfg ve txt) var. Onları `python src/main.py` üretir, sabit tarih ve dosya sırasıyla `releases/` klasörüne yazar. Yani kendin üretip SHA-256 değerlerini karşılaştırabilirsin.

<details><summary>Bütün zip'lerin SHA-256 değerleri</summary>

| Dosya | SHA-256 |
|---|---|
| `All-Maps-Best.zip` | `f24a00d7d4acb19762d52ec9642d37212d6d2fd2bf0fbae4a73997220126c7e2` |
| `All-Pools.zip` | `fde9b05b5b0a357c1f9e16766bb7f5bd368517c1cb416bcc76e178f60021da06` |
| `Big-Maps.zip` | `75fdcf6667cfe26a615cee4053703c1e04d41ea51ede6bffbb75cf041fec6d4b` |
| `Biome-Balanced.zip` | `aff37ccdc7e84a1c6fead212f03b044defc3d85db6e7c10320402f5a3a4cb848` |
| `Default-All-Layers.zip` | `0046ad9e3f81172cd269856b7bf0f6877f953d79c31aef61faf13a9064da5b1d` |
| `Keşif.zip` | `6f889dd282c57adfd295898148ace3967d9d6d66a96923c25b9ba32773d26b1a` |
| `Favorites-2-Weeks.zip` | `aab88d32358e4a94d41bfbccbaa519491f2ee7885271a0e43166ce66413b33c7` |
| `Favorites-3-Weeks.zip` | `e9006cec5ab7bd3f6da2bd6c6d24272b8f5e763ab52d0fa9e5becd916bb4befb` |
| `Favorites-4-Weeks.zip` | `32d57759a1df7d25bb95a4574abe693eecb71837704b8e15706b0e43ffc41784` |
| `Favorites-5-Weeks.zip` | `b597ee1c6423fe39584d3b061c980b24c244319271a790fc40311bf6ca60f583` |
| `Favorites-6-Weeks.zip` | `28bef820fadc8b9cda35f478d4a01ee0e4b6b7a7de96d92f492d49cb9f7b4a39` |
| `Favorites-7-Weeks.zip` | `fd2b966185b4c9a18d1d2f3d7aaa58eaba6850690c8ccc4428436a188d063d74` |
| `Low-Variety-2-Weeks.zip` | `37edf2f691af14ee8a3033611f7653a44c3d9abd8e938813eb029f104318ca23` |
| `Low-Variety-3-Weeks.zip` | `a4635a190a88d268e0a71ebe375ea1041a61890153b5fb66d42e4e674817cfb8` |
| `Low-Variety-4-Weeks.zip` | `c6cd10fdcb520877a0f9cea30569ef2a20ee26334e2fef8577cf11157e6dd791` |
| `Low-Variety-5-Weeks.zip` | `55b7e9d059cf7f2229d8d099f605bf6e7bef135553c1b94429fad62642c72d15` |
| `Low-Variety-6-Weeks.zip` | `9f321194ad8234afbdad324be03dbcd0db24dcf14485729c7511d15418c3729f` |
| `Low-Variety-7-Weeks.zip` | `0d7ac6b3bf930f25349ab4fb57d8529c6145ce1451a9005a8f09ddcaa40eb38d` |
| `Medium-Maps.zip` | `c68f15879b913a79d77229ef001ed77227b6893883c9903121b8783a03c8a43e` |
| `Only-Invasion.zip` | `8c325a779d789e54c1168f1154417daee7bf18e6079daf0c9d82485236d9a1e9` |
| `Only-RAAS.zip` | `16aa48d1b778d126b14697f5e72dedfca25c7cd504cc7618de4973801025aa2d` |
| `Recommended-Day-Evening.zip` | `620a76aa3661ab012752529c5896155d8c9590937adaaaae33c6e5505e5910c9` |
| `Rising-Maps.zip` | `5a493a3122eda5090d8cac83fb9c518cba02b8430c8f015d1d8dc11314d4db54` |
| `Seed-Low-Players.zip` | `4d95062801221562455b023f0cf2b06e5668bced0ff1cc977818ebe9f6c22fa8` |
| `Small-Maps.zip` | `538f1963f6e7e3e049cdcb974e60f7491bde5ff9e3402b06622b314ae241f34a` |
| `Variety-2-Weeks.zip` | `db023748d95e7d22024f834a2278e765a4c08ce9029e2ad2f75ff7db714b9653` |
| `Variety-3-Weeks.zip` | `60440380a61897095deebb85f20c053f230e81f270e9deefff967bb2c26ba36b` |
| `Variety-4-Weeks.zip` | `f34ab865b9c4c051cbcd08674d72800859edbc70d7983dc01ec0ed47e53f9a4e` |
| `Variety-5-Weeks.zip` | `7e458d1042d7e563bed29bbec760096de63ef460d7ec73cf8e885fc4795be314` |
| `Variety-6-Weeks.zip` | `44ea2566008af50af1fa411087a3c66f1a483e8ae454169a15e407754a32f12d` |
| `Variety-7-Weeks.zip` | `a70777515b67f9c48762abc33230e3ddfe3f28468e46141dfc5654bc4b656eb9` |
| `Weekly-4-Weeks.zip` | `5962f34d37f15aec1ef7f84cef07f3bd7309ddc2dfc80cb93bb4531323d18296` |
| `Weekly-5-Weeks.zip` | `28a06b84bb41089bb75e3af028d5665612ad4135d4d8207eca2d668081fa36cc` |

</details>
<!-- END:download -->

## Pool nasıl kullanılır

1. `Server.cfg` içinde `MapRotationMode=LayerList_Vote` ve `UseVoteLayer=true` olmalı.
2. Pool'un `LayerVoting*.cfg` dosyalarını (zip'inden ya da [`src/configs/pools/`](../../src/configs/pools) klasöründen) `ServerConfig/` içine kopyala.
3. Pool'un `VoteConfig.cfg` dosyasındaki anahtarları `ServerConfig/VoteConfig.cfg` ile birleştir. Listede olmayan anahtarlar olduğu gibi kalır.
4. Sunucuyu yeniden başlat. Haftalık pool'larda, haftalık yeniden başlatmada sıradaki haftanın dosyasını kopyala.

Her pool'da seçenekleri yeniden çekme (reroll) açık kalır (`CanRegenerateLayerList=true`) ve AAS layer'ı yoktur.

## Sonuçlar

![Pool karşılaştırması](../../design/charts/pool-compare.svg)

**Büyük 3**: Narva, Mutaha ve Fallujah. **3 raund içinde büyük 3**: büyük 3'ten biri oynandıktan sonra, sonraki 3 raund içinde bir başka büyük 3 haritasının ne sıklıkla geri geldiği. **Gevşetilen kural**: oylama ekranının MapSkip ve biyom kurallarıyla ne sıklıkla doldurulamadığı, yani modelin bir seçenek için bir kuralı yok saymak zorunda kaldığı durumlar.

<!-- BEGIN:pools -->
Modelin kontrolü: "bugün" pool'unda büyük 3 payı %32, ilk 5 payı %55 çıkıyor. B döneminde gerçek sunucularda %32 ve %50 (23 harita içinde).

| Pool | Layer | Oylama | Büyük 3 payı | Sonraki raundda büyük 3 | 3 raund içinde büyük 3 | Harita / gün | Harita / hafta | RAAS | Gevşetilen kural |
|---|---|---|---|---|---|---|---|---|---|
| [Bugün (varsayılan oylama sunucusunun modeli)](../../src/configs/pools/00-today) | 75 | 4R+2I, atlama 1 | %32 | %24 | %68 | 8,2 | 16,1 | %78 | %0 |
| [Haftalık plan, 4 hafta](../../src/configs/pools/01-weekly-plan-4w) | 38-40 | 5R+1I, atlama 8 | %8 | %0 | %1 | 10,9 | 18,2 | %84 | %1 |
| [Haftalık plan, 5 hafta](../../src/configs/pools/02-weekly-plan-5w) | 38 | 5R+1I, atlama 8 | %6 | %0 | %2 | 10,9 | 18,1 | %84 | %1 |
| [Gündüz / akşam pool'u](../../src/configs/pools/03-day-night) | 40-42 | 5R+1I, atlama 3, biyom | %18 | %5 | %34 | 9,5 | 18,9 | %85 | %2 |
| [Bütün haritalar, en iyi sürüm](../../src/configs/pools/04-all-best) | 44 | 5R+1I, atlama 3, biyom | %35 | %29 | %68 | 8,9 | 17,6 | %89 | %0 |
| [Yalnız RAAS, en iyi sürüm](../../src/configs/pools/05-raas-best) | 23 | 6R+0I, atlama 3, biyom | %35 | %29 | %69 | 8,9 | 17,8 | %100 | %0 |
| [Yalnız Invasion, en iyi sürüm](../../src/configs/pools/06-invasion-best) | 21 | 0R+6I, atlama 3, biyom | %36 | %30 | %70 | 8,8 | 16,8 | %0 | %0 |
| [Büyük ve çok büyük haritalar](../../src/configs/pools/07-size-large) | 33 | 5R+1I, atlama 3, biyom | %0 | %0 | %0 | 8,2 | 12,9 | %87 | %51 |
| [Orta boy haritalar](../../src/configs/pools/08-size-medium) | 11 | 3R+1I, atlama 1 | %97 | %97 | %100 | 3,3 | 3,9 | %80 | %100 |
| [Küçük haritalar](../../src/configs/pools/09-size-small) | 9 | 3R+1I, atlama 1 | %0 | %0 | %0 | 4,8 | 5,0 | %84 | %5 |
| [Çeşitlilik döngüsü, 2 hafta](../../src/configs/pools/10-cycle-variety-2w) | 34-36 | 5R+1I, atlama 3, biyom | %18 | %1 | %30 | 8,3 | 15,6 | %82 | %9 |
| [Çeşitlilik döngüsü, 3 hafta](../../src/configs/pools/10-cycle-variety-3w) | 31-32 | 5R+1I, atlama 3, biyom | %18 | %0 | %2 | 7,9 | 15,1 | %82 | %9 |
| [Çeşitlilik döngüsü, 4 hafta](../../src/configs/pools/10-cycle-variety-4w) | 28-32 | 5R+1I, atlama 3, biyom | %13 | %0 | %1 | 8,0 | 14,9 | %82 | %26 |
| [Çeşitlilik döngüsü, 5 hafta](../../src/configs/pools/10-cycle-variety-5w) | 26-29 | 5R+1I, atlama 3, biyom | %11 | %0 | %1 | 8,0 | 14,7 | %83 | %19 |
| [Çeşitlilik döngüsü, 6 hafta](../../src/configs/pools/10-cycle-variety-6w) | 26-30 | 5R+1I, atlama 3, biyom | %10 | %0 | %2 | 8,1 | 14,6 | %83 | %34 |
| [Çeşitlilik döngüsü, 7 hafta](../../src/configs/pools/10-cycle-variety-7w) | 26-30 | 5R+1I, atlama 3, biyom | %9 | %1 | %2 | 8,1 | 14,5 | %83 | %34 |
| [Favoriler döngüsü, 2 hafta](../../src/configs/pools/11-cycle-favorites-2w) | 32-36 | 5R+1I, atlama 3, biyom | %36 | %29 | %70 | 8,4 | 13,5 | %86 | %6 |
| [Favoriler döngüsü, 3 hafta](../../src/configs/pools/11-cycle-favorites-3w) | 28-33 | 5R+1I, atlama 3, biyom | %38 | %30 | %72 | 8,2 | 12,2 | %87 | %24 |
| [Favoriler döngüsü, 4 hafta](../../src/configs/pools/11-cycle-favorites-4w) | 27-30 | 5R+1I, atlama 3, biyom | %38 | %30 | %72 | 8,2 | 11,5 | %88 | %47 |
| [Favoriler döngüsü, 5 hafta](../../src/configs/pools/11-cycle-favorites-5w) | 25-28 | 5R+1I, atlama 3, biyom | %38 | %30 | %73 | 8,1 | 10,9 | %88 | %63 |
| [Favoriler döngüsü, 6 hafta](../../src/configs/pools/11-cycle-favorites-6w) | 24-28 | 5R+1I, atlama 3, biyom | %38 | %30 | %73 | 8,1 | 10,6 | %88 | %71 |
| [Favoriler döngüsü, 7 hafta](../../src/configs/pools/11-cycle-favorites-7w) | 24-26 | 5R+1I, atlama 3, biyom | %38 | %30 | %73 | 8,0 | 10,4 | %89 | %75 |
| [Düşük çeşitlilik döngüsü, 2 hafta](../../src/configs/pools/12-cycle-low-variety-2w) | 18-19 | 5R+1I, atlama 3, biyom | %53 | %49 | %90 | 6,5 | 8,0 | %89 | %99 |
| [Düşük çeşitlilik döngüsü, 3 hafta](../../src/configs/pools/12-cycle-low-variety-3w) | 16-19 | 5R+1I, atlama 3, biyom | %61 | %61 | %94 | 6,1 | 8,0 | %86 | %99 |
| [Düşük çeşitlilik döngüsü, 4 hafta](../../src/configs/pools/12-cycle-low-variety-4w) | 11-19 | 5R+1I, atlama 3, biyom | %67 | %68 | %96 | 5,7 | 7,9 | %77 | %99 |
| [Düşük çeşitlilik döngüsü, 5 hafta](../../src/configs/pools/12-cycle-low-variety-5w) | 11-19 | 5R+1I, atlama 3, biyom | %62 | %63 | %94 | 6,0 | 7,9 | %80 | %100 |
| [Düşük çeşitlilik döngüsü, 6 hafta](../../src/configs/pools/12-cycle-low-variety-6w) | 11-19 | 5R+1I, atlama 3, biyom | %62 | %62 | %94 | 6,0 | 7,9 | %81 | %99 |
| [Düşük çeşitlilik döngüsü, 7 hafta](../../src/configs/pools/12-cycle-low-variety-7w) | 11-19 | 5R+1I, atlama 3, biyom | %64 | %65 | %95 | 5,9 | 7,9 | %81 | %99 |
| [Seed pool'u (az oyuncu)](../../src/configs/pools/13-seed-low-players) | 7 | 4R+0I, atlama 2 | %0 | %0 | %0 | 6,3 | 7,0 | %100 | %0 |
| [Biyom dengeli](../../src/configs/pools/14-biome-balanced) | 40 | 5R+1I, atlama 3, biyom | %36 | %29 | %71 | 8,7 | 17,2 | %91 | %23 |
| [Yükselen ve yenilenen haritalar](../../src/configs/pools/15-rising) | 44 | 5R+1I, atlama 3, biyom | %29 | %22 | %57 | 8,9 | 17,3 | %86 | %13 |
| [Keşif](../../src/configs/pools/16-discovery) | 41 | 5R+1I, atlama 3, biyom | %34 | %28 | %67 | 9,1 | 18,1 | %97 | %0 |

- **Bugün (varsayılan oylama sunucusunun modeli)** (`00-today`): Bütün RAAS ve Invasion layer'ları, 4 RAAS + 2 Invasion, MapSkipRounds=1, biyom kuralı yok. Her grafikte karşılaştırma tabanı olarak kullanılır.
- **Haftalık plan, 4 hafta** (`01-weekly-plan-4w`): Haftada bir büyük harita (Gorodok ve Yehorivka 4. haftayı paylaşır). Diğer bütün haritalar her hafta var.
- **Haftalık plan, 5 hafta** (`02-weekly-plan-5w`): 4 haftalık planla aynı, ama Gorodok ve Yehorivka'nın kendi haftaları var.
- **Gündüz / akşam pool'u** (`03-day-night`): Gündüz: Narva + Gorodok. Akşam: Mutaha + Fallujah + Yehorivka. Diğer haritalar aynı. VoteConfig.cfg içindeki NightTime ayarını kullanır.
- **Bütün haritalar, en iyi sürüm** (`04-all-best`): Her harita bir kez: en çok oynanan RAAS ve en çok oynanan Invasion layer'ı.
- **Yalnız RAAS, en iyi sürüm** (`05-raas-best`): Her haritanın en çok oynanan RAAS layer'ı. Invasion yok.
- **Yalnız Invasion, en iyi sürüm** (`06-invasion-best`): Invasion'ı olan her haritanın en çok oynanan Invasion layer'ı.
- **Büyük ve çok büyük haritalar** (`07-size-large`): 4 km ve üstü haritalar: Gorodok, BlackCoast, AlBasrah, Manicouagan, GooseBay, Harju, Tallil, Chora, Kohat, Sanxian, Kamdesh, Lashkar, Yehorivka, Skorpo.
- **Orta boy haritalar** (`08-size-medium`): Yalnız Narva, Mutaha, Fallujah, Anvil. 4 harita, 6 seçeneği farklı haritalarla dolduramaz. Bu yüzden 4 seçenek ve UniqueMap=false.
- **Küçük haritalar** (`09-size-small`): Yalnız Kokan, Mestia, Sumari, FoolsRoad, Logar. 4 seçenek.
- **Seed pool'u (az oyuncu)** (`13-seed-low-players`): LayerVotingLowPlayers.cfg için küçük ve hızlı RAAS haritaları. Sunucu dolarken kullanılır.
- **Biyom dengeli** (`14-biome-balanced`): Orman haritalarına 1 layer, çöl haritalarına bütün RAAS'lar + en iyi Invasion, Goose Bay'e (kar) bütün layer'ları verilir. Çöl ve orman yarı yarıya yaklaşır.
- **Yükselen ve yenilenen haritalar** (`15-rising`): Büyük 3 dışında son 3 ayda yükselen haritalar (Gorodok, Yehorivka, BlackCoast, AlBasrah, Manicouagan, Kohat), bütün RAAS ve Invasion layer'larıyla. Diğer haritalar yalnız en iyi RAAS'larıyla.
- **Keşif** (`16-discovery`): Haritaların az oynanan yarısı bütün layer'larıyla. Popüler yarı yalnız birer RAAS layer'ıyla, yani yine de çıkıyorlar.
<!-- END:pools -->

### 2 haftadan 7 haftaya haftalık döngüler

<p>
<img src="../../design/charts/cycle-top3.svg" width="49%" alt="Döngü uzunluğuna göre büyük 3 payı">
<img src="../../design/charts/cycle-repeat.svg" width="49%" alt="Döngü uzunluğuna göre büyük 3 tekrarı">
<img src="../../design/charts/cycle-maps-week.svg" width="49%" alt="Döngü uzunluğuna göre haftalık harita sayısı">
</p>

- **Çeşitlilik döngüsü**: en çok oynanan 9 harita haftalara dağıtılır. Büyük 3'ten iki harita ancak döngü 2 haftaysa aynı haftaya düşer. 3 haftadan sonra büyük 3 tekrarı neredeyse biter.
- **Favoriler döngüsü**: en çok oynanan 9 harita her hafta kalır, yalnız küçük haritalar döner. Büyük 3 payı düşmez, artar. Küçük haritaları döndürmek işe yaramıyor.
- **Düşük çeşitlilik döngüsü**: haftada 8 harita, büyük 3 hep içinde. Pool fazla küçülünce olan budur: büyük 3 bütün raundların yarısından fazlasını alır.

### Modelin gösterdikleri

- Büyük 3'ün payı ancak **aynı oylama ekranında olmadıklarında** düşer. Biri ekranda olduğu sürece çoğu zaman kazanır. Bu yüzden küçük harita ya da küçük haritalara layer eklemek (Keşif, Biyom dengeli) çok az şey değiştirir.
- "Narva, Mutaha, Narva, Mutaha" düzenini bozan tek şey, büyük haritaları zamana yaymaktır (haftalık planlar, gündüz / akşam).
- `MapBiomeSkipRounds=1` ayarının bir yan etkisi var: Goose Bay tek kar haritası olduğu için her raunddan sonra çıkabilir ve daha çok oynanır. Gündüz / akşam pool'unda en çok oynanan harita olur (yaklaşık %13). Bu sorun olursa `MapBiomeSkipRounds=0` ve daha yüksek bir `MapSkipRounds` kullan.
- Yalnız 4 ya da 5 haritayla (orta ve küçük boy pool'lar) ekran farklı haritalarla doldurulamaz. Bu pool'lar ancak seed ya da etkinlik pool'u olarak anlamlıdır.

## Veri

![Harita payı](../../design/charts/map-share.svg)

![En çok oynanan layer'lar](../../design/charts/top-layers.svg)

<!-- BEGIN:data -->
Kaynak: MySquadStats API, vanilla sunucular. A dönemi: 2026-05-21 ile 2026-08-20 arası (36.703 maç). B dönemi: 2026-08-21 ile 2026-11-20 arası (24.146 maç). API tek istekte 92 güne izin veriyor.

**Oyun modları**

| Mod | Maç A | Maç B | Pay B |
|---|---|---|---|
| RAAS | 24.997 | 16.366 | %67,8 |
| Invasion | 6.064 | 4.215 | %17,5 |
| AAS | 5.062 | 3.215 | %13,3 |
| TC | 342 | 167 | %0,7 |
| Skirmish | 162 | 159 | %0,7 |
| Insurgency | 41 | 13 | %0,1 |
| Destruction | 35 | 11 | %0,0 |

**Haritalar** (23 vanilla haritadaki maçların payı, değişim = A payına göre B payı)

| # | Harita | Maç B | Pay B | Değişim | Boyut | Biyom |
|---|---|---|---|---|---|---|
| 1 | Narva | 2.767 | %11,5 | +%3 | 2,8 km (orta) | Orman |
| 2 | Mutaha | 2.577 | %10,7 | +%6 | 2,8 km (orta) | Çöl |
| 3 | Fallujah | 2.267 | %9,4 | -%1 | 3,0 km (orta) | Çöl |
| 4 | Gorodok | 2.202 | %9,1 | +%6 | 4,1 km (büyük) | Orman |
| 5 | Yehorivka | 2.148 | %8,9 | +%3 | 6,3 km (çok büyük) | Orman |
| 6 | BlackCoast | 1.605 | %6,7 | +%10 | 4,6 km (büyük) | Orman |
| 7 | AlBasrah | 1.599 | %6,6 | +%10 | 4,0 km (büyük) | Çöl |
| 8 | Manicouagan | 1.597 | %6,6 | +%2 | 4,0 km (büyük) | Orman |
| 9 | GooseBay | 1.336 | %5,5 | -%9 | 4,0 km (büyük) | Kar |
| 10 | Harju | 967 | %4,0 | -%5 | 4,0 km (büyük) | Orman |
| 11 | Tallil | 878 | %3,6 | -%5 | 4,7 km (büyük) | Çöl |
| 12 | Skorpo | 712 | %3,0 | -%9 | 6,9 km (çok büyük) | Orman |
| 13 | Chora | 446 | %1,9 | -%13 | 4,1 km (büyük) | Çöl |
| 14 | Kohat | 410 | %1,7 | +%2 | 4,6 km (büyük) | Çöl |
| 15 | Anvil | 406 | %1,7 | -%1 | 3,1 km (orta) | Çöl |
| 16 | Kokan | 368 | %1,5 | -%11 | 2,5 km (küçük) | Çöl |
| 17 | Sanxian | 364 | %1,5 | -%14 | 4,6 km (büyük) | Orman |
| 18 | Mestia | 306 | %1,3 | -%14 | 2,4 km (küçük) | Orman |
| 19 | Sumari | 274 | %1,1 | -%8 | 1,3 km (küçük) | Çöl |
| 20 | Kamdesh | 232 | %1,0 | -%15 | 4,0 km (büyük) | Orman |
| 21 | FoolsRoad | 218 | %0,9 | -%29 | 1,8 km (küçük) | Orman |
| 22 | Lashkar | 218 | %0,9 | -%6 | 4,3 km (büyük) | Çöl |
| 23 | Logar | 201 | %0,8 | -%14 | 1,8 km (küçük) | Çöl |

**Harita başına layer sürümleri** (B dönemindeki maçlar, en çok oynanan önce)

| Harita | RAAS | Invasion | En iyi Invasion |
|---|---|---|---|
| Narva | RAAS v1 (1.525) | Invasion v2 (286), Invasion v1 (244) | Invasion v2 |
| Mutaha | RAAS v1 (1.023), RAAS v2 (822) | Invasion v1 (283) | Invasion v1 |
| Fallujah | RAAS v1 (829), RAAS v2 (722) | Invasion v1 (236), Invasion v2 (177) | Invasion v1 |
| Gorodok | RAAS v1 (937), RAAS v2 (838) | Invasion v1 (102), Invasion v2 (101), Invasion v3 (65) | Invasion v1 |
| Yehorivka | RAAS v2 (818), RAAS v1 (781) | Invasion v1 (154), Invasion v2 (152) | Invasion v1 |
| BlackCoast | RAAS v1 (631), RAAS v2 (602) | Invasion v2 (107), Invasion v1 (85), Invasion v3 (56) | Invasion v2 |
| AlBasrah | RAAS v1 (551), RAAS v2 (436), RAAS v3 (0) | Invasion v1 (175), Invasion v2 (120), Invasion v3 (104) | Invasion v1 |
| Manicouagan | RAAS v1 (597), RAAS v2 (588) | Invasion v1 (127), Invasion v2 (94) | Invasion v1 |
| GooseBay | RAAS v1 (557), RAAS v2 (464) | Invasion v1 (128), Invasion v2 (111) | Invasion v1 |
| Harju | RAAS v1 (413), RAAS v2 (224) | Invasion v1 (60), Invasion v3 (43), Invasion v2 (40) | Invasion v1 |
| Tallil | RAAS v1 (249), RAAS v2 (212) | Invasion v1 (353) | Invasion v1 |
| Skorpo | RAAS v1 (454) | Invasion v1 (105), Invasion v3 (74), Invasion v2 (67) | Invasion v1 |
| Chora | RAAS v1 (230) | Invasion v1 (27), Invasion v2 (22) | Invasion v1 |
| Kohat | RAAS v1 (185), RAAS v2 (45) | Invasion v1 (82), Invasion v2 (51) | Invasion v1 |
| Anvil | RAAS v2 (162), RAAS v1 (159) | Invasion v1 (49) | - |
| Kokan | RAAS v1 (219) | Invasion v1 (54) | Invasion v1 |
| Sanxian | RAAS v1 (127), RAAS v2 (120) | Invasion v2 (44), Invasion v1 (27), Invasion v3 (0) | Invasion v2 |
| Mestia | RAAS v1 (167) | Invasion v1 (42) | Invasion v1 |
| Sumari | RAAS v1 (136) | Invasion v1 (52) | Invasion v1 |
| Kamdesh | RAAS v1 (145) | Invasion v1 (29) | Invasion v1 |
| FoolsRoad | RAAS v1 (99) | Invasion v1 (43) | Invasion v1 |
| Lashkar | RAAS v1 (141) | Invasion v1 (44) | Invasion v1 |
| Logar | RAAS v1 (156) | yok | - |

**Yükselenler:** AlBasrah (+%10), BlackCoast (+%10), Mutaha (+%6), Gorodok (+%6), Narva (+%3), Yehorivka (+%3).  
**Düşenler:** FoolsRoad (-%29), Kamdesh (-%15), Mestia (-%14), Sanxian (-%14), Logar (-%14), Chora (-%13), Kokan (-%11), Skorpo (-%9), GooseBay (-%9), Sumari (-%8), Lashkar (-%6), Tallil (-%5), Harju (-%5).
<!-- END:data -->

Ham sayılar [`src/assets/mysquadstats.json`](../../src/assets/mysquadstats.json) içinde. Layer adları, biyomlar ve harita boyutları [SquadLayerList](https://github.com/fantinodavide/SquadLayerList) projesinden gelir ([`src/assets/layers.json`](../../src/assets/layers.json)).

## Model nasıl çalışır

Bu bir modeldir, oyunun kodu değil. Her raund için:

1. Oylama ekranını kur. Her seçeneğin modu sabittir (`GameModeChoices`). Layer, kurallardan geçen layer'lar arasından eşit şansla çekilir: harita henüz ekranda olmayacak (`UniqueMap`), son `MapSkipRounds` raundda oynanmamış olacak, biyomu son `MapBiomeSkipRounds` raundda oynanmamış olacak. Hiçbiri geçmezse kurallar şu sırayla gevşetilir: biyom, harita atlama, farklı harita.
2. Yeniden çekme: ekranda ilk 5 haritadan hiçbiri yoksa oyuncular %60 ihtimalle yeniden çeker. Bir kez yeni ekran gelir.
3. Oyuncular oy verir. Bir layer şu olasılıkla kazanır:

   ```
   P(win) = w(layer) / sum of w on the screen
   w(layer) = share(map) ^ 1.4        (x 0.5 for Invasion)
   ```

   `share`, haritanın B dönemindeki maç payıdır. 1,4 üssü ve 0,5 çarpanı, "bugün" pool'u gerçek büyük 3 ve ilk 5 payını versin diye ayarlandı (sonuç tablosunun üstündeki kontrol satırına bak).

Her pool 25.200 raund çalıştırılır (300 hafta, günde 12 raund). Gündüz / akşam pool'u 6 raundda bir değişir.

`r` tane RAAS layer'ı olan bir haritanın 5 RAAS + 1 Invasion ekranında olma ihtimali yaklaşık olarak:

```
P(on screen) = 1 - (1 - r / R) ^ 5        R = RAAS layers that pass the rules
```

`R`, kurallardan geçen RAAS layer'larının sayısıdır. Yani bir haritaya bir layer daha eklemek onu ekrana daha sık getirir. Popüler bir harita için ekrana daha sık gelmek neredeyse daha çok kazanmak demektir.

## Doğrulanmayanlar

- Oyunun ekrandaki layer'ları gerçekte nasıl çektiği. Model her layer'a eşit şans verir.
- `GameModeChoices` ekran başına sabit bir sayı mı, yoksa üst sınır mı. Model sabit sayı kullanır.
- `NightTime` ve `LayerVotingNight.cfg` bir sunucu şablonunda görüldü, vanilla sunucuda denenmedi. Gündüz / akşam pool'undaki `NightTime` değeri örnektir, sunucunun kendi yoğun saatlerine uydurulmalıdır.
- `LayerVotingLowPlayers.cfg` için anahtar (oyuncu sayısı eşiği) denenmedi.
- cfg değişikliği için yeniden başlatma şart mı, yoksa `AdminReloadServerConfig` yeter mi. Yeniden başlatacağını varsay.
- Hiçbir pool canlı sunucuda denenmedi.

## Kendin çalıştır

Python 3.10 ya da üstü, paket gerekmez.

```
python src/main.py
```

Bu komut `src/configs/pools/` içindeki bütün cfg'leri yeniden üretir, bütün simülasyonları çalıştırır, grafikleri `design/charts/`, sayıları `src/configs/results.json` içine yazar ve README tablolarını doldurur. Pool'lar [`src/core/pools.py`](../../src/core/pools.py), model [`src/core/model.py`](../../src/core/model.py) içinde tanımlıdır.
