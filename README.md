[![BloodPkg](https://bloodpkg.org/badge/rbalage/macscope-blood.svg)](https://bloodpkg.org/pkg/rbalage/macscope-blood/)

<div align="center">

<img src="docs/assets/dashboard.png" alt="macscope dashboard — blood theme" width="100%">

<h1>macscope</h1>

<p><strong>The macOS system monitor your terminal deserves — written in <a href="https://blood-lang.org">Blood</a>.</strong></p>

<p>macmon-style bar charts with macOS depth: CPU, GPU and ANE power, thermal sensors, Docker, ports and logs —<br>one 2.2 MB Blood binary. <b>No sudo. No password. No helper.</b></p>

<p>
  <a href="https://rbalage.github.io/macscope-blood/"><b>Product page</b></a> ·
  <a href="#install">Install</a> ·
  <a href="#screenshots">Screenshots</a> ·
  <a href="README.hu.md">Magyar README</a>
</p>

<p>
  <img alt="macOS" src="https://img.shields.io/badge/macOS-Apple%20Silicon%20%7C%20Intel-ff4057?style=flat-square">
  <img alt="Blood" src="https://img.shields.io/badge/Blood-0.0.25-c8192f?style=flat-square">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-5fd38d?style=flat-square">
  <img alt="No sudo" src="https://img.shields.io/badge/sudo-not%20required-ff8a9a?style=flat-square">
  <img alt="Rust to Blood" src="https://img.shields.io/badge/Rust%20%E2%86%92%20Blood-2.2%20MB%20%C2%B7%20%E2%88%9235%25%20binary-ff4057?style=flat-square">
  <img alt="21 themes" src="https://img.shields.io/badge/themes-21%20palettes-c8192f?style=flat-square">
  <a href="https://github.com/rbalage/macscope-blood/releases"><img alt="downloads" src="https://img.shields.io/github/downloads/rbalage/macscope-blood/total?style=flat-square&color=c8192f"></a>
  <img alt="Written in Blood" src="https://raw.githubusercontent.com/build-on-blood/brand-kit/main/bob-brand-kit/badges/written-in-blood.svg">
</p>

</div>

## Blood port vs the Rust original

macscope is a [Blood](https://blood-lang.org) rewrite of [rbalage/macscope](https://github.com/rbalage/macscope)
(Rust + ratatui). Every panel, theme, key binding and collector of the original is here, rebuilt on Blood's
`pkg/tui`, `pkg/terminal` and `pkg/ui` libraries — and it is smaller, lighter and faster.

| | Rust + ratatui (v0.3.1) | Blood port | Δ |
| --- | --- | --- | --- |
| Binary | 3.4 MB | **2.2 MB** | **−35%** |
| Memory (RSS) | 19 MB | **~5 MB** | **−74%** |
| Idle CPU | ~4.2% | **~1% (0.8–1.3%)** | **−76%** |
| Release build | `cargo build --release` | **1.4 s** (`blood build --release`) | — |
| Source | 9,290 lines Rust | **6,966 lines Blood** | **−25%** |
| Tests | `cargo test` | **63 `blood test` cases** | — |
| Palettes | 18 | **21** (3 Blood themes) | **+17%** |
| Motion | — | **shimmer, live-dot beat, critical pulse** (`E`) | new |

Measured on a Mac Studio M4 Max with ~700 processes running.

## Why macscope?

macOS is not Linux: there is no `/proc`, GPU power is hidden behind private frameworks, and most monitors either ask for `sudo` or only show half the picture. macscope brings the btop experience to the Mac without any of that:

- **Rootless power metrics** — CPU / GPU / ANE watts, frequencies, fans and temperatures via [macmon](https://github.com/vladkens/macmon) (IOReport + SMC + IOHID), sampled by a long-lived `macmon pipe` child so the UI never blocks.
- **Macmon-style history bars** — one solid column per sample, fixed axes and softened colors that blend into the chart surface. No noisy grids, no flicker.
- **Nine panels in one window** — dashboard, processes, GPU/ANE, sensors, Docker, services, ports, logs and files.
- **A proper Mac look** — macOS Sonoma palette, SF system colors, traffic-light header, segmented tabs, keycap footer and twenty-one themes, including the three Blood palettes (`blood`, `blood-moon`, `blood-ink`).
- **Subtle motion** — a slow wordmark shimmer, a breathing live dot and a pulse on critical values; toggle with `E` (or `effects = false` in the config).
- **First-run splash** — the hemorrhage drop mark asks once: **"I like it raw"** (Blood effects on) or **"Cook it more"** (effects off, the leanest path). The choice is saved in `~/Library/Application Support/macscope/state.json` and the app starts in the **blood** theme.
- **Keyboard-first** — everything is one key away. `?` opens the full cheat sheet.
- **Small and fast** — a single ~2.2 MB binary, under 1% idle CPU and ~5 MB RSS.

## Screenshots

| Dashboard | Processes |
|:--:|:--:|
| [<img src="docs/assets/dashboard.png" alt="Dashboard">](docs/assets/dashboard.png) | [<img src="docs/assets/processes.png" alt="Processes">](docs/assets/processes.png) |

| Sensors | GPU / ANE |
|:--:|:--:|
| [<img src="docs/assets/sensors.png" alt="Sensors">](docs/assets/sensors.png) | [<img src="docs/assets/gpu.png" alt="GPU / ANE">](docs/assets/gpu.png) |

| Rootless power | Per-core CPU |
|:--:|:--:|
| [<img src="docs/assets/crop-power.png" alt="Rootless power and network cards">](docs/assets/crop-power.png) | [<img src="docs/assets/crop-chart.png" alt="Per-core CPU chart">](docs/assets/crop-chart.png) |

| `blood` | `blood-moon` | `blood-ink` |
|:--:|:--:|:--:|
| [<img src="docs/assets/theme-blood.png" alt="blood theme">](docs/assets/theme-blood.png) | [<img src="docs/assets/theme-blood-moon.png" alt="blood-moon theme">](docs/assets/theme-blood-moon.png) | [<img src="docs/assets/theme-blood-ink.png" alt="blood-ink theme">](docs/assets/theme-blood-ink.png) |

More real screenshots and theme previews: **[rbalage.github.io/macscope-blood](https://rbalage.github.io/macscope-blood/)**.

<a id="install"></a>
## Install

Requires **macOS**. Apple Silicon is required for power/fan metrics; everything else also runs on Intel Macs.
Three ways in:

**One-liner** — installs the Blood toolchain if missing, clones, builds and puts `macscope` in `~/.local/bin`:

```bash
curl -fsSL https://rbalage.github.io/macscope-blood/install.sh | sh
macscope
```

**Prebuilt Apple Silicon binary** ([latest release](https://github.com/rbalage/macscope-blood/releases/latest)) — no toolchain needed:

```bash
curl -LO https://github.com/rbalage/macscope-blood/releases/latest/download/macscope
chmod +x macscope && ./macscope
```

**From source** — needs the Blood toolchain (`curl -fsSL https://blood-lang.org/install.sh | sh`):

```bash
git clone https://github.com/rbalage/macscope-blood.git
cd macscope-blood
blood build --release -o macscope
./macscope
```

Or run it without installing: `blood run`.

The first run creates no daemon and asks for no password. Press `?` for the keymap.

## Rootless by design

The usual way to read power on a Mac is `sudo powermetrics` — a password prompt and a root helper. macscope uses **macmon**, a MIT-licensed Rust library that reads IOReport, SMC and IOHID counters in userspace:

- CPU package, GPU and ANE power
- P/E and GPU frequencies
- fan RPM, average CPU/GPU temperatures
- chip and system power totals

GPU utilization and VRAM still come from `ioreg`, battery state from `pmset`, and PMU sensors from IOKit — also without root. If the sampler is unavailable (e.g. on Intel), the panels show `N/A` with the reason instead of asking for a password.

## Panels

| Panel | What it shows |
|---|---|
| **Dashboard** | KPI cards, CPU + per-core load, memory + pressure + top consumers, network, disk I/O, GPU and top processes |
| **Processes** | PID, user, CPU bar, MEM%, RSS, state and command; sort, filter, inspect, SIGTERM / SIGKILL |
| **GPU / ANE** | utilizations, VRAM, power, frequency, Metal driver and a full-height history |
| **Sensors** | battery, PMU temperatures, fans, thermal and rootless power |
| **Docker** | containers, state, stats, start/stop/restart/delete |
| **Services** | `brew services` + `launchctl`, filtering and Apple-service hiding |
| **Ports** | listening TCP/UDP sockets, process mapping, kill |
| **Logs** | live `log stream`, level, predicate, pause, styled macOS log lines |
| **Files** | volume usage and the biggest directories with a cancellable `du` scan |

## Keys

| Key | Action |
| --- | --- |
| `1`–`9`, `Tab` / `Shift-Tab` | switch tabs |
| `p` / `R` | pause / refresh now |
| `-` / `+` | slower / faster refresh |
| `T` | theme picker (21 palettes, live preview) |
| `B` | chart background: panel / terminal / subtle / dark |
| `E` | effects on / off (shimmer, beat, pulse) |
| `?` | help overlay |
| `q` / `Ctrl-C` | quit |
| `↑↓` / `j k`, `PgUp` `PgDn`, `Home` `End` | move the selection |
| `Enter` | open details (process, container, service, directory) |
| `s` / `o` | processes: sort column / order |
| `/` or `f` | filter (processes, services, ports, logs predicate) |
| `x` | clear the process filter |
| `K` | kill the selected process (`y` = SIGTERM, `x` = SIGKILL) |
| `s` `t` `r` `d` | Docker: start / stop / restart / delete |
| `a` | services: show or hide Apple services |
| `t` | ports: cycle TCP / UDP / all |
| `space` `l` `c` | logs: pause / level / clear |
| `d` `r` `⌫` | files: path prompt / rescan / parent directory |

## Themes

`blood` (default) · `blood-moon` · `blood-ink` · `sonoma` · `sequoia` · `graphite` · `midnight` · `tokyo-night` · `catppuccin` · `gruvbox` · `nord` · `dracula` · `rose-pine` · `kanagawa` · `everforest` · `one-dark` · `solarized-dark` · `amoled` · `amoled-violet` · `amoled-ember` · `mono`

Press `T` anywhere for the live theme picker: `↑`/`↓` (or `j`/`k`) preview instantly, `Enter`/`Esc` keep the selection. The chart surface is independently selectable with `B`; the default `panel` avoids a contrast hole in transparent terminals.

## Configuration

`~/Library/Application Support/macscope/config.toml` — create it with `macscope --init-config`.

```toml
refresh_ms = 1000
theme = "blood"             # blood | blood-moon | blood-ink | sonoma | sequoia | graphite | midnight | tokyo-night | catppuccin | gruvbox | nord | dracula | rose-pine | kanagawa | everforest | one-dark | solarized-dark | amoled | amoled-violet | amoled-ember | mono
chart_bg = "panel"          # panel | terminal | subtle | dark
hide_root_processes = false
log_level = "error"         # error | default | info | debug
log_predicate = ""          # e.g. 'process == "WindowServer"'
files_root = ""             # empty = $HOME
effects = true              # subtle motion (E toggles)
```

Useful CLI flags:

```bash
macscope --tab processes      # start on a specific tab
macscope --theme blood-moon   # theme override
macscope -i 500               # refresh interval in ms
macscope -c ~/my-config.toml  # config file
macscope --init-config        # write an example config and exit
macscope --snapshot           # render one 140x42 frame as plain text and exit
macscope --dump | jq .        # JSON diagnostics
```

## Development

```bash
blood check                         # type-check the whole package
blood test                          # 63 tests (formatting, config, collectors, headless UI renders)
blood build --release -o macscope   # ~1.4 s release build
```

```text
src/
├── main.blood          CLI, snapshot/dump renderers, the TUI loop
├── app.blood           app state, key map, selection, modals, input prompts
├── ui.blood            painter helpers, header/tabs/footer, charts, meters, overlays
├── ui_tabs.blood       the nine tab painters
├── theme.blood         21 palettes + chart backgrounds
├── format.blood        bytes / rates / durations / truncation
├── config.blood        TOML subset parser + example config
├── state.blood         first-run state.json (effects choice)
├── mac/                MacSys extern service (Mach, sysctl, loadavg, uptime) + C shim
├── procs/              process table (Darwin proc_pidinfo + sysctl)
├── collect/            sys, gpu, battery, power, docker, services, ports, logs, files, util
└── tui_tests.blood     headless UI tests on the tui.TestApp harness
```

The suite covers formatting, config parsing, collector parsers (macmon JSON, lsof, pmset, ioreg, du), selection logic and headless renders of every tab and theme through `tui.TestApp`.

## Credits

- Original Rust app: [rbalage/macscope](https://github.com/rbalage/macscope)
- Rootless power: [macmon](https://github.com/vladkens/macmon)
- Language and TUI toolkit: [Blood](https://blood-lang.org)

MIT licensed.
