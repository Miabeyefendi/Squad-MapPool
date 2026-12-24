# Squad Map Pool

[English](../../README.md) · [Türkçe](./README_TR.md) · **Español** · [简体中文](./README_ZH.md) · [Русский](./README_RU.md)

Configuraciones de pools de votación para servidores de Squad, con una simulación de cada una.

En la mayoría de los servidores vanilla, Narva, Mutaha y Fallujah suman cerca de un tercio de todas las rondas. Cuando se juega uno de ellos, muy a menudo vuelve otro de los dos restantes en las 3 rondas siguientes. Los pools de aquí intentan espaciar estos mapas sin quitarlos, y usan solo los archivos cfg del propio servidor. No hace falta ningún plugin.

![30 rondas seguidas](../../design/charts/sequence.svg)

## Descarga

<!-- BEGIN:download -->
Cada pool es un zip aparte en la [página de la versión](https://github.com/Miabeyefendi/Squad-MapPool/releases/latest). ¿No sabes cuál elegir? Descarga **Recommended-Day-Evening.zip**. Cada zip trae los archivos cfg, las líneas de VoteConfig y un `HOW-TO-INSTALL.txt`.

Los zips solo contienen archivos de texto (cfg y txt). Los genera `python src/main.py`, que los escribe en `releases/` con una fecha y un orden de archivos fijos, así que puedes generarlos tú mismo y comparar el SHA-256.

<details><summary>SHA-256 de cada zip</summary>

| Archivo | SHA-256 |
|---|---|
| `All-Maps-Best.zip` | `f24a00d7d4acb19762d52ec9642d37212d6d2fd2bf0fbae4a73997220126c7e2` |
| `All-Pools.zip` | `fde9b05b5b0a357c1f9e16766bb7f5bd368517c1cb416bcc76e178f60021da06` |
| `Big-Maps.zip` | `75fdcf6667cfe26a615cee4053703c1e04d41ea51ede6bffbb75cf041fec6d4b` |
| `Biome-Balanced.zip` | `aff37ccdc7e84a1c6fead212f03b044defc3d85db6e7c10320402f5a3a4cb848` |
| `Default-All-Layers.zip` | `0046ad9e3f81172cd269856b7bf0f6877f953d79c31aef61faf13a9064da5b1d` |
| `Descubrimiento.zip` | `6f889dd282c57adfd295898148ace3967d9d6d66a96923c25b9ba32773d26b1a` |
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

## Cómo usar un pool

1. `Server.cfg` necesita `MapRotationMode=LayerList_Vote` y `UseVoteLayer=true`.
2. Copia los archivos `LayerVoting*.cfg` del pool (desde su zip o desde [`src/configs/pools/`](../../src/configs/pools)) a `ServerConfig/`.
3. Combina las claves del `VoteConfig.cfg` del pool con `ServerConfig/VoteConfig.cfg`. Las claves que no aparecen se quedan como están.
4. Reinicia el servidor. En los pools semanales, copia el archivo de la semana siguiente en el reinicio semanal.

Todos los pools mantienen el reroll, es decir, volver a sortear las opciones (`CanRegenerateLayerList=true`), y ninguno tiene layers de AAS.

## Resultados

![Comparación de pools](../../design/charts/pool-compare.svg)

**Los 3 grandes** son Narva, Mutaha y Fallujah. **3 grandes en 3 rondas**: después de una ronda en uno de los 3 grandes, con qué frecuencia vuelve otro de ellos en las 3 rondas siguientes. **Reglas relajadas**: con qué frecuencia no se pudo llenar la pantalla de votación con las reglas de MapSkip y de bioma, de modo que el modelo tuvo que ignorar una regla en una opción.

<!-- BEGIN:pools -->
Comprobación del modelo: el pool "hoy" da a los 3 grandes una cuota del 32% y al top 5 una del 55%. Servidores reales en el periodo B: 32% y 50% (sobre los 23 mapas).

| Pool | Layers | Votación | Cuota de los 3 grandes | 3 grandes en la ronda siguiente | 3 grandes en 3 rondas | Mapas / día | Mapas / semana | RAAS | Reglas relajadas |
|---|---|---|---|---|---|---|---|---|---|
| [Hoy (modelo de un servidor con la votación por defecto)](../../src/configs/pools/00-today) | 75 | 4R+2I, salto 1 | 32% | 24% | 68% | 8,2 | 16,1 | 78% | 0% |
| [Plan semanal, 4 semanas](../../src/configs/pools/01-weekly-plan-4w) | 38-40 | 5R+1I, salto 8 | 8% | 0% | 1% | 10,9 | 18,2 | 84% | 1% |
| [Plan semanal, 5 semanas](../../src/configs/pools/02-weekly-plan-5w) | 38 | 5R+1I, salto 8 | 6% | 0% | 2% | 10,9 | 18,1 | 84% | 1% |
| [Pool de día / noche](../../src/configs/pools/03-day-night) | 40-42 | 5R+1I, salto 3, bioma | 18% | 5% | 34% | 9,5 | 18,9 | 85% | 2% |
| [Todos los mapas, mejor versión](../../src/configs/pools/04-all-best) | 44 | 5R+1I, salto 3, bioma | 35% | 29% | 68% | 8,9 | 17,6 | 89% | 0% |
| [Solo RAAS, mejor versión](../../src/configs/pools/05-raas-best) | 23 | 6R+0I, salto 3, bioma | 35% | 29% | 69% | 8,9 | 17,8 | 100% | 0% |
| [Solo Invasion, mejor versión](../../src/configs/pools/06-invasion-best) | 21 | 0R+6I, salto 3, bioma | 36% | 30% | 70% | 8,8 | 16,8 | 0% | 0% |
| [Mapas grandes y enormes](../../src/configs/pools/07-size-large) | 33 | 5R+1I, salto 3, bioma | 0% | 0% | 0% | 8,2 | 12,9 | 87% | 51% |
| [Mapas medianos](../../src/configs/pools/08-size-medium) | 11 | 3R+1I, salto 1 | 97% | 97% | 100% | 3,3 | 3,9 | 80% | 100% |
| [Mapas pequeños](../../src/configs/pools/09-size-small) | 9 | 3R+1I, salto 1 | 0% | 0% | 0% | 4,8 | 5,0 | 84% | 5% |
| [Ciclo de variedad, 2 semanas](../../src/configs/pools/10-cycle-variety-2w) | 34-36 | 5R+1I, salto 3, bioma | 18% | 1% | 30% | 8,3 | 15,6 | 82% | 9% |
| [Ciclo de variedad, 3 semanas](../../src/configs/pools/10-cycle-variety-3w) | 31-32 | 5R+1I, salto 3, bioma | 18% | 0% | 2% | 7,9 | 15,1 | 82% | 9% |
| [Ciclo de variedad, 4 semanas](../../src/configs/pools/10-cycle-variety-4w) | 28-32 | 5R+1I, salto 3, bioma | 13% | 0% | 1% | 8,0 | 14,9 | 82% | 26% |
| [Ciclo de variedad, 5 semanas](../../src/configs/pools/10-cycle-variety-5w) | 26-29 | 5R+1I, salto 3, bioma | 11% | 0% | 1% | 8,0 | 14,7 | 83% | 19% |
| [Ciclo de variedad, 6 semanas](../../src/configs/pools/10-cycle-variety-6w) | 26-30 | 5R+1I, salto 3, bioma | 10% | 0% | 2% | 8,1 | 14,6 | 83% | 34% |
| [Ciclo de variedad, 7 semanas](../../src/configs/pools/10-cycle-variety-7w) | 26-30 | 5R+1I, salto 3, bioma | 9% | 1% | 2% | 8,1 | 14,5 | 83% | 34% |
| [Ciclo de favoritos, 2 semanas](../../src/configs/pools/11-cycle-favorites-2w) | 32-36 | 5R+1I, salto 3, bioma | 36% | 29% | 70% | 8,4 | 13,5 | 86% | 6% |
| [Ciclo de favoritos, 3 semanas](../../src/configs/pools/11-cycle-favorites-3w) | 28-33 | 5R+1I, salto 3, bioma | 38% | 30% | 72% | 8,2 | 12,2 | 87% | 24% |
| [Ciclo de favoritos, 4 semanas](../../src/configs/pools/11-cycle-favorites-4w) | 27-30 | 5R+1I, salto 3, bioma | 38% | 30% | 72% | 8,2 | 11,5 | 88% | 47% |
| [Ciclo de favoritos, 5 semanas](../../src/configs/pools/11-cycle-favorites-5w) | 25-28 | 5R+1I, salto 3, bioma | 38% | 30% | 73% | 8,1 | 10,9 | 88% | 63% |
| [Ciclo de favoritos, 6 semanas](../../src/configs/pools/11-cycle-favorites-6w) | 24-28 | 5R+1I, salto 3, bioma | 38% | 30% | 73% | 8,1 | 10,6 | 88% | 71% |
| [Ciclo de favoritos, 7 semanas](../../src/configs/pools/11-cycle-favorites-7w) | 24-26 | 5R+1I, salto 3, bioma | 38% | 30% | 73% | 8,0 | 10,4 | 89% | 75% |
| [Ciclo de poca variedad, 2 semanas](../../src/configs/pools/12-cycle-low-variety-2w) | 18-19 | 5R+1I, salto 3, bioma | 53% | 49% | 90% | 6,5 | 8,0 | 89% | 99% |
| [Ciclo de poca variedad, 3 semanas](../../src/configs/pools/12-cycle-low-variety-3w) | 16-19 | 5R+1I, salto 3, bioma | 61% | 61% | 94% | 6,1 | 8,0 | 86% | 99% |
| [Ciclo de poca variedad, 4 semanas](../../src/configs/pools/12-cycle-low-variety-4w) | 11-19 | 5R+1I, salto 3, bioma | 67% | 68% | 96% | 5,7 | 7,9 | 77% | 99% |
| [Ciclo de poca variedad, 5 semanas](../../src/configs/pools/12-cycle-low-variety-5w) | 11-19 | 5R+1I, salto 3, bioma | 62% | 63% | 94% | 6,0 | 7,9 | 80% | 100% |
| [Ciclo de poca variedad, 6 semanas](../../src/configs/pools/12-cycle-low-variety-6w) | 11-19 | 5R+1I, salto 3, bioma | 62% | 62% | 94% | 6,0 | 7,9 | 81% | 99% |
| [Ciclo de poca variedad, 7 semanas](../../src/configs/pools/12-cycle-low-variety-7w) | 11-19 | 5R+1I, salto 3, bioma | 64% | 65% | 95% | 5,9 | 7,9 | 81% | 99% |
| [Pool de seed (pocos jugadores)](../../src/configs/pools/13-seed-low-players) | 7 | 4R+0I, salto 2 | 0% | 0% | 0% | 6,3 | 7,0 | 100% | 0% |
| [Equilibrio de biomas](../../src/configs/pools/14-biome-balanced) | 40 | 5R+1I, salto 3, bioma | 36% | 29% | 71% | 8,7 | 17,2 | 91% | 23% |
| [Mapas en alza y renovados](../../src/configs/pools/15-rising) | 44 | 5R+1I, salto 3, bioma | 29% | 22% | 57% | 8,9 | 17,3 | 86% | 13% |
| [Descubrimiento](../../src/configs/pools/16-discovery) | 41 | 5R+1I, salto 3, bioma | 34% | 28% | 67% | 9,1 | 18,1 | 97% | 0% |

- **Hoy (modelo de un servidor con la votación por defecto)** (`00-today`): Todos los layers de RAAS e Invasion, 4 RAAS + 2 Invasion, MapSkipRounds=1, sin regla de bioma. Es la referencia en todos los gráficos.
- **Plan semanal, 4 semanas** (`01-weekly-plan-4w`): Un mapa grande por semana (Gorodok y Yehorivka comparten la semana 4). Todos los demás mapas, cada semana.
- **Plan semanal, 5 semanas** (`02-weekly-plan-5w`): Igual que el plan de 4 semanas, pero Gorodok y Yehorivka tienen su propia semana.
- **Pool de día / noche** (`03-day-night`): Día: Narva + Gorodok. Noche: Mutaha + Fallujah + Yehorivka. Los demás mapas son los mismos. Usa NightTime en VoteConfig.cfg.
- **Todos los mapas, mejor versión** (`04-all-best`): Cada mapa una vez: su layer de RAAS y su layer de Invasion más jugados.
- **Solo RAAS, mejor versión** (`05-raas-best`): El layer de RAAS más jugado de cada mapa. Sin Invasion.
- **Solo Invasion, mejor versión** (`06-invasion-best`): El layer de Invasion más jugado de cada mapa que tiene Invasion.
- **Mapas grandes y enormes** (`07-size-large`): Mapas de 4 km o más: Gorodok, BlackCoast, AlBasrah, Manicouagan, GooseBay, Harju, Tallil, Chora, Kohat, Sanxian, Kamdesh, Lashkar, Yehorivka, Skorpo.
- **Mapas medianos** (`08-size-medium`): Solo Narva, Mutaha, Fallujah, Anvil. Con 4 mapas no se pueden llenar 6 opciones con mapas distintos, así que hay 4 opciones y UniqueMap=false.
- **Mapas pequeños** (`09-size-small`): Solo Kokan, Mestia, Sumari, FoolsRoad, Logar. 4 opciones.
- **Pool de seed (pocos jugadores)** (`13-seed-low-players`): Mapas de RAAS pequeños y rápidos para LayerVotingLowPlayers.cfg, que se usan mientras el servidor se llena.
- **Equilibrio de biomas** (`14-biome-balanced`): Los mapas de bosque tienen 1 layer, los de desierto todos los de RAAS + el mejor Invasion, y Goose Bay (nieve) todos sus layers. Desierto y bosque quedan casi mitad y mitad.
- **Mapas en alza y renovados** (`15-rising`): Mapas fuera de los 3 grandes que crecieron en los últimos 3 meses (Gorodok, Yehorivka, BlackCoast, AlBasrah, Manicouagan, Kohat), con todos sus layers de RAAS e Invasion. Los demás mapas, solo con su mejor RAAS.
- **Descubrimiento** (`16-discovery`): La mitad menos jugada de los mapas, con todos sus layers. La mitad popular, con un solo layer de RAAS cada uno, para que sigan apareciendo.
<!-- END:pools -->

### Ciclos semanales de 2 a 7 semanas

<p>
<img src="../../design/charts/cycle-top3.svg" width="49%" alt="Duración del ciclo y cuota de los 3 grandes">
<img src="../../design/charts/cycle-repeat.svg" width="49%" alt="Duración del ciclo y repetición de los 3 grandes">
<img src="../../design/charts/cycle-maps-week.svg" width="49%" alt="Duración del ciclo y mapas por semana">
</p>

- **Ciclo de variedad**: los 9 mapas más jugados se reparten entre las semanas, así que dos de los 3 grandes solo coinciden en la misma semana cuando el ciclo dura 2 semanas. A partir de 3 semanas, la repetición de los 3 grandes casi desaparece.
- **Ciclo de favoritos**: los 9 mapas más jugados están todas las semanas y solo rotan los pequeños. La cuota de los 3 grandes sube, no baja. Rotar los mapas pequeños no ayuda.
- **Ciclo de poca variedad**: 8 mapas por semana, siempre con los 3 grandes. Es lo que ocurre cuando un pool se queda demasiado pequeño: los 3 grandes se llevan más de la mitad de las rondas.

### Qué muestra el modelo

- La cuota de los 3 grandes solo baja cuando **no están en la misma pantalla de votación**. Mientras uno de ellos esté en la pantalla, gana la mayoría de las veces, así que añadir más mapas pequeños o más layers de mapas pequeños (Descubrimiento, Equilibrio de biomas) cambia muy poco.
- Repartir los mapas grandes en el tiempo (planes semanales, día / noche) es lo único que rompe el patrón "Narva, Mutaha, Narva, Mutaha".
- `MapBiomeSkipRounds=1` tiene un efecto secundario: Goose Bay es el único mapa de nieve, así que puede salir después de cualquier ronda y se juega más. En el pool de día / noche pasa a ser el mapa más jugado (alrededor del 13%). Si esto es un problema, usa `MapBiomeSkipRounds=0` y un `MapSkipRounds` más alto.
- Con solo 4 o 5 mapas (los pools de tamaño mediano y pequeño) no se puede llenar la pantalla con mapas distintos. Estos pools solo tienen sentido para seed o para eventos.

## Datos

![Cuota por mapa](../../design/charts/map-share.svg)

![Layers más jugados](../../design/charts/top-layers.svg)

<!-- BEGIN:data -->
Fuente: API de MySquadStats, servidores vanilla. Periodo A: del 2026-05-21 al 2026-08-20 (36.703 partidas). Periodo B: del 2026-08-21 al 2026-11-20 (24.146 partidas). La API permite 92 días por petición.

**Modos de juego**

| Modo | Partidas A | Partidas B | Cuota B |
|---|---|---|---|
| RAAS | 24.997 | 16.366 | 67,8% |
| Invasion | 6.064 | 4.215 | 17,5% |
| AAS | 5.062 | 3.215 | 13,3% |
| TC | 342 | 167 | 0,7% |
| Skirmish | 162 | 159 | 0,7% |
| Insurgency | 41 | 13 | 0,1% |
| Destruction | 35 | 11 | 0,0% |

**Mapas** (cuota de partidas en los 23 mapas vanilla, cambio = cuota B frente a cuota A)

| # | Mapa | Partidas B | Cuota B | Cambio | Tamaño | Bioma |
|---|---|---|---|---|---|---|
| 1 | Narva | 2.767 | 11,5% | +3% | 2,8 km (mediano) | Bosque |
| 2 | Mutaha | 2.577 | 10,7% | +6% | 2,8 km (mediano) | Desierto |
| 3 | Fallujah | 2.267 | 9,4% | -1% | 3,0 km (mediano) | Desierto |
| 4 | Gorodok | 2.202 | 9,1% | +6% | 4,1 km (grande) | Bosque |
| 5 | Yehorivka | 2.148 | 8,9% | +3% | 6,3 km (enorme) | Bosque |
| 6 | BlackCoast | 1.605 | 6,7% | +10% | 4,6 km (grande) | Bosque |
| 7 | AlBasrah | 1.599 | 6,6% | +10% | 4,0 km (grande) | Desierto |
| 8 | Manicouagan | 1.597 | 6,6% | +2% | 4,0 km (grande) | Bosque |
| 9 | GooseBay | 1.336 | 5,5% | -9% | 4,0 km (grande) | Nieve |
| 10 | Harju | 967 | 4,0% | -5% | 4,0 km (grande) | Bosque |
| 11 | Tallil | 878 | 3,6% | -5% | 4,7 km (grande) | Desierto |
| 12 | Skorpo | 712 | 3,0% | -9% | 6,9 km (enorme) | Bosque |
| 13 | Chora | 446 | 1,9% | -13% | 4,1 km (grande) | Desierto |
| 14 | Kohat | 410 | 1,7% | +2% | 4,6 km (grande) | Desierto |
| 15 | Anvil | 406 | 1,7% | -1% | 3,1 km (mediano) | Desierto |
| 16 | Kokan | 368 | 1,5% | -11% | 2,5 km (pequeño) | Desierto |
| 17 | Sanxian | 364 | 1,5% | -14% | 4,6 km (grande) | Bosque |
| 18 | Mestia | 306 | 1,3% | -14% | 2,4 km (pequeño) | Bosque |
| 19 | Sumari | 274 | 1,1% | -8% | 1,3 km (pequeño) | Desierto |
| 20 | Kamdesh | 232 | 1,0% | -15% | 4,0 km (grande) | Bosque |
| 21 | FoolsRoad | 218 | 0,9% | -29% | 1,8 km (pequeño) | Bosque |
| 22 | Lashkar | 218 | 0,9% | -6% | 4,3 km (grande) | Desierto |
| 23 | Logar | 201 | 0,8% | -14% | 1,8 km (pequeño) | Desierto |

**Versiones de layer por mapa** (partidas en el periodo B, primero las más jugadas)

| Mapa | RAAS | Invasion | Mejor Invasion |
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
| Logar | RAAS v1 (156) | ninguna | - |

**Suben:** AlBasrah (+10%), BlackCoast (+10%), Mutaha (+6%), Gorodok (+6%), Narva (+3%), Yehorivka (+3%).  
**Bajan:** FoolsRoad (-29%), Kamdesh (-15%), Mestia (-14%), Sanxian (-14%), Logar (-14%), Chora (-13%), Kokan (-11%), Skorpo (-9%), GooseBay (-9%), Sumari (-8%), Lashkar (-6%), Tallil (-5%), Harju (-5%).
<!-- END:data -->

Los números en bruto están en [`src/assets/mysquadstats.json`](../../src/assets/mysquadstats.json). Los nombres de los layers, los biomas y los tamaños de los mapas vienen de [SquadLayerList](https://github.com/fantinodavide/SquadLayerList) ([`src/assets/layers.json`](../../src/assets/layers.json)).

## Cómo funciona el modelo

Es un modelo, no el código del juego. En cada ronda:

1. Se arma la pantalla de votación. Cada opción tiene un modo fijo (`GameModeChoices`) y el layer se sortea con la misma probabilidad entre los que cumplen las reglas: el mapa aún no está en la pantalla (`UniqueMap`), el mapa no se jugó en las últimas `MapSkipRounds` rondas y el bioma no se jugó en las últimas `MapBiomeSkipRounds` rondas. Si ninguno las cumple, las reglas se relajan en este orden: bioma, salto de mapa, mapa único.
2. Reroll: si no hay ningún mapa del top 5 en la pantalla, los jugadores vuelven a sortear con un 60% de probabilidad. Sale una pantalla nueva, una sola vez.
3. Los jugadores votan. Un layer gana con esta probabilidad:

   ```
   P(win) = w(layer) / sum of w on the screen
   w(layer) = share(map) ^ 1.4        (x 0.5 for Invasion)
   ```

   `share` es la cuota de partidas del mapa en el periodo B. El exponente 1,4 y el factor 0,5 se ajustaron para que el pool "hoy" dé la cuota real de los 3 grandes y del top 5 (mira la línea de comprobación encima de la tabla de resultados).

Cada pool simula 25.200 rondas (300 semanas, 12 rondas al día). El de día / noche cambia de pool cada 6 rondas.

La probabilidad de que un mapa con `r` layers de RAAS esté en una pantalla de 5 RAAS + 1 Invasion es aproximadamente

```
P(on screen) = 1 - (1 - r / R) ^ 5        R = RAAS layers that pass the rules
```

donde `R` es el número de layers de RAAS que cumplen las reglas. Por eso, un layer más de un mapa le da más presencia en pantalla, y para un mapa popular más presencia en pantalla equivale casi a más victorias.

## Sin verificar

- Cómo sortea realmente el juego los layers de la pantalla. El modelo da la misma probabilidad a cada layer.
- Si `GameModeChoices` es una cantidad fija por pantalla o un límite máximo. El modelo usa una cantidad fija.
- `NightTime` y `LayerVotingNight.cfg` se vieron en una plantilla de servidor, no se probaron en un servidor vanilla. El valor de `NightTime` del pool de día / noche es un ejemplo y tiene que ajustarse a las horas de más gente del servidor.
- La clave de `LayerVotingLowPlayers.cfg` (umbral de jugadores) no se probó.
- Si un cambio en los cfg necesita reiniciar o basta con `AdminReloadServerConfig`. Cuenta con un reinicio.
- Ningún pool se probó en un servidor real.

## Ejecútalo tú mismo

Python 3.10 o posterior, sin paquetes.

```
python src/main.py
```

Esto vuelve a generar todos los cfg de `src/configs/pools/`, ejecuta todas las simulaciones, escribe los gráficos en `design/charts/` y los números en `src/configs/results.json`, y rellena las tablas de los README. Los pools se definen en [`src/core/pools.py`](../../src/core/pools.py) y el modelo está en [`src/core/model.py`](../../src/core/model.py).
