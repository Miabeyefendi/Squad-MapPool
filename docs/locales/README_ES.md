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
| `All-Maps-Best.zip` | `80a081a9ef38b5e34709f97ac53fe3c800dd051b8d40980ceb7437179e0aec7f` |
| `All-Pools.zip` | `9eb5b8881442be141f60975040c708d8627de92e896b17ad2a8d052d2c407158` |
| `Big-Maps.zip` | `9ce5b5bd87b3bedd64d2cdc13c9ffcac3b885d9fca11fe7c6489aa2cdeebe457` |
| `Biome-Balanced.zip` | `c86256b40411a56c145e7ee44d346b1770f59f3597a3eb562c0c07482d6d135d` |
| `Default-All-Layers.zip` | `2753a341f4b83df32534cb5af27d1e283d6447888e80ba297dc74cac522a6b3d` |
| `Descubrimiento.zip` | `c7f32aece862e7bca6b9b5e1de69ee112211f941fb7260ea0568fed3a9ecbe23` |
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
Comprobación del modelo: el pool "hoy" da a los 3 grandes una cuota del 28% y al top 5 una del 49%. Servidores reales del 2026-12-11 al 2026-12-25: 29% y 46% (sobre los 24 mapas).

| Pool | Layers | Votación | Cuota de los 3 grandes | 3 grandes en la ronda siguiente | 3 grandes en 3 rondas | Mapas / día | Mapas / semana | RAAS | Reglas relajadas |
|---|---|---|---|---|---|---|---|---|---|
| [Hoy (modelo de un servidor con la votación por defecto)](../../src/configs/pools/00-today) | 79 | 4R+2I, salto 1 | 28% | 21% | 63% | 8,4 | 16,7 | 78% | 0% |
| [Plan semanal, 4 semanas](../../src/configs/pools/01-weekly-plan-4w) | 40-42 | 5R+1I, salto 8 | 7% | 0% | 1% | 10,9 | 18,7 | 83% | 0% |
| [Plan semanal, 5 semanas](../../src/configs/pools/02-weekly-plan-5w) | 40 | 5R+1I, salto 8 | 6% | 0% | 1% | 10,9 | 18,6 | 83% | 0% |
| [Pool de día / noche](../../src/configs/pools/03-day-night) | 42-44 | 5R+1I, salto 3, bioma | 17% | 5% | 34% | 9,6 | 19,4 | 84% | 2% |
| [Todos los mapas, mejor versión](../../src/configs/pools/04-all-best) | 46 | 5R+1I, salto 3, bioma | 33% | 25% | 65% | 9,1 | 18,5 | 89% | 0% |
| [Solo RAAS, mejor versión](../../src/configs/pools/05-raas-best) | 24 | 6R+0I, salto 3, bioma | 33% | 26% | 65% | 9,1 | 18,6 | 100% | 0% |
| [Solo Invasion, mejor versión](../../src/configs/pools/06-invasion-best) | 22 | 0R+6I, salto 3, bioma | 34% | 26% | 67% | 8,9 | 17,3 | 0% | 0% |
| [Mapas grandes y enormes](../../src/configs/pools/07-size-large) | 33 | 5R+1I, salto 3, bioma | 0% | 0% | 0% | 8,2 | 12,9 | 87% | 51% |
| [Mapas medianos](../../src/configs/pools/08-size-medium) | 15 | 3R+1I, salto 1 | 73% | 66% | 100% | 4,2 | 4,9 | 81% | 10% |
| [Mapas pequeños](../../src/configs/pools/09-size-small) | 9 | 3R+1I, salto 1 | 0% | 0% | 0% | 4,8 | 5,0 | 84% | 5% |
| [Ciclo de variedad, 2 semanas](../../src/configs/pools/10-cycle-variety-2w) | 36 | 5R+1I, salto 3, bioma | 20% | 1% | 37% | 8,2 | 15,5 | 82% | 6% |
| [Ciclo de variedad, 3 semanas](../../src/configs/pools/10-cycle-variety-3w) | 31-34 | 5R+1I, salto 3, bioma | 16% | 0% | 2% | 8,0 | 15,0 | 81% | 11% |
| [Ciclo de variedad, 4 semanas](../../src/configs/pools/10-cycle-variety-4w) | 28-32 | 5R+1I, salto 3, bioma | 14% | 0% | 1% | 7,9 | 14,8 | 82% | 14% |
| [Ciclo de variedad, 5 semanas](../../src/configs/pools/10-cycle-variety-5w) | 28-29 | 5R+1I, salto 3, bioma | 11% | 0% | 1% | 8,0 | 14,7 | 82% | 26% |
| [Ciclo de variedad, 6 semanas](../../src/configs/pools/10-cycle-variety-6w) | 26-29 | 5R+1I, salto 3, bioma | 10% | 0% | 2% | 8,1 | 14,6 | 83% | 28% |
| [Ciclo de variedad, 7 semanas](../../src/configs/pools/10-cycle-variety-7w) | 26-30 | 5R+1I, salto 3, bioma | 9% | 0% | 2% | 8,1 | 14,5 | 82% | 33% |
| [Ciclo de favoritos, 2 semanas](../../src/configs/pools/11-cycle-favorites-2w) | 34-38 | 5R+1I, salto 3, bioma | 35% | 26% | 67% | 8,6 | 14,3 | 86% | 6% |
| [Ciclo de favoritos, 3 semanas](../../src/configs/pools/11-cycle-favorites-3w) | 30-35 | 5R+1I, salto 3, bioma | 36% | 26% | 68% | 8,4 | 12,9 | 87% | 24% |
| [Ciclo de favoritos, 4 semanas](../../src/configs/pools/11-cycle-favorites-4w) | 29-32 | 5R+1I, salto 3, bioma | 36% | 26% | 70% | 8,5 | 12,3 | 88% | 35% |
| [Ciclo de favoritos, 5 semanas](../../src/configs/pools/11-cycle-favorites-5w) | 27-30 | 5R+1I, salto 3, bioma | 36% | 27% | 69% | 8,4 | 11,9 | 88% | 52% |
| [Ciclo de favoritos, 6 semanas](../../src/configs/pools/11-cycle-favorites-6w) | 26-30 | 5R+1I, salto 3, bioma | 35% | 25% | 69% | 8,4 | 11,5 | 88% | 57% |
| [Ciclo de favoritos, 7 semanas](../../src/configs/pools/11-cycle-favorites-7w) | 26-28 | 5R+1I, salto 3, bioma | 35% | 26% | 69% | 8,4 | 11,4 | 89% | 60% |
| [Ciclo de poca variedad, 2 semanas](../../src/configs/pools/12-cycle-low-variety-2w) | 18-20 | 5R+1I, salto 3, bioma | 49% | 45% | 87% | 6,6 | 8,0 | 90% | 99% |
| [Ciclo de poca variedad, 3 semanas](../../src/configs/pools/12-cycle-low-variety-3w) | 15-20 | 5R+1I, salto 3, bioma | 58% | 57% | 92% | 6,3 | 8,0 | 86% | 99% |
| [Ciclo de poca variedad, 4 semanas](../../src/configs/pools/12-cycle-low-variety-4w) | 12-20 | 5R+1I, salto 3, bioma | 65% | 66% | 95% | 5,8 | 7,9 | 82% | 99% |
| [Ciclo de poca variedad, 5 semanas](../../src/configs/pools/12-cycle-low-variety-5w) | 12-20 | 5R+1I, salto 3, bioma | 61% | 62% | 93% | 6,0 | 7,8 | 83% | 99% |
| [Ciclo de poca variedad, 6 semanas](../../src/configs/pools/12-cycle-low-variety-6w) | 12-21 | 5R+1I, salto 3, bioma | 59% | 59% | 93% | 6,1 | 7,9 | 85% | 99% |
| [Ciclo de poca variedad, 7 semanas](../../src/configs/pools/12-cycle-low-variety-7w) | 12-21 | 5R+1I, salto 3, bioma | 61% | 61% | 94% | 6,0 | 7,9 | 84% | 99% |
| [Pool de seed (pocos jugadores)](../../src/configs/pools/13-seed-low-players) | 7 | 4R+0I, salto 2 | 0% | 0% | 0% | 6,3 | 7,0 | 100% | 0% |
| [Equilibrio de biomas](../../src/configs/pools/14-biome-balanced) | 41 | 5R+1I, salto 3, bioma | 35% | 25% | 68% | 8,9 | 17,6 | 92% | 22% |
| [Mapas en alza y renovados](../../src/configs/pools/15-rising) | 48 | 5R+1I, salto 3, bioma | 28% | 19% | 54% | 9,0 | 17,7 | 86% | 12% |
| [Descubrimiento](../../src/configs/pools/16-discovery) | 42 | 5R+1I, salto 3, bioma | 33% | 25% | 64% | 9,2 | 19,0 | 98% | 0% |

- **Hoy (modelo de un servidor con la votación por defecto)** (`00-today`): Todos los layers de RAAS e Invasion, 4 RAAS + 2 Invasion, MapSkipRounds=1, sin regla de bioma. Es la referencia en todos los gráficos.
- **Plan semanal, 4 semanas** (`01-weekly-plan-4w`): Un mapa grande por semana (Gorodok y Yehorivka comparten la semana 4). Todos los demás mapas, cada semana.
- **Plan semanal, 5 semanas** (`02-weekly-plan-5w`): Igual que el plan de 4 semanas, pero Gorodok y Yehorivka tienen su propia semana.
- **Pool de día / noche** (`03-day-night`): Día: Narva + Gorodok. Noche: Mutaha + Fallujah + Yehorivka. Los demás mapas son los mismos. Usa NightTime en VoteConfig.cfg.
- **Todos los mapas, mejor versión** (`04-all-best`): Cada mapa una vez: su layer de RAAS y su layer de Invasion más jugados.
- **Solo RAAS, mejor versión** (`05-raas-best`): El layer de RAAS más jugado de cada mapa. Sin Invasion.
- **Solo Invasion, mejor versión** (`06-invasion-best`): El layer de Invasion más jugado de cada mapa que tiene Invasion.
- **Mapas grandes y enormes** (`07-size-large`): Mapas de 4 km o más: Gorodok, BlackCoast, AlBasrah, Manicouagan, GooseBay, Harju, Tallil, Chora, Kohat, Sanxian, Kamdesh, Lashkar, Yehorivka, Skorpo.
- **Mapas medianos** (`08-size-medium`): Solo Narva, Mutaha, Fallujah, OskilRiver, Anvil. 4 opciones.
- **Mapas pequeños** (`09-size-small`): Solo Kokan, Mestia, Sumari, FoolsRoad, Logar. 4 opciones.
- **Pool de seed (pocos jugadores)** (`13-seed-low-players`): Mapas de RAAS pequeños y rápidos para LayerVotingLowPlayers.cfg, que se usan mientras el servidor se llena.
- **Equilibrio de biomas** (`14-biome-balanced`): Los mapas de bosque tienen 1 layer, los de desierto todos los de RAAS + el mejor Invasion, y Goose Bay (nieve) todos sus layers. Desierto y bosque quedan casi mitad y mitad.
- **Mapas en alza y renovados** (`15-rising`): Mapas fuera de los 3 grandes nuevos o que crecieron en los últimos 3 meses (Gorodok, Yehorivka, OskilRiver, BlackCoast, AlBasrah, Manicouagan, Kohat), con todos sus layers de RAAS e Invasion. Los demás mapas, solo con su mejor RAAS.
- **Descubrimiento** (`16-discovery`): La mitad menos jugada de los mapas, con todos sus layers. La mitad popular, con un solo layer de RAAS cada uno, para que sigan apareciendo.
<!-- END:pools -->

### Ciclos semanales de 2 a 7 semanas

<p>
<img src="../../design/charts/cycle-top3.svg" width="49%" alt="Duración del ciclo y cuota de los 3 grandes">
<img src="../../design/charts/cycle-repeat.svg" width="49%" alt="Duración del ciclo y repetición de los 3 grandes">
<img src="../../design/charts/cycle-maps-week.svg" width="49%" alt="Duración del ciclo y mapas por semana">
</p>

- **Ciclo de variedad**: los 10 mapas más jugados se reparten entre las semanas, así que dos de los 3 grandes solo coinciden en la misma semana cuando el ciclo dura 2 semanas. A partir de 3 semanas, la repetición de los 3 grandes casi desaparece.
- **Ciclo de favoritos**: los 10 mapas más jugados están todas las semanas y solo rotan los pequeños. La cuota de los 3 grandes sube, no baja. Rotar los mapas pequeños no ayuda.
- **Ciclo de poca variedad**: 8 mapas por semana, siempre con los 3 grandes. Es lo que ocurre cuando un pool se queda demasiado pequeño: los 3 grandes se llevan más de la mitad de las rondas.

### Qué muestra el modelo

- La cuota de los 3 grandes solo baja cuando **no están en la misma pantalla de votación**. Mientras uno de ellos esté en la pantalla, gana la mayoría de las veces, así que añadir más mapas pequeños o más layers de mapas pequeños (Descubrimiento, Equilibrio de biomas) cambia muy poco.
- Repartir los mapas grandes en el tiempo (planes semanales, día / noche) es lo único que rompe el patrón "Narva, Mutaha, Narva, Mutaha".
- `MapBiomeSkipRounds=1` tiene un efecto secundario: Goose Bay es el único mapa de nieve, así que puede salir después de cualquier ronda y se juega más. En el pool de día / noche pasa a ser el mapa más jugado (alrededor del 12%). Si esto es un problema, usa `MapBiomeSkipRounds=0` y un `MapSkipRounds` más alto.
- Con solo 5 mapas (los pools de tamaño mediano y pequeño) la pantalla tiene 4 opciones y casi todos los mapas vuelven a salir todo el tiempo. Estos pools solo tienen sentido para seed o para eventos.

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

**Mapa nuevo:** OskilRiver, 6,3 km, bosque. Cuenta como mediano: tiene 5 banderas y cerca de la mitad del mapa está vacía. Del 2026-12-11 al 2026-12-25: 316 de 3.367 partidas (9,4%). Layers: RAAS v2 (81), RAAS v1 (70), Invasion v2 (59), Invasion v1 (49).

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
2. Reroll: si en la pantalla no está Oskil River ni ningún mapa del top 5, los jugadores vuelven a sortear con un 60% de probabilidad. Sale una pantalla nueva, una sola vez.
3. Los jugadores votan. Un layer gana con esta probabilidad:

   ```
   P(win) = w(layer) / sum of w on the screen
   w(layer) = share(map) ^ 1.4        (x 0.5 for Invasion)
   ```

   `share` es la cuota de partidas del mapa en el periodo B. Oskil River salió después del periodo B, así que su cuota es la del 2026-12-11 al 2026-12-25. El exponente 1,4 y el factor 0,5 se ajustaron para que el pool "hoy" dé la cuota real de los 3 grandes y del top 5 (mira la línea de comprobación encima de la tabla de resultados).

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
