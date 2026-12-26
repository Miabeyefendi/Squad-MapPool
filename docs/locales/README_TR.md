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
| `All-Maps-Best.zip` | `80a081a9ef38b5e34709f97ac53fe3c800dd051b8d40980ceb7437179e0aec7f` |
| `All-Pools.zip` | `9eb5b8881442be141f60975040c708d8627de92e896b17ad2a8d052d2c407158` |
| `Big-Maps.zip` | `9ce5b5bd87b3bedd64d2cdc13c9ffcac3b885d9fca11fe7c6489aa2cdeebe457` |
| `Biome-Balanced.zip` | `c86256b40411a56c145e7ee44d346b1770f59f3597a3eb562c0c07482d6d135d` |
| `Default-All-Layers.zip` | `2753a341f4b83df32534cb5af27d1e283d6447888e80ba297dc74cac522a6b3d` |
| `Keşif.zip` | `c7f32aece862e7bca6b9b5e1de69ee112211f941fb7260ea0568fed3a9ecbe23` |
| `Favorites-2-Weeks.zip` | `a5ca029b918ef8e57bea368ba48c773d79277c32d8f0d0cd342066d15b3e4fca` |
| `Favorites-3-Weeks.zip` | `010fd5fb694d1df35986122ba56752dcb8d28ced2e790218439964e3412278d6` |
| `Favorites-4-Weeks.zip` | `6cf1b32ebe6ebbe9e979db9e2eff5ef1aa480c4c1f90a67b43c0811285c09510` |
| `Favorites-5-Weeks.zip` | `488fed2ad9a6e450e14830f28401b420956d610a9f67ca50d4fd9b821ddf3cec` |
| `Favorites-6-Weeks.zip` | `89e0ee5ccd8ed9b762da99e5c50726068ca34e5ac1828970e61a45f827cd160a` |
| `Favorites-7-Weeks.zip` | `8992687eaf481f48fb865d566efca43129c7526551690a0793931552c7ea6a4f` |
| `Low-Variety-2-Weeks.zip` | `111bf437286d1baf419d5463c52fcafd0748c655d0de48839ec12617bb695ae5` |
| `Low-Variety-3-Weeks.zip` | `1a57262bbc154135d8a31eb1209124be4ea76e001719e3b27c88e7bfac73e7b3` |
| `Low-Variety-4-Weeks.zip` | `848dc7caff9fb35e5743e3ff28f94a8a0c8ea998c91ea803680cce45f21d13d8` |
| `Low-Variety-5-Weeks.zip` | `4ebbd2e51db4e46a618ff79f4d749c4a299c0eb79f99c032825dcdccd5490eb3` |
| `Low-Variety-6-Weeks.zip` | `d39edf427f52af9682fd48a2d63291c1919c9c0d9e5723f19ec007717004c6a6` |
| `Low-Variety-7-Weeks.zip` | `be74dd36a28e829222b89607ec5cf67c956da324fa37155a36f7721bbfda1fd0` |
| `Medium-Maps.zip` | `d0e6c5b579d780e7850a45910cc973aad4d9c30a82d51d771a9418a2e748981b` |
| `Only-Invasion.zip` | `cfacfa3a9997871320ea98b16960d8007a780898ee137ea499e87afa1f9d9ec9` |
| `Only-RAAS.zip` | `ffe6cacb614ffd38a907f1318041e2b697d6652e730548c96ba7d8d977d12437` |
| `Recommended-Day-Evening.zip` | `aaa1af503f114a9409959db7699a34815bf2dd861ad1dbc2de758fff0da6b988` |
| `Rising-Maps.zip` | `0d67491f8793bfa0da45b717ba278ee003b5af0ddf6d6bb1604d3ca33896af0f` |
| `Seed-Low-Players.zip` | `6d06727e99e2aa42dc77282c5c68d7cc411dbc730e285e3eaf16723cac915a1c` |
| `Small-Maps.zip` | `1cbcf6aca2d3ae0f4d43ada84cccf83d0f25c241ee9cc4341255a6bf717565e5` |
| `Variety-2-Weeks.zip` | `d85072304a73165bbb68cc840962e97b1e58f77025263d7f849caec1a103f7bd` |
| `Variety-3-Weeks.zip` | `ee958e43ab7db903b857f78fd0976940fd6a30014ad95ec950497f30f0a6af81` |
| `Variety-4-Weeks.zip` | `67414d4e1e3ee7f29ffde82165b9ef4e3ec6995041b507343cc341d05b676c59` |
| `Variety-5-Weeks.zip` | `770828abdfc7d4323b2bd75e883aa26ba12ca7a6daaa8bc0ca876b14ac22119c` |
| `Variety-6-Weeks.zip` | `b9b80aaa102c48675ba2addf5b3f58e9515b035372244b21c305b36ff0593a7b` |
| `Variety-7-Weeks.zip` | `68afb4b3eb0606f4ebe44aab81c808ff3c819d23d6b058b1895dbcf201c88db3` |
| `Weekly-4-Weeks.zip` | `c3e084749c52489ed22702191e6c0bd0e9ab891e046d224486b094634d28fc57` |
| `Weekly-5-Weeks.zip` | `84c672932e85f61884594654c61bceefd99fad9927e13b515f16a9be60f27c0c` |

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
Modelin kontrolü: "bugün" pool'unda büyük 3 payı %28, ilk 5 payı %49 çıkıyor. 2026-12-11 ile 2026-12-25 arasında gerçek sunucularda %29 ve %46 (24 harita içinde).

| Pool | Layer | Oylama | Büyük 3 payı | Sonraki raundda büyük 3 | 3 raund içinde büyük 3 | Harita / gün | Harita / hafta | RAAS | Gevşetilen kural |
|---|---|---|---|---|---|---|---|---|---|
| [Bugün (varsayılan oylama sunucusunun modeli)](../../src/configs/pools/00-today) | 79 | 4R+2I, atlama 1 | %28 | %21 | %63 | 8,4 | 16,7 | %78 | %0 |
| [Haftalık plan, 4 hafta](../../src/configs/pools/01-weekly-plan-4w) | 40-42 | 5R+1I, atlama 8 | %7 | %0 | %1 | 10,9 | 18,7 | %83 | %0 |
| [Haftalık plan, 5 hafta](../../src/configs/pools/02-weekly-plan-5w) | 40 | 5R+1I, atlama 8 | %6 | %0 | %1 | 10,9 | 18,6 | %83 | %0 |
| [Gündüz / akşam pool'u](../../src/configs/pools/03-day-night) | 42-44 | 5R+1I, atlama 3, biyom | %17 | %5 | %34 | 9,6 | 19,4 | %84 | %2 |
| [Bütün haritalar, en iyi sürüm](../../src/configs/pools/04-all-best) | 46 | 5R+1I, atlama 3, biyom | %33 | %25 | %65 | 9,1 | 18,5 | %89 | %0 |
| [Yalnız RAAS, en iyi sürüm](../../src/configs/pools/05-raas-best) | 24 | 6R+0I, atlama 3, biyom | %33 | %26 | %65 | 9,1 | 18,6 | %100 | %0 |
| [Yalnız Invasion, en iyi sürüm](../../src/configs/pools/06-invasion-best) | 22 | 0R+6I, atlama 3, biyom | %34 | %26 | %67 | 8,9 | 17,3 | %0 | %0 |
| [Büyük ve çok büyük haritalar](../../src/configs/pools/07-size-large) | 33 | 5R+1I, atlama 3, biyom | %0 | %0 | %0 | 8,2 | 12,9 | %87 | %51 |
| [Orta boy haritalar](../../src/configs/pools/08-size-medium) | 15 | 3R+1I, atlama 1 | %73 | %66 | %100 | 4,2 | 4,9 | %81 | %10 |
| [Küçük haritalar](../../src/configs/pools/09-size-small) | 9 | 3R+1I, atlama 1 | %0 | %0 | %0 | 4,8 | 5,0 | %84 | %5 |
| [Çeşitlilik döngüsü, 2 hafta](../../src/configs/pools/10-cycle-variety-2w) | 36 | 5R+1I, atlama 3, biyom | %20 | %1 | %37 | 8,2 | 15,5 | %82 | %6 |
| [Çeşitlilik döngüsü, 3 hafta](../../src/configs/pools/10-cycle-variety-3w) | 31-34 | 5R+1I, atlama 3, biyom | %16 | %0 | %2 | 8,0 | 15,0 | %81 | %11 |
| [Çeşitlilik döngüsü, 4 hafta](../../src/configs/pools/10-cycle-variety-4w) | 28-32 | 5R+1I, atlama 3, biyom | %14 | %0 | %1 | 7,9 | 14,8 | %82 | %14 |
| [Çeşitlilik döngüsü, 5 hafta](../../src/configs/pools/10-cycle-variety-5w) | 28-29 | 5R+1I, atlama 3, biyom | %11 | %0 | %1 | 8,0 | 14,7 | %82 | %26 |
| [Çeşitlilik döngüsü, 6 hafta](../../src/configs/pools/10-cycle-variety-6w) | 26-29 | 5R+1I, atlama 3, biyom | %10 | %0 | %2 | 8,1 | 14,6 | %83 | %28 |
| [Çeşitlilik döngüsü, 7 hafta](../../src/configs/pools/10-cycle-variety-7w) | 26-30 | 5R+1I, atlama 3, biyom | %9 | %0 | %2 | 8,1 | 14,5 | %82 | %33 |
| [Favoriler döngüsü, 2 hafta](../../src/configs/pools/11-cycle-favorites-2w) | 34-38 | 5R+1I, atlama 3, biyom | %35 | %26 | %67 | 8,6 | 14,3 | %86 | %6 |
| [Favoriler döngüsü, 3 hafta](../../src/configs/pools/11-cycle-favorites-3w) | 30-35 | 5R+1I, atlama 3, biyom | %36 | %26 | %68 | 8,4 | 12,9 | %87 | %24 |
| [Favoriler döngüsü, 4 hafta](../../src/configs/pools/11-cycle-favorites-4w) | 29-32 | 5R+1I, atlama 3, biyom | %36 | %26 | %70 | 8,5 | 12,3 | %88 | %35 |
| [Favoriler döngüsü, 5 hafta](../../src/configs/pools/11-cycle-favorites-5w) | 27-30 | 5R+1I, atlama 3, biyom | %36 | %27 | %69 | 8,4 | 11,9 | %88 | %52 |
| [Favoriler döngüsü, 6 hafta](../../src/configs/pools/11-cycle-favorites-6w) | 26-30 | 5R+1I, atlama 3, biyom | %35 | %25 | %69 | 8,4 | 11,5 | %88 | %57 |
| [Favoriler döngüsü, 7 hafta](../../src/configs/pools/11-cycle-favorites-7w) | 26-28 | 5R+1I, atlama 3, biyom | %35 | %26 | %69 | 8,4 | 11,4 | %89 | %60 |
| [Düşük çeşitlilik döngüsü, 2 hafta](../../src/configs/pools/12-cycle-low-variety-2w) | 18-20 | 5R+1I, atlama 3, biyom | %49 | %45 | %87 | 6,6 | 8,0 | %90 | %99 |
| [Düşük çeşitlilik döngüsü, 3 hafta](../../src/configs/pools/12-cycle-low-variety-3w) | 15-20 | 5R+1I, atlama 3, biyom | %58 | %57 | %92 | 6,3 | 8,0 | %86 | %99 |
| [Düşük çeşitlilik döngüsü, 4 hafta](../../src/configs/pools/12-cycle-low-variety-4w) | 12-20 | 5R+1I, atlama 3, biyom | %65 | %66 | %95 | 5,8 | 7,9 | %82 | %99 |
| [Düşük çeşitlilik döngüsü, 5 hafta](../../src/configs/pools/12-cycle-low-variety-5w) | 12-20 | 5R+1I, atlama 3, biyom | %61 | %62 | %93 | 6,0 | 7,8 | %83 | %99 |
| [Düşük çeşitlilik döngüsü, 6 hafta](../../src/configs/pools/12-cycle-low-variety-6w) | 12-21 | 5R+1I, atlama 3, biyom | %59 | %59 | %93 | 6,1 | 7,9 | %85 | %99 |
| [Düşük çeşitlilik döngüsü, 7 hafta](../../src/configs/pools/12-cycle-low-variety-7w) | 12-21 | 5R+1I, atlama 3, biyom | %61 | %61 | %94 | 6,0 | 7,9 | %84 | %99 |
| [Seed pool'u (az oyuncu)](../../src/configs/pools/13-seed-low-players) | 7 | 4R+0I, atlama 2 | %0 | %0 | %0 | 6,3 | 7,0 | %100 | %0 |
| [Biyom dengeli](../../src/configs/pools/14-biome-balanced) | 41 | 5R+1I, atlama 3, biyom | %35 | %25 | %68 | 8,9 | 17,6 | %92 | %22 |
| [Yükselen ve yenilenen haritalar](../../src/configs/pools/15-rising) | 48 | 5R+1I, atlama 3, biyom | %28 | %19 | %54 | 9,0 | 17,7 | %86 | %12 |
| [Keşif](../../src/configs/pools/16-discovery) | 42 | 5R+1I, atlama 3, biyom | %33 | %25 | %64 | 9,2 | 19,0 | %98 | %0 |

- **Bugün (varsayılan oylama sunucusunun modeli)** (`00-today`): Bütün RAAS ve Invasion layer'ları, 4 RAAS + 2 Invasion, MapSkipRounds=1, biyom kuralı yok. Her grafikte karşılaştırma tabanı olarak kullanılır.
- **Haftalık plan, 4 hafta** (`01-weekly-plan-4w`): Haftada bir büyük harita (Gorodok ve Yehorivka 4. haftayı paylaşır). Diğer bütün haritalar her hafta var.
- **Haftalık plan, 5 hafta** (`02-weekly-plan-5w`): 4 haftalık planla aynı, ama Gorodok ve Yehorivka'nın kendi haftaları var.
- **Gündüz / akşam pool'u** (`03-day-night`): Gündüz: Narva + Gorodok. Akşam: Mutaha + Fallujah + Yehorivka. Diğer haritalar aynı. VoteConfig.cfg içindeki NightTime ayarını kullanır.
- **Bütün haritalar, en iyi sürüm** (`04-all-best`): Her harita bir kez: en çok oynanan RAAS ve en çok oynanan Invasion layer'ı.
- **Yalnız RAAS, en iyi sürüm** (`05-raas-best`): Her haritanın en çok oynanan RAAS layer'ı. Invasion yok.
- **Yalnız Invasion, en iyi sürüm** (`06-invasion-best`): Invasion'ı olan her haritanın en çok oynanan Invasion layer'ı.
- **Büyük ve çok büyük haritalar** (`07-size-large`): 4 km ve üstü haritalar: Gorodok, BlackCoast, AlBasrah, Manicouagan, GooseBay, Harju, Tallil, Chora, Kohat, Sanxian, Kamdesh, Lashkar, Yehorivka, Skorpo.
- **Orta boy haritalar** (`08-size-medium`): Yalnız Narva, Mutaha, Fallujah, OskilRiver, Anvil. 4 seçenek.
- **Küçük haritalar** (`09-size-small`): Yalnız Kokan, Mestia, Sumari, FoolsRoad, Logar. 4 seçenek.
- **Seed pool'u (az oyuncu)** (`13-seed-low-players`): LayerVotingLowPlayers.cfg için küçük ve hızlı RAAS haritaları. Sunucu dolarken kullanılır.
- **Biyom dengeli** (`14-biome-balanced`): Orman haritalarına 1 layer, çöl haritalarına bütün RAAS'lar + en iyi Invasion, Goose Bay'e (kar) bütün layer'ları verilir. Çöl ve orman yarı yarıya yaklaşır.
- **Yükselen ve yenilenen haritalar** (`15-rising`): Büyük 3 dışında yeni ya da son 3 ayda yükselen haritalar (Gorodok, Yehorivka, OskilRiver, BlackCoast, AlBasrah, Manicouagan, Kohat), bütün RAAS ve Invasion layer'larıyla. Diğer haritalar yalnız en iyi RAAS'larıyla.
- **Keşif** (`16-discovery`): Haritaların az oynanan yarısı bütün layer'larıyla. Popüler yarı yalnız birer RAAS layer'ıyla, yani yine de çıkıyorlar.
<!-- END:pools -->

### 2 haftadan 7 haftaya haftalık döngüler

<p>
<img src="../../design/charts/cycle-top3.svg" width="49%" alt="Döngü uzunluğuna göre büyük 3 payı">
<img src="../../design/charts/cycle-repeat.svg" width="49%" alt="Döngü uzunluğuna göre büyük 3 tekrarı">
<img src="../../design/charts/cycle-maps-week.svg" width="49%" alt="Döngü uzunluğuna göre haftalık harita sayısı">
</p>

- **Çeşitlilik döngüsü**: en çok oynanan 10 harita haftalara dağıtılır. Büyük 3'ten iki harita ancak döngü 2 haftaysa aynı haftaya düşer. 3 haftadan sonra büyük 3 tekrarı neredeyse biter.
- **Favoriler döngüsü**: en çok oynanan 10 harita her hafta kalır, yalnız küçük haritalar döner. Büyük 3 payı düşmez, artar. Küçük haritaları döndürmek işe yaramıyor.
- **Düşük çeşitlilik döngüsü**: haftada 8 harita, büyük 3 hep içinde. Pool fazla küçülünce olan budur: büyük 3 bütün raundların yarısından fazlasını alır.

### Modelin gösterdikleri

- Büyük 3'ün payı ancak **aynı oylama ekranında olmadıklarında** düşer. Biri ekranda olduğu sürece çoğu zaman kazanır. Bu yüzden küçük harita ya da küçük haritalara layer eklemek (Keşif, Biyom dengeli) çok az şey değiştirir.
- "Narva, Mutaha, Narva, Mutaha" düzenini bozan tek şey, büyük haritaları zamana yaymaktır (haftalık planlar, gündüz / akşam).
- `MapBiomeSkipRounds=1` ayarının bir yan etkisi var: Goose Bay tek kar haritası olduğu için her raunddan sonra çıkabilir ve daha çok oynanır. Gündüz / akşam pool'unda en çok oynanan harita olur (yaklaşık %12). Bu sorun olursa `MapBiomeSkipRounds=0` ve daha yüksek bir `MapSkipRounds` kullan.
- Yalnız 5 haritayla (orta ve küçük boy pool'lar) ekranda 4 seçenek olur ve neredeyse her harita durmadan geri gelir. Bu pool'lar ancak seed ya da etkinlik pool'u olarak anlamlıdır.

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

**Yeni harita:** OskilRiver, 6,3 km, orman. Orta boy sayılır: 5 bayrağı var ve haritanın yaklaşık yarısı boş. 2026-12-11 ile 2026-12-25 arasında 316 maç, toplam 3.367 (%9,4). Layer'lar: RAAS v2 (81), RAAS v1 (70), Invasion v2 (59), Invasion v1 (49).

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
2. Yeniden çekme: ekranda ilk 5 haritadan hiçbiri ve Oskil River yoksa oyuncular %60 ihtimalle yeniden çeker. Bir kez yeni ekran gelir.
3. Oyuncular oy verir. Bir layer şu olasılıkla kazanır:

   ```
   P(win) = w(layer) / sum of w on the screen
   w(layer) = share(map) ^ 1.4        (x 0.5 for Invasion)
   ```

   `share`, haritanın B dönemindeki maç payıdır. Oskil River B döneminden sonra çıktı, onun payı 2026-12-11 ile 2026-12-25 arasından alındı. 1,4 üssü ve 0,5 çarpanı, "bugün" pool'u gerçek büyük 3 ve ilk 5 payını versin diye ayarlandı (sonuç tablosunun üstündeki kontrol satırına bak).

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
