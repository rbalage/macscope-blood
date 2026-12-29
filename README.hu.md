<div align="center">

<img src="docs/assets/dashboard.png" alt="macscope dashboard — blood téma" width="100%">

<h1>macscope</h1>

<p><strong>A macOS rendszerfigyelő, amit a terminálod megérdemel — <a href="https://blood-lang.org">Blood</a> nyelven írva.</strong></p>

<p>macmon-stílusú oszlopdiagramok macOS mélységgel: CPU, GPU és ANE fogyasztás, hőmérséklet-érzékelők, Docker, portok és logok —<br>egy 2,2 MB-os Blood bináris. <b>Nincs sudo. Nincs jelszó. Nincs helper.</b></p>

<p>
  <a href="https://rbalage.github.io/macscope-blood/"><b>Termékoldal</b></a> ·
  <a href="#telepítés">Telepítés</a> ·
  <a href="#képernyőképek">Képernyőképek</a> ·
  <a href="README.md">English README</a>
</p>

<p>
  <img alt="macOS" src="https://img.shields.io/badge/macOS-Apple%20Silicon%20%7C%20Intel-ff4057?style=flat-square">
  <img alt="Blood" src="https://img.shields.io/badge/Blood-0.0.25-c8192f?style=flat-square">
  <img alt="Licenc" src="https://img.shields.io/badge/license-MIT-5fd38d?style=flat-square">
  <img alt="Nincs sudo" src="https://img.shields.io/badge/sudo-not%20required-ff8a9a?style=flat-square">
  <img alt="Rust → Blood" src="https://img.shields.io/badge/Rust%20%E2%86%92%20Blood-2.2%20MB%20%C2%B7%20%E2%88%9235%25%20binary-ff4057?style=flat-square">
  <img alt="21 téma" src="https://img.shields.io/badge/themes-21%20palettes-c8192f?style=flat-square">
  <a href="https://github.com/rbalage/macscope-blood/releases"><img alt="letöltések" src="https://img.shields.io/github/downloads/rbalage/macscope-blood/total?style=flat-square&color=c8192f"></a>
  <img alt="Written in Blood" src="https://raw.githubusercontent.com/build-on-blood/brand-kit/main/bob-brand-kit/badges/written-in-blood.svg">
</p>

</div>

## Blood port vs az eredeti Rust változat

A macscope az [rbalage/macscope](https://github.com/rbalage/macscope) (Rust + ratatui) [Blood](https://blood-lang.org) átirata.
Az eredeti minden panelje, témája, billentyűkiosztása és gyűjtője itt van, Blood `pkg/tui`,
`pkg/terminal` és `pkg/ui` könyvtárakra építve — kisebb, könnyebb és gyorsabb.

| | Rust + ratatui (v0.3.1) | Blood port | Δ |
| --- | --- | --- | --- |
| Bináris | 3,4 MB | **2,2 MB** | **−35%** |
| Memória (RSS) | 19 MB | **~5 MB** | **−74%** |
| Idle CPU | ~4,2% | **~1% (0,8–1,3%)** | **−76%** |
| Release build | `cargo build --release` | **1,4 s** (`blood build --release`) | — |
| Forrás | 9 290 sor Rust | **6 966 sor Blood** | **−25%** |
| Tesztek | `cargo test` | **63 `blood test` eset** | — |
| Paletták | 18 | **21** (3 Blood téma) | **+17%** |
| Mozgás | — | **shimmer, live-dot beat, kritikus pulzus** (`E`) | új |

Mérve: Mac Studio M4 Max, ~700 futó processzel.

## Miért macscope?

A macOS nem Linux: nincs `/proc`, a GPU-fogyasztás privát keretrendszerek mögött van, és a legtöbb monitor vagy `sudo`-t kér, vagy csak a kép felét mutatja. A macscope a btop élményt hozza a Macre ezek nélkül:

- **Rootless fogyasztásmérés** — CPU / GPU / ANE watt, frekvenciák, ventilátorok és hőmérsékletek a [macmon](https://github.com/vladkens/macmon) segítségével (IOReport + SMC + IOHID), egy hosszú életű `macmon pipe` gyermekfolyamattal, így a UI sosem blokkol.
- **Macmon-stílusú előzmény-oszlopok** — egy tömör oszlop mintánként, fix tengelyek, lágyított színek, amik beleolvadnak a diagram felületébe. Nincs zajos rács, nincs villogás.
- **Kilenc panel egy ablakban** — dashboard, processes, GPU/ANE, sensors, Docker, services, ports, logs, files.
- **Rendes Mac kinézet** — Sonoma paletta, SF rendszerszínek, jelzőlámpás fejléc, szegmentált fülek, keycap lábléc és huszonegy téma, köztük a három Blood paletta (`blood`, `blood-moon`, `blood-ink`).
- **Finom mozgás** — lassú wordmark shimmer, lélegző live dot és pulzus a kritikus értékeken; `E`-vel (vagy `effects = false` a konfigban) kikapcsolható.
- **Első indítási splash** — a hemorrhage csepp egyszer megkérdezi: **„I like it raw"** (Blood effektek be) vagy **„Cook it more"** (effektek ki, a legkisebb fogyasztás). A választ a `~/Library/Application Support/macscope/state.json` tárolja; az app a **blood** témában indul.
- **Billentyűzet-központú** — minden egy gombnyomásra. A `?` mutatja a teljes súgót.
- **Kicsi és gyors** — egyetlen ~2,2 MB-os bináris, 1% alatti idle CPU és ~5 MB RSS.

## Képernyőképek

| Dashboard | Processes |
|:--:|:--:|
| [<img src="docs/assets/dashboard.png" alt="Dashboard">](docs/assets/dashboard.png) | [<img src="docs/assets/processes.png" alt="Processes">](docs/assets/processes.png) |

| Sensors | GPU / ANE |
|:--:|:--:|
| [<img src="docs/assets/sensors.png" alt="Sensors">](docs/assets/sensors.png) | [<img src="docs/assets/gpu.png" alt="GPU / ANE">](docs/assets/gpu.png) |

| Rootless fogyasztás | Magonkénti CPU |
|:--:|:--:|
| [<img src="docs/assets/crop-power.png" alt="Power és NET kártyák">](docs/assets/crop-power.png) | [<img src="docs/assets/crop-chart.png" alt="CPU diagram">](docs/assets/crop-chart.png) |

| `blood` | `blood-moon` | `blood-ink` |
|:--:|:--:|:--:|
| [<img src="docs/assets/theme-blood.png" alt="blood téma">](docs/assets/theme-blood.png) | [<img src="docs/assets/theme-blood-moon.png" alt="blood-moon téma">](docs/assets/theme-blood-moon.png) | [<img src="docs/assets/theme-blood-ink.png" alt="blood-ink téma">](docs/assets/theme-blood-ink.png) |

További valódi képernyőképek és témák: **[rbalage.github.io/macscope-blood](https://rbalage.github.io/macscope-blood/)**.

<a id="telepítés"></a>
## Telepítés

**macOS** szükséges. Apple Silicon kell a fogyasztás/ventilátor adatokhoz; minden más Intel Macen is működik.
Három út:

**Egy soros** — telepíti a Blood toolchaint ha kell, klónoz, fordít és a `~/.local/bin`-be teszi a `macscope`-ot:

```bash
curl -fsSL https://rbalage.github.io/macscope-blood/install.sh | sh
macscope
```

**Előre fordított Apple Silicon bináris** ([latest release](https://github.com/rbalage/macscope-blood/releases/latest)) — toolchain nem kell:

```bash
curl -LO https://github.com/rbalage/macscope-blood/releases/latest/download/macscope
chmod +x macscope && ./macscope
```

**Forrásból** — Blood toolchain kell (`curl -fsSL https://blood-lang.org/install.sh | sh`):

```bash
git clone https://github.com/rbalage/macscope-blood.git
cd macscope-blood
blood build --release -o macscope
./macscope
```

Vagy telepítés nélkül: `blood run`.

Az első futás nem indít daemont és nem kér jelszót. A `?` mutatja a billentyűkiosztást.

## Rootless by design

A szokásos módja a Mac fogyasztásának kiolvasására a `sudo powermetrics` — jelszókérés és root helper. A macscope a **macmon**-t használja, egy MIT licencű Rust könyvtárat, ami IOReport, SMC és IOHID számlálókat olvas userspace-ben:

- CPU package, GPU és ANE fogyasztás
- P/E és GPU frekvenciák
- ventilátor RPM, átlagos CPU/GPU hőmérséklet
- chip és rendszer összfogyasztás

A GPU kihasználtság és a VRAM az `ioreg`-ből, az akku állapot a `pmset`-ből, a PMU érzékelők az IOKit-ből jönnek — szintén root nélkül. Ha a mintavevő nem elérhető (pl. Intel), a panelek `N/A`-t mutatnak az okkal, nem jelszót kérnek.

## Panelek

| Panel | Mit mutat |
|---|---|
| **Dashboard** | KPI kártyák, CPU + magonkénti terhelés, memória + pressure + legnagyobb fogyasztók, hálózat, lemez I/O, GPU és top processek |
| **Processes** | PID, user, CPU sáv, MEM%, RSS, állapot és parancs; rendezés, szűrés, részletek, SIGTERM / SIGKILL |
| **GPU / ANE** | kihasználtságok, VRAM, fogyasztás, frekvencia, Metal driver és teljes magasságú előzmény |
| **Sensors** | akku, PMU hőmérsékletek, ventilátorok, thermal és rootless fogyasztás |
| **Docker** | konténerek, állapot, statisztikák, start/stop/restart/törlés |
| **Services** | `brew services` + `launchctl`, szűrés és Apple service-ek rejtése |
| **Ports** | figyelő TCP/UDP socketek, process mapping, kill |
| **Logs** | élő `log stream`, szint, predikátum, szünet, stílusos macOS log sorok |
| **Files** | kötet-kihasználtság és a legnagyobb könyvtárak megszakítható `du` szkennel |

## Billentyűk

| Gomb | Művelet |
| --- | --- |
| `1`–`9`, `Tab` / `Shift-Tab` | fülváltás |
| `p` / `R` | szünet / azonnali frissítés |
| `-` / `+` | lassabb / gyorsabb frissítés |
| `T` | témaválasztó (21 paletta, élő előnézet) |
| `B` | diagram háttér: panel / terminal / subtle / dark |
| `E` | effektek be / ki (shimmer, beat, pulzus) |
| `?` | súgó |
| `q` / `Ctrl-C` | kilépés |
| `↑↓` / `j k`, `PgUp` `PgDn`, `Home` `End` | mozgás |
| `Enter` | részletek (process, konténer, service, könyvtár) |
| `s` / `o` | processes: rendezési oszlop / irány |
| `/` vagy `f` | szűrés (processek, service-ek, portok, log predikátum) |
| `x` | process szűrő törlése |
| `K` | kijelölt process leállítása (`y` = SIGTERM, `x` = SIGKILL) |
| `s` `t` `r` `d` | Docker: start / stop / restart / törlés |
| `a` | services: Apple service-ek mutatása/rejtése |
| `t` | ports: TCP / UDP / összes |
| `space` `l` `c` | logs: szünet / szint / törlés |
| `d` `r` `⌫` | files: útvonal prompt / újraszkennelés / szülőkönyvtár |

## Témák

`blood` (alapértelmezett) · `blood-moon` · `blood-ink` · `sonoma` · `sequoia` · `graphite` · `midnight` · `tokyo-night` · `catppuccin` · `gruvbox` · `nord` · `dracula` · `rose-pine` · `kanagawa` · `everforest` · `one-dark` · `solarized-dark` · `amoled` · `amoled-violet` · `amoled-ember` · `mono`

Bárhol nyomd meg a `T`-t az élő témaválasztóhoz: `↑`/`↓` (vagy `j`/`k`) azonnal előnézet, `Enter`/`Esc` megtartja. A diagram felülete a `B`-vel külön állítható; az alapértelmezett `panel` elkerüli a kontraszt-lyukat átlátszó terminálokban.

## Konfiguráció

`~/Library/Application Support/macscope/config.toml` — a `macscope --init-config` írja meg.

```toml
refresh_ms = 1000
theme = "blood"             # blood | blood-moon | blood-ink | sonoma | sequoia | graphite | midnight | tokyo-night | catppuccin | gruvbox | nord | dracula | rose-pine | kanagawa | everforest | one-dark | solarized-dark | amoled | amoled-violet | amoled-ember | mono
chart_bg = "panel"          # panel | terminal | subtle | dark
hide_root_processes = false
log_level = "error"         # error | default | info | debug
log_predicate = ""          # pl. 'process == "WindowServer"'
files_root = ""             # üres = $HOME
effects = true              # finom mozgás (E kapcsolja)
```

Hasznos CLI flagek:

```bash
macscope --tab processes      # adott fülön indul
macscope --theme blood-moon   # téma felülírása
macscope -i 500               # frissítési idő ms-ban
macscope -c ~/my-config.toml  # konfigfájl
macscope --init-config        # példa konfig írása és kilépés
macscope --snapshot           # egy 140x42-es képkocka sima szövegként, majd kilép
macscope --dump | jq .        # JSON diagnosztika
```

## Fejlesztés

```bash
blood check                         # a teljes csomag típusellenőrzése
blood test                          # 63 teszt (formázás, konfig, gyűjtők, headless UI renderelés)
blood build --release -o macscope   # ~1,4 s-os release build
```

```text
src/
├── main.blood          CLI, snapshot/dump rendererek, a TUI ciklus
├── app.blood           app állapot, billentyűtérkép, kijelölés, modálok, input promptok
├── ui.blood            festő segédek, fejléc/fülek/lábléc, diagramok, méterek, overlay-ek
├── ui_tabs.blood       a kilenc fül festője
├── theme.blood         21 paletta + diagram hátterek
├── format.blood        bájt / ráta / időtartam / csonkítás
├── config.blood        TOML részhalmaz parser + példa konfig
├── state.blood         első indítási state.json (effekt választás)
├── mac/                MacSys extern service (Mach, sysctl, loadavg, uptime) + C shim
├── procs/              process tábla (Darwin proc_pidinfo + sysctl)
├── collect/            sys, gpu, battery, power, docker, services, ports, logs, files, util
└── tui_tests.blood     headless UI tesztek a tui.TestApp harnessen
```

A tesztcsomag lefedi a formázást, a konfig parsert, a gyűjtők parsereit (macmon JSON, lsof, pmset, ioreg, du), a kijelölési logikát és minden fül és téma headless renderelését `tui.TestApp`-pel.

## Köszönet

- Eredeti Rust app: [rbalage/macscope](https://github.com/rbalage/macscope)
- Rootless fogyasztás: [macmon](https://github.com/vladkens/macmon)
- Nyelv és TUI toolkit: [Blood](https://blood-lang.org)

MIT licenc.
