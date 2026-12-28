# macscope — Blood port

**A macOS rendszerfigyelő, amit a terminálod megérdemel — [Blood](https://blood-lang.org) nyelven újraírva.**

macmon-stílusú oszlopdiagramok macOS mélységgel: CPU, GPU és ANE fogyasztás, hőmérséklet-érzékelők,
Docker, portok és logok — egyetlen gyors natív binárisban. **Nincs sudo. Nincs jelszó. Nincs helper.**

Ez a repó az [rbalage/macscope](https://github.com/rbalage/macscope) (Rust + ratatui) Blood átirata.
Az eredeti minden panelje, témája, billentyűkiosztása és gyűjtője itt van, Blood `pkg/tui`,
`pkg/terminal` és `pkg/ui` könyvtárakra építve.

## Blood port vs az eredeti Rust változat

| | Rust + ratatui (v0.3.1) | Blood port | Δ |
| --- | --- | --- | --- |
| Bináris | 3,4 MB | **2,2 MB** | **−35%** |
| Memória (RSS) | 19 MB | **~5 MB** | **−74%** |
| Idle CPU | ~4,2% | **~1% (0,8–1,3%)** | **−76%** |
| Release build | `cargo build --release` | **1,4 s** (`blood build --release`) | — |
| Forrás | 9 290 sor Rust | **6 966 sor Blood** | **−25%** |
| Tesztek | `cargo test` | **58 `blood test` eset** | — |
| Paletták | 18 | **21** (3 Blood téma) | **+17%** |
| Mozgás | — | **shimmer, live-dot beat, kritikus pulzus** (`E`) | új |

Mérve: Mac Studio M4 Max, ~700 futó processzel.

## Miért macscope?

- **Rootless fogyasztásmérés** — CPU / GPU / ANE watt, frekvenciák, ventilátorok és hőmérsékletek a
  [macmon](https://github.com/vladkens/macmon) segítségével (IOReport + SMC + IOHID), egy hosszú életű
  `macmon pipe` gyermekfolyamattal, így a UI sosem blokkol.
- **Macmon-stílusú előzmény-oszlopok** — egy tömör oszlop mintánként, fix tengelyek, lágyított színek.
- **Kilenc panel egy ablakban** — dashboard, processes, GPU/ANE, sensors, Docker, services, ports, logs, files.
- **Rendes Mac kinézet** — Sonoma paletta, SF rendszerszínek, jelzőlámpás fejléc, szegmentált fülek,
  keycap lábléc és huszonegy téma, köztük a három Blood paletta (`blood`, `blood-moon`, `blood-ink`).
- **Finom mozgás** — lassú wordmark shimmer, lélegző live dot és pulzus a kritikus értékeken;
  `E`-vel (vagy `effects = false` a konfigban) kikapcsolható.
- **Első indítási splash** — a hemorrhage csepp egyszer megkérdezi: **„I like it raw"** (Blood effektek be)
  vagy **„Cook it more"** (effektek ki, a legkisebb fogyasztás). A választ a
  `~/Library/Application Support/macscope/state.json` tárolja; az app a **blood** témában indul.
- **Billentyűzet-központú** — minden egy gombnyomásra. A `?` mutatja a teljes súgót.
- **Kicsi és gyors** — egyetlen ~2,2 MB-os bináris, 1% alatti idle CPU és ~5 MB RSS.

## Telepítés

macOS szükséges. Apple Silicon kell a fogyasztás/ventilátor adatokhoz; minden más Intel Macen is működik.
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


További belépési pontok:

```bash
./macscope --snapshot                 # egy 140x42-es képkocka sima szövegként, majd kilép
./macscope --dump                     # egy JSON pillanatkép, majd kilép
./macscope --tab gpu                  # adott fülön indul
./macscope --theme tokyo-night        # téma felülírása
./macscope -i 500                     # frissítési idő ms-ban
./macscope -c ~/my-config.toml        # konfigfájl
./macscope --init-config              # példa konfig írása és kilépés
```

Az első futás nem indít daemont és nem kér jelszót. A `?` mutatja a billentyűkiosztást.

## Billentyűk

| Gomb | Művelet |
| --- | --- |
| `1`–`9`, `Tab` / `Shift-Tab` | fülváltás |
| `p` / `R` | szünet / azonnali frissítés |
| `-` / `+` | lassabb / gyorsabb frissítés |
| `T` | témaválasztó (18 paletta, élő előnézet) |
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

## Konfiguráció

`~/Library/Application Support/macscope/config.toml` (a `--init-config` írja meg):

```toml
refresh_ms = 1000
theme = "blood"             # sonoma | sequoia | graphite | midnight | tokyo-night | catppuccin | gruvbox | nord | dracula | rose-pine | kanagawa | everforest | one-dark | solarized-dark | amoled | amoled-violet | amoled-ember | mono
chart_bg = "panel"          # panel | terminal | subtle | dark
hide_root_processes = false
log_level = "error"         # error | default | info | debug
log_predicate = ""          # pl. 'process == "WindowServer"'
files_root = ""             # üres = $HOME
effects = true              # finom mozgás (E kapcsolja)
```

## Felépítés

```
src/
  main.blood            CLI, snapshot/dump rendererek, a TUI ciklus
  app.blood             app állapot, billentyűtérkép, kijelölés, modálok, input promptok
  ui.blood              festő segédek, fejléc/fülek/lábléc, diagramok, méterek, overlay-ek
  ui_tabs.blood         a kilenc fül festője
  theme.blood           21 paletta + diagram hátterek
  format.blood          bájt / ráta / időtartam / csonkítás
  config.blood          TOML részhalmaz parser + példa konfig
  mac/sys.blood         MacSys extern service (Mach, sysctl, loadavg, uptime)
  mac/sys_shim.c        a MacSys mögötti C shim
  procs/                process tábla (Darwin proc_pidinfo + sysctl)
  collect/              sys, gpu, battery, power, docker, services, ports, logs, files, util
  tui_tests.blood       headless UI tesztek a tui.TestApp harnessen
```

## Tesztek

```bash
blood check
blood test
```

A tesztcsomag lefedi a formázást, a konfig parsert, a gyűjtők parsereit (macmon JSON, lsof, pmset,
ioreg, du), a kijelölési logikát és minden fül és téma headless renderelését `tui.TestApp`-pel.

## Köszönet

- Eredeti Rust app: [rbalage/macscope](https://github.com/rbalage/macscope)
- Rootless fogyasztás: [macmon](https://github.com/vladkens/macmon)
- Nyelv és TUI toolkit: [Blood](https://blood-lang.org)

MIT licenc.
