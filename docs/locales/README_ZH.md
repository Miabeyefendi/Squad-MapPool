# Squad Map Pool

[English](../../README.md) · [Türkçe](./README_TR.md) · [Español](./README_ES.md) · **简体中文** · [Русский](./README_RU.md)

适用于 Squad 服务器的投票图池配置，每个图池都附有模拟结果。

在大多数原版服务器上，Narva、Mutaha 和 Fallujah 约占全部对局的三分之一。其中一张打完后，另外两张之一往往会在接下来的 3 局内再次出现。这里的图池尝试在不移除这些地图的前提下把它们分散开，而且只使用服务器自带的 cfg 文件，不需要任何插件。

![连续 30 局](../../design/charts/sequence.svg)

## 下载

<!-- BEGIN:download -->
每个图池都是[发布页面](https://github.com/Miabeyefendi/Squad-MapPool/releases/latest)上的一个独立 zip。不确定选哪个？就用 **Recommended-Day-Evening.zip**。每个 zip 都包含 cfg 文件、VoteConfig 配置行和一份 `HOW-TO-INSTALL.txt`。

这些 zip 只包含文本文件（cfg 和 txt）。它们由 `python src/main.py` 生成，并以固定的日期和文件顺序写入 `releases/`，因此你可以自己构建并比对 SHA-256。

<details><summary>所有 zip 的 SHA-256</summary>

| 文件 | SHA-256 |
|---|---|
| `All-Maps-Best.zip` | `f24a00d7d4acb19762d52ec9642d37212d6d2fd2bf0fbae4a73997220126c7e2` |
| `All-Pools.zip` | `fde9b05b5b0a357c1f9e16766bb7f5bd368517c1cb416bcc76e178f60021da06` |
| `Big-Maps.zip` | `75fdcf6667cfe26a615cee4053703c1e04d41ea51ede6bffbb75cf041fec6d4b` |
| `Biome-Balanced.zip` | `aff37ccdc7e84a1c6fead212f03b044defc3d85db6e7c10320402f5a3a4cb848` |
| `Default-All-Layers.zip` | `0046ad9e3f81172cd269856b7bf0f6877f953d79c31aef61faf13a9064da5b1d` |
| `探索.zip` | `6f889dd282c57adfd295898148ace3967d9d6d66a96923c25b9ba32773d26b1a` |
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

## 如何使用图池

1. `Server.cfg` 中需要有 `MapRotationMode=LayerList_Vote` 和 `UseVoteLayer=true`。
2. 把图池的 `LayerVoting*.cfg` 文件（来自对应的 zip 或 [`src/configs/pools/`](../../src/configs/pools)）复制到 `ServerConfig/`。
3. 把图池 `VoteConfig.cfg` 中的键合并到 `ServerConfig/VoteConfig.cfg`。没有列出的键保持不变。
4. 重启服务器。使用每周图池时，在每周重启时复制下一周的文件。

所有图池都保留重新抽取选项的功能（reroll，`CanRegenerateLayerList=true`），并且都不含 AAS 图层（layer）。

## 结果

![图池对比](../../design/charts/pool-compare.svg)

**三大图**指 Narva、Mutaha 和 Fallujah。**3 局内又是三大图**：打完一局三大图后，另一张三大图在接下来 3 局内再次出现的频率。**放宽规则**：在 MapSkip 和地貌规则下无法填满投票界面的频率，此时模型不得不为某个选项忽略一条规则。

<!-- BEGIN:pools -->
模型校验：“现状”图池得出的三大图占比为 32%，前五地图占比为 55%。时段 B 的真实服务器分别为 32% 和 50%（按 23 张地图计算）。

| 图池 | 图层 | 投票 | 三大图占比 | 下一局又是三大图 | 3 局内又是三大图 | 地图 / 天 | 地图 / 周 | RAAS | 放宽规则 |
|---|---|---|---|---|---|---|---|---|---|
| [现状（默认投票服务器的模型）](../../src/configs/pools/00-today) | 75 | 4R+2I，跳过 1 | 32% | 24% | 68% | 8.2 | 16.1 | 78% | 0% |
| [每周计划，4 周](../../src/configs/pools/01-weekly-plan-4w) | 38-40 | 5R+1I，跳过 8 | 8% | 0% | 1% | 10.9 | 18.2 | 84% | 1% |
| [每周计划，5 周](../../src/configs/pools/02-weekly-plan-5w) | 38 | 5R+1I，跳过 8 | 6% | 0% | 2% | 10.9 | 18.1 | 84% | 1% |
| [白天 / 晚间图池](../../src/configs/pools/03-day-night) | 40-42 | 5R+1I，跳过 3，地貌 | 18% | 5% | 34% | 9.5 | 18.9 | 85% | 2% |
| [所有地图，最佳版本](../../src/configs/pools/04-all-best) | 44 | 5R+1I，跳过 3，地貌 | 35% | 29% | 68% | 8.9 | 17.6 | 89% | 0% |
| [仅 RAAS，最佳版本](../../src/configs/pools/05-raas-best) | 23 | 6R+0I，跳过 3，地貌 | 35% | 29% | 69% | 8.9 | 17.8 | 100% | 0% |
| [仅 Invasion，最佳版本](../../src/configs/pools/06-invasion-best) | 21 | 0R+6I，跳过 3，地貌 | 36% | 30% | 70% | 8.8 | 16.8 | 0% | 0% |
| [大型和超大型地图](../../src/configs/pools/07-size-large) | 33 | 5R+1I，跳过 3，地貌 | 0% | 0% | 0% | 8.2 | 12.9 | 87% | 51% |
| [中型地图](../../src/configs/pools/08-size-medium) | 11 | 3R+1I，跳过 1 | 97% | 97% | 100% | 3.3 | 3.9 | 80% | 100% |
| [小型地图](../../src/configs/pools/09-size-small) | 9 | 3R+1I，跳过 1 | 0% | 0% | 0% | 4.8 | 5.0 | 84% | 5% |
| [多样循环，2 周](../../src/configs/pools/10-cycle-variety-2w) | 34-36 | 5R+1I，跳过 3，地貌 | 18% | 1% | 30% | 8.3 | 15.6 | 82% | 9% |
| [多样循环，3 周](../../src/configs/pools/10-cycle-variety-3w) | 31-32 | 5R+1I，跳过 3，地貌 | 18% | 0% | 2% | 7.9 | 15.1 | 82% | 9% |
| [多样循环，4 周](../../src/configs/pools/10-cycle-variety-4w) | 28-32 | 5R+1I，跳过 3，地貌 | 13% | 0% | 1% | 8.0 | 14.9 | 82% | 26% |
| [多样循环，5 周](../../src/configs/pools/10-cycle-variety-5w) | 26-29 | 5R+1I，跳过 3，地貌 | 11% | 0% | 1% | 8.0 | 14.7 | 83% | 19% |
| [多样循环，6 周](../../src/configs/pools/10-cycle-variety-6w) | 26-30 | 5R+1I，跳过 3，地貌 | 10% | 0% | 2% | 8.1 | 14.6 | 83% | 34% |
| [多样循环，7 周](../../src/configs/pools/10-cycle-variety-7w) | 26-30 | 5R+1I，跳过 3，地貌 | 9% | 1% | 2% | 8.1 | 14.5 | 83% | 34% |
| [热门循环，2 周](../../src/configs/pools/11-cycle-favorites-2w) | 32-36 | 5R+1I，跳过 3，地貌 | 36% | 29% | 70% | 8.4 | 13.5 | 86% | 6% |
| [热门循环，3 周](../../src/configs/pools/11-cycle-favorites-3w) | 28-33 | 5R+1I，跳过 3，地貌 | 38% | 30% | 72% | 8.2 | 12.2 | 87% | 24% |
| [热门循环，4 周](../../src/configs/pools/11-cycle-favorites-4w) | 27-30 | 5R+1I，跳过 3，地貌 | 38% | 30% | 72% | 8.2 | 11.5 | 88% | 47% |
| [热门循环，5 周](../../src/configs/pools/11-cycle-favorites-5w) | 25-28 | 5R+1I，跳过 3，地貌 | 38% | 30% | 73% | 8.1 | 10.9 | 88% | 63% |
| [热门循环，6 周](../../src/configs/pools/11-cycle-favorites-6w) | 24-28 | 5R+1I，跳过 3，地貌 | 38% | 30% | 73% | 8.1 | 10.6 | 88% | 71% |
| [热门循环，7 周](../../src/configs/pools/11-cycle-favorites-7w) | 24-26 | 5R+1I，跳过 3，地貌 | 38% | 30% | 73% | 8.0 | 10.4 | 89% | 75% |
| [低多样循环，2 周](../../src/configs/pools/12-cycle-low-variety-2w) | 18-19 | 5R+1I，跳过 3，地貌 | 53% | 49% | 90% | 6.5 | 8.0 | 89% | 99% |
| [低多样循环，3 周](../../src/configs/pools/12-cycle-low-variety-3w) | 16-19 | 5R+1I，跳过 3，地貌 | 61% | 61% | 94% | 6.1 | 8.0 | 86% | 99% |
| [低多样循环，4 周](../../src/configs/pools/12-cycle-low-variety-4w) | 11-19 | 5R+1I，跳过 3，地貌 | 67% | 68% | 96% | 5.7 | 7.9 | 77% | 99% |
| [低多样循环，5 周](../../src/configs/pools/12-cycle-low-variety-5w) | 11-19 | 5R+1I，跳过 3，地貌 | 62% | 63% | 94% | 6.0 | 7.9 | 80% | 100% |
| [低多样循环，6 周](../../src/configs/pools/12-cycle-low-variety-6w) | 11-19 | 5R+1I，跳过 3，地貌 | 62% | 62% | 94% | 6.0 | 7.9 | 81% | 99% |
| [低多样循环，7 周](../../src/configs/pools/12-cycle-low-variety-7w) | 11-19 | 5R+1I，跳过 3，地貌 | 64% | 65% | 95% | 5.9 | 7.9 | 81% | 99% |
| [暖服图池（低人数）](../../src/configs/pools/13-seed-low-players) | 7 | 4R+0I，跳过 2 | 0% | 0% | 0% | 6.3 | 7.0 | 100% | 0% |
| [地貌均衡](../../src/configs/pools/14-biome-balanced) | 40 | 5R+1I，跳过 3，地貌 | 36% | 29% | 71% | 8.7 | 17.2 | 91% | 23% |
| [热度上升和重制的地图](../../src/configs/pools/15-rising) | 44 | 5R+1I，跳过 3，地貌 | 29% | 22% | 57% | 8.9 | 17.3 | 86% | 13% |
| [探索](../../src/configs/pools/16-discovery) | 41 | 5R+1I，跳过 3，地貌 | 34% | 28% | 67% | 9.1 | 18.1 | 97% | 0% |

- **现状（默认投票服务器的模型）** (`00-today`): 包含所有 RAAS 和 Invasion 图层，4 个 RAAS + 2 个 Invasion，MapSkipRounds=1，没有地貌规则。在所有图表中作为基准。
- **每周计划，4 周** (`01-weekly-plan-4w`): 每周一张大热地图（Gorodok 和 Yehorivka 同在第 4 周）。其他地图每周都有。
- **每周计划，5 周** (`02-weekly-plan-5w`): 与 4 周计划相同，但 Gorodok 和 Yehorivka 各占一周。
- **白天 / 晚间图池** (`03-day-night`): 白天：Narva + Gorodok。晚间：Mutaha + Fallujah + Yehorivka。其他地图相同。使用 VoteConfig.cfg 中的 NightTime。
- **所有地图，最佳版本** (`04-all-best`): 每张地图各出现一次：其最热门的 RAAS 图层和最热门的 Invasion 图层。
- **仅 RAAS，最佳版本** (`05-raas-best`): 每张地图最热门的 RAAS 图层。没有 Invasion。
- **仅 Invasion，最佳版本** (`06-invasion-best`): 每张有 Invasion 的地图中最热门的 Invasion 图层。
- **大型和超大型地图** (`07-size-large`): 4 km 及以上的地图：Gorodok, BlackCoast, AlBasrah, Manicouagan, GooseBay, Harju, Tallil, Chora, Kohat, Sanxian, Kamdesh, Lashkar, Yehorivka, Skorpo。
- **中型地图** (`08-size-medium`): 仅 Narva, Mutaha, Fallujah, Anvil。4 张地图无法用不同的地图填满 6 个选项，所以设为 4 个选项，并且 UniqueMap=false。
- **小型地图** (`09-size-small`): 仅 Kokan, Mestia, Sumari, FoolsRoad, Logar。4 个选项。
- **暖服图池（低人数）** (`13-seed-low-players`): 用于 LayerVotingLowPlayers.cfg 的小型快节奏 RAAS 地图，在服务器人数还没满时使用。
- **地貌均衡** (`14-biome-balanced`): 森林地图各 1 个图层，沙漠地图包含全部 RAAS + 最佳 Invasion，Goose Bay（雪地）包含其全部图层。沙漠和森林最终接近各占一半。
- **热度上升和重制的地图** (`15-rising`): 三大图之外、最近 3 个月占比上升的地图（Gorodok, Yehorivka, BlackCoast, AlBasrah, Manicouagan, Kohat），包含其全部 RAAS 和 Invasion 图层。其他地图只有最佳 RAAS。
- **探索** (`16-discovery`): 较冷门的一半地图包含其全部图层。热门的一半各只有一个 RAAS 图层，所以仍会出现。
<!-- END:pools -->

### 2 到 7 周的每周循环

<p>
<img src="../../design/charts/cycle-top3.svg" width="49%" alt="循环长度与三大图占比">
<img src="../../design/charts/cycle-repeat.svg" width="49%" alt="循环长度与三大图重复率">
<img src="../../design/charts/cycle-maps-week.svg" width="49%" alt="循环长度与每周地图数">
</p>

- **多样循环**：最热门的 9 张地图分配到各周，所以只有 2 周循环时才会有两张三大图落在同一周。从 3 周开始，三大图的重复几乎消失。
- **热门循环**：最热门的 9 张地图每周都在，只轮换较小的地图。三大图占比不降反升，轮换小地图没有帮助。
- **低多样循环**：每周 8 张地图，三大图始终在内。图池太小时就会这样：三大图占去一半以上的对局。

### 模型说明了什么

- 只有当三大图**不在同一个投票界面上**时，它们的占比才会下降。只要其中一张在界面上，它多半会胜出，所以增加更多小地图或小地图的图层（探索、地貌均衡）几乎没有影响。
- 把大热地图按时间分开（每周计划、白天 / 晚间）是唯一能打破“Narva、Mutaha、Narva、Mutaha”循环的办法。
- `MapBiomeSkipRounds=1` 有一个副作用：Goose Bay 是唯一的雪地地图，所以每一局之后都允许出现，被玩得更多。在白天 / 晚间图池中，它成了玩得最多的地图（约 13%）。如果这是个问题，请使用 `MapBiomeSkipRounds=0` 和更高的 `MapSkipRounds`。
- 只有 4 或 5 张地图时（中型和小型图池），无法用不同的地图填满界面。这些图池只适合暖服或活动。

## 数据

![地图占比](../../design/charts/map-share.svg)

![最热门的图层](../../design/charts/top-layers.svg)

<!-- BEGIN:data -->
来源：MySquadStats API，原版服务器。时段 A：2026-05-21 至 2026-08-20（36,703 场）。时段 B：2026-08-21 至 2026-11-20（24,146 场）。该 API 每次请求最多允许 92 天。

**游戏模式**

| 模式 | 场次 A | 场次 B | 占比 B |
|---|---|---|---|
| RAAS | 24,997 | 16,366 | 67.8% |
| Invasion | 6,064 | 4,215 | 17.5% |
| AAS | 5,062 | 3,215 | 13.3% |
| TC | 342 | 167 | 0.7% |
| Skirmish | 162 | 159 | 0.7% |
| Insurgency | 41 | 13 | 0.1% |
| Destruction | 35 | 11 | 0.0% |

**地图**（在 23 张原版地图中的场次占比，变化 = 占比 B 相对于占比 A）

| # | 地图 | 场次 B | 占比 B | 变化 | 大小 | 地貌 |
|---|---|---|---|---|---|---|
| 1 | Narva | 2,767 | 11.5% | +3% | 2.8 km（中型）| 森林 |
| 2 | Mutaha | 2,577 | 10.7% | +6% | 2.8 km（中型）| 沙漠 |
| 3 | Fallujah | 2,267 | 9.4% | -1% | 3.0 km（中型）| 沙漠 |
| 4 | Gorodok | 2,202 | 9.1% | +6% | 4.1 km（大型）| 森林 |
| 5 | Yehorivka | 2,148 | 8.9% | +3% | 6.3 km（超大型）| 森林 |
| 6 | BlackCoast | 1,605 | 6.7% | +10% | 4.6 km（大型）| 森林 |
| 7 | AlBasrah | 1,599 | 6.6% | +10% | 4.0 km（大型）| 沙漠 |
| 8 | Manicouagan | 1,597 | 6.6% | +2% | 4.0 km（大型）| 森林 |
| 9 | GooseBay | 1,336 | 5.5% | -9% | 4.0 km（大型）| 雪地 |
| 10 | Harju | 967 | 4.0% | -5% | 4.0 km（大型）| 森林 |
| 11 | Tallil | 878 | 3.6% | -5% | 4.7 km（大型）| 沙漠 |
| 12 | Skorpo | 712 | 3.0% | -9% | 6.9 km（超大型）| 森林 |
| 13 | Chora | 446 | 1.9% | -13% | 4.1 km（大型）| 沙漠 |
| 14 | Kohat | 410 | 1.7% | +2% | 4.6 km（大型）| 沙漠 |
| 15 | Anvil | 406 | 1.7% | -1% | 3.1 km（中型）| 沙漠 |
| 16 | Kokan | 368 | 1.5% | -11% | 2.5 km（小型）| 沙漠 |
| 17 | Sanxian | 364 | 1.5% | -14% | 4.6 km（大型）| 森林 |
| 18 | Mestia | 306 | 1.3% | -14% | 2.4 km（小型）| 森林 |
| 19 | Sumari | 274 | 1.1% | -8% | 1.3 km（小型）| 沙漠 |
| 20 | Kamdesh | 232 | 1.0% | -15% | 4.0 km（大型）| 森林 |
| 21 | FoolsRoad | 218 | 0.9% | -29% | 1.8 km（小型）| 森林 |
| 22 | Lashkar | 218 | 0.9% | -6% | 4.3 km（大型）| 沙漠 |
| 23 | Logar | 201 | 0.8% | -14% | 1.8 km（小型）| 沙漠 |

**每张地图的图层版本**（时段 B 的场次，按游玩次数从高到低）

| 地图 | RAAS | Invasion | 最佳 Invasion |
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
| Logar | RAAS v1 (156) | 无 | - |

**上升：** AlBasrah (+10%), BlackCoast (+10%), Mutaha (+6%), Gorodok (+6%), Narva (+3%), Yehorivka (+3%).  
**下降：** FoolsRoad (-29%), Kamdesh (-15%), Mestia (-14%), Sanxian (-14%), Logar (-14%), Chora (-13%), Kokan (-11%), Skorpo (-9%), GooseBay (-9%), Sumari (-8%), Lashkar (-6%), Tallil (-5%), Harju (-5%).
<!-- END:data -->

原始数据在 [`src/assets/mysquadstats.json`](../../src/assets/mysquadstats.json) 中。图层名称、地貌和地图大小来自 [SquadLayerList](https://github.com/fantinodavide/SquadLayerList)（[`src/assets/layers.json`](../../src/assets/layers.json)）。

## 模型如何工作

这是一个模型，不是游戏代码。每一局：

1. 生成投票界面。每个选项的模式固定（`GameModeChoices`），图层从符合规则的图层中等概率抽取：地图尚未出现在界面上（`UniqueMap`），地图在最近 `MapSkipRounds` 局内没有玩过，地貌在最近 `MapBiomeSkipRounds` 局内没有玩过。如果没有图层符合，就按以下顺序放宽规则：地貌、地图跳过、地图不重复。
2. 重新抽取：如果界面上没有前五地图，玩家有 60% 的概率重新抽取，只会换一次新界面。
3. 玩家投票。图层获胜的概率为：

   ```
   P(win) = w(layer) / sum of w on the screen
   w(layer) = share(map) ^ 1.4        (x 0.5 for Invasion)
   ```

   `share` 是该地图在时段 B 的场次占比。指数 1.4 和系数 0.5 经过调整，使“现状”图池能得出真实的三大图和前五地图占比（见结果表上方的校验行）。

每个图池模拟 25,200 局（300 周，每天 12 局）。白天 / 晚间图池每 6 局切换一次。

一张有 `r` 个 RAAS 图层的地图，出现在 5 RAAS + 1 Invasion 界面上的概率约为：

```
P(on screen) = 1 - (1 - r / R) ^ 5        R = RAAS layers that pass the rules
```

其中 `R` 是符合规则的 RAAS 图层数量。因此，地图多一个图层就会更常出现在界面上，而对热门地图来说，更常出现几乎就等于赢得更多。

## 尚未验证

- 游戏实际上如何为界面抽取图层。模型中每个图层的概率相同。
- `GameModeChoices` 是每个界面的固定数量还是上限。模型按固定数量处理。
- `NightTime` 和 `LayerVotingNight.cfg` 是在一份服务器模板中看到的，没有在原版服务器上测试。白天 / 晚间图池中的 `NightTime` 只是示例值，需要改成服务器自己的高峰时段。
- `LayerVotingLowPlayers.cfg` 对应的键（人数阈值）没有测试。
- 修改 cfg 后是否必须重启，还是 `AdminReloadServerConfig` 就够了。请按需要重启来安排。
- 没有任何图池在真实服务器上测试过。

## 自己运行

需要 Python 3.10 或更高版本，无需安装任何包。

```
python src/main.py
```

该命令会重新生成 `src/configs/pools/` 中的所有 cfg，运行全部模拟，把图表写入 `design/charts/`，把数据写入 `src/configs/results.json`，并填充各语言 README 中的表格。图池定义在 [`src/core/pools.py`](../../src/core/pools.py)，模型在 [`src/core/model.py`](../../src/core/model.py)。
