# Squad Map Pool

**English** · [Türkçe](./docs/locales/README_TR.md) · [Español](./docs/locales/README_ES.md) · [简体中文](./docs/locales/README_ZH.md) · [Русский](./docs/locales/README_RU.md)

Vote pool configs for Squad servers, and a simulation of each one.

On most vanilla servers Narva, Mutaha and Fallujah are about a third of all rounds. When one of them is played, one of the other two is very often back within the next 3 rounds. The pools here try to spread these maps out without taking them away, and use only the server's own cfg files. No plugin is needed.

![30 rounds in a row](design/charts/sequence.svg)

## Download

<!-- BEGIN:download -->
Every pool is a separate zip on the [release page](https://github.com/Miabeyefendi/Squad-MapPool/releases/latest). Not sure which one? Take **Recommended-Day-Evening.zip**. Each zip has the cfg files, the VoteConfig lines and a `HOW-TO-INSTALL.txt`.

The zips only hold text files (cfg and txt). They are made by `python src/main.py`, which writes them to `releases/` with a fixed date and file order, so you can build them yourself and compare the SHA-256.

<details><summary>SHA-256 of every zip</summary>

| File | SHA-256 |
|---|---|
| `All-Maps-Best.zip` | `80a081a9ef38b5e34709f97ac53fe3c800dd051b8d40980ceb7437179e0aec7f` |
| `All-Pools.zip` | `9eb5b8881442be141f60975040c708d8627de92e896b17ad2a8d052d2c407158` |
| `Big-Maps.zip` | `9ce5b5bd87b3bedd64d2cdc13c9ffcac3b885d9fca11fe7c6489aa2cdeebe457` |
| `Biome-Balanced.zip` | `c86256b40411a56c145e7ee44d346b1770f59f3597a3eb562c0c07482d6d135d` |
| `Default-All-Layers.zip` | `2753a341f4b83df32534cb5af27d1e283d6447888e80ba297dc74cac522a6b3d` |
| `Discovery.zip` | `c7f32aece862e7bca6b9b5e1de69ee112211f941fb7260ea0568fed3a9ecbe23` |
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

## How to use a pool

1. `Server.cfg` needs `MapRotationMode=LayerList_Vote` and `UseVoteLayer=true`.
2. Copy the `LayerVoting*.cfg` files of a pool (from its zip, or from [`src/configs/pools/`](src/configs/pools)) to `ServerConfig/`.
3. Merge the keys from the pool's `VoteConfig.cfg` into `ServerConfig/VoteConfig.cfg`. Keys that are not listed stay as they are.
4. Restart the server. Weekly pools: copy the next week's file at the weekly restart.

Every pool keeps the reroll (`CanRegenerateLayerList=true`) and has no AAS layers.

## Results

![Pools compared](design/charts/pool-compare.svg)

**Big 3** means Narva, Mutaha and Fallujah. **Big 3 in 3 rounds**: after a big 3 round, how often another big 3 map comes back within the next 3 rounds. **Rules relaxed**: how often the vote screen could not be filled with the MapSkip and biome rules, so the model had to ignore a rule for one slot.

<!-- BEGIN:pools -->
Check of the model: the "today" pool gives a big 3 share of 28% and a top 5 share of 49%. Real servers from 2026-12-11 to 2026-12-25: 29% and 46% (of the 24 maps).

| Pool | Layers | Vote | Big 3 share | Big 3 next round | Big 3 in 3 rounds | Maps / day | Maps / week | RAAS | Rules relaxed |
|---|---|---|---|---|---|---|---|---|---|
| [Today (model of a default vote server)](src/configs/pools/00-today) | 79 | 4R+2I, skip 1 | 28% | 21% | 63% | 8.4 | 16.7 | 78% | 0% |
| [Weekly plan, 4 weeks](src/configs/pools/01-weekly-plan-4w) | 40-42 | 5R+1I, skip 8 | 7% | 0% | 1% | 10.9 | 18.7 | 83% | 0% |
| [Weekly plan, 5 weeks](src/configs/pools/02-weekly-plan-5w) | 40 | 5R+1I, skip 8 | 6% | 0% | 1% | 10.9 | 18.6 | 83% | 0% |
| [Day / evening pool](src/configs/pools/03-day-night) | 42-44 | 5R+1I, skip 3, biome | 17% | 5% | 34% | 9.6 | 19.4 | 84% | 2% |
| [All maps, best version](src/configs/pools/04-all-best) | 46 | 5R+1I, skip 3, biome | 33% | 25% | 65% | 9.1 | 18.5 | 89% | 0% |
| [RAAS only, best version](src/configs/pools/05-raas-best) | 24 | 6R+0I, skip 3, biome | 33% | 26% | 65% | 9.1 | 18.6 | 100% | 0% |
| [Invasion only, best version](src/configs/pools/06-invasion-best) | 22 | 0R+6I, skip 3, biome | 34% | 26% | 67% | 8.9 | 17.3 | 0% | 0% |
| [Large and massive maps](src/configs/pools/07-size-large) | 33 | 5R+1I, skip 3, biome | 0% | 0% | 0% | 8.2 | 12.9 | 87% | 51% |
| [Medium maps](src/configs/pools/08-size-medium) | 15 | 3R+1I, skip 1 | 73% | 66% | 100% | 4.2 | 4.9 | 81% | 10% |
| [Small maps](src/configs/pools/09-size-small) | 9 | 3R+1I, skip 1 | 0% | 0% | 0% | 4.8 | 5.0 | 84% | 5% |
| [Variety cycle, 2 weeks](src/configs/pools/10-cycle-variety-2w) | 36 | 5R+1I, skip 3, biome | 20% | 1% | 37% | 8.2 | 15.5 | 82% | 6% |
| [Variety cycle, 3 weeks](src/configs/pools/10-cycle-variety-3w) | 31-34 | 5R+1I, skip 3, biome | 16% | 0% | 2% | 8.0 | 15.0 | 81% | 11% |
| [Variety cycle, 4 weeks](src/configs/pools/10-cycle-variety-4w) | 28-32 | 5R+1I, skip 3, biome | 14% | 0% | 1% | 7.9 | 14.8 | 82% | 14% |
| [Variety cycle, 5 weeks](src/configs/pools/10-cycle-variety-5w) | 28-29 | 5R+1I, skip 3, biome | 11% | 0% | 1% | 8.0 | 14.7 | 82% | 26% |
| [Variety cycle, 6 weeks](src/configs/pools/10-cycle-variety-6w) | 26-29 | 5R+1I, skip 3, biome | 10% | 0% | 2% | 8.1 | 14.6 | 83% | 28% |
| [Variety cycle, 7 weeks](src/configs/pools/10-cycle-variety-7w) | 26-30 | 5R+1I, skip 3, biome | 9% | 0% | 2% | 8.1 | 14.5 | 82% | 33% |
| [Favorites cycle, 2 weeks](src/configs/pools/11-cycle-favorites-2w) | 34-38 | 5R+1I, skip 3, biome | 35% | 26% | 67% | 8.6 | 14.3 | 86% | 6% |
| [Favorites cycle, 3 weeks](src/configs/pools/11-cycle-favorites-3w) | 30-35 | 5R+1I, skip 3, biome | 36% | 26% | 68% | 8.4 | 12.9 | 87% | 24% |
| [Favorites cycle, 4 weeks](src/configs/pools/11-cycle-favorites-4w) | 29-32 | 5R+1I, skip 3, biome | 36% | 26% | 70% | 8.5 | 12.3 | 88% | 35% |
| [Favorites cycle, 5 weeks](src/configs/pools/11-cycle-favorites-5w) | 27-30 | 5R+1I, skip 3, biome | 36% | 27% | 69% | 8.4 | 11.9 | 88% | 52% |
| [Favorites cycle, 6 weeks](src/configs/pools/11-cycle-favorites-6w) | 26-30 | 5R+1I, skip 3, biome | 35% | 25% | 69% | 8.4 | 11.5 | 88% | 57% |
| [Favorites cycle, 7 weeks](src/configs/pools/11-cycle-favorites-7w) | 26-28 | 5R+1I, skip 3, biome | 35% | 26% | 69% | 8.4 | 11.4 | 89% | 60% |
| [Low variety cycle, 2 weeks](src/configs/pools/12-cycle-low-variety-2w) | 18-20 | 5R+1I, skip 3, biome | 49% | 45% | 87% | 6.6 | 8.0 | 90% | 99% |
| [Low variety cycle, 3 weeks](src/configs/pools/12-cycle-low-variety-3w) | 15-20 | 5R+1I, skip 3, biome | 58% | 57% | 92% | 6.3 | 8.0 | 86% | 99% |
| [Low variety cycle, 4 weeks](src/configs/pools/12-cycle-low-variety-4w) | 12-20 | 5R+1I, skip 3, biome | 65% | 66% | 95% | 5.8 | 7.9 | 82% | 99% |
| [Low variety cycle, 5 weeks](src/configs/pools/12-cycle-low-variety-5w) | 12-20 | 5R+1I, skip 3, biome | 61% | 62% | 93% | 6.0 | 7.8 | 83% | 99% |
| [Low variety cycle, 6 weeks](src/configs/pools/12-cycle-low-variety-6w) | 12-21 | 5R+1I, skip 3, biome | 59% | 59% | 93% | 6.1 | 7.9 | 85% | 99% |
| [Low variety cycle, 7 weeks](src/configs/pools/12-cycle-low-variety-7w) | 12-21 | 5R+1I, skip 3, biome | 61% | 61% | 94% | 6.0 | 7.9 | 84% | 99% |
| [Seed pool (low player count)](src/configs/pools/13-seed-low-players) | 7 | 4R+0I, skip 2 | 0% | 0% | 0% | 6.3 | 7.0 | 100% | 0% |
| [Biome balanced](src/configs/pools/14-biome-balanced) | 41 | 5R+1I, skip 3, biome | 35% | 25% | 68% | 8.9 | 17.6 | 92% | 22% |
| [Rising and reworked maps](src/configs/pools/15-rising) | 48 | 5R+1I, skip 3, biome | 28% | 19% | 54% | 9.0 | 17.7 | 86% | 12% |
| [Discovery](src/configs/pools/16-discovery) | 42 | 5R+1I, skip 3, biome | 33% | 25% | 64% | 9.2 | 19.0 | 98% | 0% |

- **Today (model of a default vote server)** (`00-today`): All RAAS and Invasion layers, 4 RAAS + 2 Invasion, MapSkipRounds=1, no biome rule. Used as the baseline in every chart.
- **Weekly plan, 4 weeks** (`01-weekly-plan-4w`): One big map per week (Gorodok and Yehorivka share week 4). All other maps every week.
- **Weekly plan, 5 weeks** (`02-weekly-plan-5w`): Same as the 4 week plan, but Gorodok and Yehorivka get their own week.
- **Day / evening pool** (`03-day-night`): Day: Narva + Gorodok. Evening: Mutaha + Fallujah + Yehorivka. Same other maps. Uses NightTime in VoteConfig.cfg.
- **All maps, best version** (`04-all-best`): Every map once: its most played RAAS and its most played Invasion layer.
- **RAAS only, best version** (`05-raas-best`): Most played RAAS layer of every map. No Invasion.
- **Invasion only, best version** (`06-invasion-best`): Most played Invasion layer of every map that has Invasion.
- **Large and massive maps** (`07-size-large`): Maps of 4 km and more: Gorodok, BlackCoast, AlBasrah, Manicouagan, GooseBay, Harju, Tallil, Chora, Kohat, Sanxian, Kamdesh, Lashkar, Yehorivka, Skorpo.
- **Medium maps** (`08-size-medium`): Only Narva, Mutaha, Fallujah, OskilRiver, Anvil. 4 options.
- **Small maps** (`09-size-small`): Only Kokan, Mestia, Sumari, FoolsRoad, Logar. 4 options.
- **Seed pool (low player count)** (`13-seed-low-players`): Small and fast RAAS maps for LayerVotingLowPlayers.cfg, used while the server fills up.
- **Biome balanced** (`14-biome-balanced`): Forest maps get 1 layer, desert maps get all RAAS + best Invasion, Goose Bay (snow) gets all its layers. Desert and forest end up close to half and half.
- **Rising and reworked maps** (`15-rising`): Maps outside the big 3 that are new or grew in the last 3 months (Gorodok, Yehorivka, OskilRiver, BlackCoast, AlBasrah, Manicouagan, Kohat) with all their RAAS and Invasion layers. Other maps with only their best RAAS.
- **Discovery** (`16-discovery`): The less played half of the maps with all their layers. The popular half with only one RAAS layer each, so they still show up.
<!-- END:pools -->

### Weekly cycles from 2 to 7 weeks

<p>
<img src="design/charts/cycle-top3.svg" width="49%" alt="Cycle length vs big 3 share">
<img src="design/charts/cycle-repeat.svg" width="49%" alt="Cycle length vs big 3 repeat">
<img src="design/charts/cycle-maps-week.svg" width="49%" alt="Cycle length vs maps per week">
</p>

- **Variety cycle**: the 10 most played maps are dealt to the weeks, so two big 3 maps are only in the same week when there are 2 weeks. From 3 weeks on the big 3 repeat is almost gone.
- **Favorites cycle**: the 10 most played maps stay in every week and only the smaller maps rotate. The big 3 share goes up, not down. Rotating the small maps does not help.
- **Low variety cycle**: 8 maps per week with the big 3 always in. This is what happens when a pool gets too small: the big 3 take more than half of all rounds.

### What the model shows

- The share of the big 3 only goes down when they are **not on the same vote screen**. As long as one of them is on the screen it wins most of the time, so adding more small maps or more layers of small maps (Discovery, Biome balanced) changes very little.
- Splitting the big maps over time (weekly plans, day / evening) is the only thing that breaks the "Narva, Mutaha, Narva, Mutaha" pattern.
- `MapBiomeSkipRounds=1` has a side effect: Goose Bay is the only snow map, so it is allowed after every round and gets played more. In the day / evening pool it becomes the most played map (about 12%). If this is a problem, use `MapBiomeSkipRounds=0` and a higher `MapSkipRounds`.
- With only 5 maps (medium and small size pools) the screen has 4 options, and almost every map comes back all the time. These pools only make sense as a seed or event pool.

## Data

![Map share](design/charts/map-share.svg)

![Most played layers](design/charts/top-layers.svg)

<!-- BEGIN:data -->
Source: MySquadStats API, vanilla servers. Window A: 2026-05-21 to 2026-08-20 (36,703 matches). Window B: 2026-08-21 to 2026-11-20 (24,146 matches). The API allows 92 days per request.

**Game modes**

| Mode | Matches A | Matches B | Share B |
|---|---|---|---|
| RAAS | 24,997 | 16,366 | 67.8% |
| Invasion | 6,064 | 4,215 | 17.5% |
| AAS | 5,062 | 3,215 | 13.3% |
| TC | 342 | 167 | 0.7% |
| Skirmish | 162 | 159 | 0.7% |
| Insurgency | 41 | 13 | 0.1% |
| Destruction | 35 | 11 | 0.0% |

**Maps** (share of matches on the 23 vanilla maps, change = share B against share A)

| # | Map | Matches B | Share B | Change | Size | Biome |
|---|---|---|---|---|---|---|
| 1 | Narva | 2,767 | 11.5% | +3% | 2.8 km (medium) | Forest |
| 2 | Mutaha | 2,577 | 10.7% | +6% | 2.8 km (medium) | Desert |
| 3 | Fallujah | 2,267 | 9.4% | -1% | 3.0 km (medium) | Desert |
| 4 | Gorodok | 2,202 | 9.1% | +6% | 4.1 km (large) | Forest |
| 5 | Yehorivka | 2,148 | 8.9% | +3% | 6.3 km (massive) | Forest |
| 6 | BlackCoast | 1,605 | 6.7% | +10% | 4.6 km (large) | Forest |
| 7 | AlBasrah | 1,599 | 6.6% | +10% | 4.0 km (large) | Desert |
| 8 | Manicouagan | 1,597 | 6.6% | +2% | 4.0 km (large) | Forest |
| 9 | GooseBay | 1,336 | 5.5% | -9% | 4.0 km (large) | Snow |
| 10 | Harju | 967 | 4.0% | -5% | 4.0 km (large) | Forest |
| 11 | Tallil | 878 | 3.6% | -5% | 4.7 km (large) | Desert |
| 12 | Skorpo | 712 | 3.0% | -9% | 6.9 km (massive) | Forest |
| 13 | Chora | 446 | 1.9% | -13% | 4.1 km (large) | Desert |
| 14 | Kohat | 410 | 1.7% | +2% | 4.6 km (large) | Desert |
| 15 | Anvil | 406 | 1.7% | -1% | 3.1 km (medium) | Desert |
| 16 | Kokan | 368 | 1.5% | -11% | 2.5 km (small) | Desert |
| 17 | Sanxian | 364 | 1.5% | -14% | 4.6 km (large) | Forest |
| 18 | Mestia | 306 | 1.3% | -14% | 2.4 km (small) | Forest |
| 19 | Sumari | 274 | 1.1% | -8% | 1.3 km (small) | Desert |
| 20 | Kamdesh | 232 | 1.0% | -15% | 4.0 km (large) | Forest |
| 21 | FoolsRoad | 218 | 0.9% | -29% | 1.8 km (small) | Forest |
| 22 | Lashkar | 218 | 0.9% | -6% | 4.3 km (large) | Desert |
| 23 | Logar | 201 | 0.8% | -14% | 1.8 km (small) | Desert |

**New map:** OskilRiver, 6.3 km, Forest. Counted as medium: 5 flags, and about half of the map is empty. 2026-12-11 to 2026-12-25: 316 of 3,367 matches (9.4%). Layers: RAAS v2 (81), RAAS v1 (70), Invasion v2 (59), Invasion v1 (49).

**Layer versions per map** (matches in window B, most played first)

| Map | RAAS | Invasion | Best Invasion |
|---|---|---|---|
| Narva | RAAS v1 (1,525) | Invasion v2 (286), Invasion v1 (244) | Invasion v2 |
| Mutaha | RAAS v1 (1,023), RAAS v2 (822) | Invasion v1 (283) | Invasion v1 |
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
| Logar | RAAS v1 (156) | none | - |

**Rising:** AlBasrah (+10%), BlackCoast (+10%), Mutaha (+6%), Gorodok (+6%), Narva (+3%), Yehorivka (+3%).  
**Falling:** FoolsRoad (-29%), Kamdesh (-15%), Mestia (-14%), Sanxian (-14%), Logar (-14%), Chora (-13%), Kokan (-11%), Skorpo (-9%), GooseBay (-9%), Sumari (-8%), Lashkar (-6%), Tallil (-5%), Harju (-5%).
<!-- END:data -->

The raw numbers are in [`src/assets/mysquadstats.json`](src/assets/mysquadstats.json). Layer names, biomes and map sizes come from [SquadLayerList](https://github.com/fantinodavide/SquadLayerList) ([`src/assets/layers.json`](src/assets/layers.json)).

## How the model works

It is a model, not the game code. For every round:

1. Build a vote screen. Every slot has a fixed mode (`GameModeChoices`), and the layer is drawn with equal chance from the layers that pass the rules: map not on the screen yet (`UniqueMap`), map not played in the last `MapSkipRounds`, biome not played in the last `MapBiomeSkipRounds`. If nothing passes, the rules are relaxed in this order: biome, map skip, unique map.
2. Reroll: if no top 5 map and no Oskil River is on the screen, players reroll with a 60% chance. One new screen.
3. Players vote. A layer wins with

   ```
   P(win) = w(layer) / sum of w on the screen
   w(layer) = share(map) ^ 1.4        (x 0.5 for Invasion)
   ```

   `share` is the map's share of matches in window B. Oskil River came out after window B, so its share is taken from 2026-12-11 to 2026-12-25. The power 1.4 and the 0.5 were tuned so that the "today" pool gives the real big 3 and top 5 share (see the check line above the results table).

Each pool runs 25,200 rounds (300 weeks, 12 rounds a day). Day / evening switches pool every 6 rounds.

The chance that a map with `r` RAAS layers is on a 5 RAAS + 1 Invasion screen is about

```
P(on screen) = 1 - (1 - r / R) ^ 5        R = RAAS layers that pass the rules
```

so one more layer of a map gives it more screen time, and more screen time is almost the same as more wins for a popular map.

## Not verified

- How the game really draws layers for the screen. The model draws with equal chance per layer.
- Whether `GameModeChoices` is a fixed count per screen or an upper limit. The model uses a fixed count.
- `NightTime` and `LayerVotingNight.cfg` were seen in a server template, not tested on a vanilla server. The `NightTime` value in the day / evening pool is an example and has to match the server's own busy hours.
- The key for `LayerVotingLowPlayers.cfg` (player count threshold) was not tested.
- Whether a cfg change needs a restart or `AdminReloadServerConfig` is enough. Plan for a restart.
- No pool was tested on a live server.

## Run it yourself

Python 3.10 or newer, no packages.

```
python src/main.py
```

This rebuilds every cfg in `src/configs/pools/`, runs all simulations, writes the charts to `design/charts/` and the numbers to `src/configs/results.json`, and fills the tables in this README and its translations. The pools are defined in [`src/core/pools.py`](src/core/pools.py), the model is in [`src/core/model.py`](src/core/model.py).
