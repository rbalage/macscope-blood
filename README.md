# macscope — Blood port

**The macOS system monitor your terminal deserves — now written in [Blood](https://blood-lang.org).**

macmon-style bar charts with macOS depth: CPU, GPU and ANE power, thermal sensors, Docker, ports and logs —
one fast native binary. **No sudo. No password. No helper.**

This repository is the Blood rewrite of [rbalage/macscope](https://github.com/rbalage/macscope) (Rust + ratatui).
Every panel, theme, key binding and collector of the original is here, rebuilt on Blood's `pkg/tui`,
`pkg/terminal` and `pkg/ui` libraries.

## Blood port vs the Rust original

| | Rust + ratatui (v0.3.1) | Blood port | Δ |
| --- | --- | --- | --- |
| Binary | 3.4 MB | **2.2 MB** | **−35%** |
| Memory (RSS) | 19 MB | **~5 MB** | **−74%** |
| Idle CPU | ~4.2% | **~1% (0.8–1.3%)** | **−76%** |
| Release build | `cargo build --release` | **1.4 s** (`blood build --release`) | — |
| Source | 9,290 lines Rust | **6,966 lines Blood** | **−25%** |
| Tests | `cargo test` | **58 `blood test` cases** | — |
| Palettes | 18 | **21** (3 Blood themes) | **+17%** |
| Motion | — | **shimmer, live-dot beat, critical pulse** (`E`) | new |

Measured on a Mac Studio M4 Max with ~700 processes running.

## Why macscope?

- **Rootless power metrics** — CPU / GPU / ANE watts, frequencies, fans and temperatures via
  [macmon](https://github.com/vladkens/macmon) (IOReport + SMC + IOHID), sampled by a long-lived
  `macmon pipe` child so the UI never blocks.
- **Macmon-style history bars** — one solid column per sample, fixed axes and softened colors that blend
  into the chart surface. No noisy grids, no flicker.
- **Nine panels in one window** — dashboard, processes, GPU/ANE, sensors, Docker, services, ports, logs, files.
- **A proper Mac look** — macOS Sonoma palette, SF system colors, traffic-light header, segmented tabs,
  keycap footer and twenty-one themes, including the three Blood palettes (`blood`, `blood-moon`, `blood-ink`).
- **Subtle motion** — a slow wordmark shimmer, a breathing live dot and a pulse on critical values;
  toggle with `E` (or `effects = false` in the config).
- **First-run splash** — the hemorrhage drop mark asks once: **"I like it raw"** (Blood effects on) or
  **"Cook it more"** (effects off, the leanest path). The choice is saved in
  `~/Library/Application Support/macscope/state.json` and the app starts in the **blood** theme.
- **Keyboard-first** — everything is one key away. `?` opens the full cheat sheet.
- **Small and fast** — a single ~2.2 MB binary, under 1% idle CPU and ~5 MB RSS.

## Install

Requires macOS. Apple Silicon is required for power/fan metrics; everything else also runs on Intel Macs.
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


Other entry points:

```bash
./macscope --snapshot                 # render one 140x42 frame as plain text and exit
./macscope --dump                     # print one JSON snapshot and exit
./macscope --tab gpu                  # start on a specific tab
./macscope --theme tokyo-night        # theme override
./macscope -i 500                     # refresh interval in ms
./macscope -c ~/my-config.toml        # config file
./macscope --init-config              # write an example config and exit
```

The first run creates no daemon and asks for no password. Press `?` for the keymap.

## Keys

| Key | Action |
| --- | --- |
| `1`–`9`, `Tab` / `Shift-Tab` | switch tabs |
| `p` / `R` | pause / refresh now |
| `-` / `+` | slower / faster refresh |
| `T` | theme picker (18 palettes, live preview) |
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

## Config

`~/Library/Application Support/macscope/config.toml` (written by `--init-config`):

```toml
refresh_ms = 1000
theme = "blood"             # sonoma | sequoia | graphite | midnight | tokyo-night | catppuccin | gruvbox | nord | dracula | rose-pine | kanagawa | everforest | one-dark | solarized-dark | amoled | amoled-violet | amoled-ember | mono
chart_bg = "panel"          # panel | terminal | subtle | dark
hide_root_processes = false
log_level = "error"         # error | default | info | debug
log_predicate = ""          # e.g. 'process == "WindowServer"'
files_root = ""             # empty = $HOME
effects = true              # subtle motion (E toggles)
```

## Layout

```
src/
  main.blood            CLI, snapshot/dump renderers, the TUI loop
  app.blood             app state, key map, selection, modals, input prompts
  ui.blood              painter helpers, header/tabs/footer, charts, meters, overlays
  ui_tabs.blood         the nine tab painters
  theme.blood           21 palettes + chart backgrounds
  format.blood          bytes / rates / durations / truncation
  config.blood          TOML subset parser + example config
  mac/sys.blood         MacSys extern service (Mach, sysctl, loadavg, uptime)
  mac/sys_shim.c        the C shim behind MacSys
  procs/                process table (Darwin proc_pidinfo + sysctl)
  collect/              sys, gpu, battery, power, docker, services, ports, logs, files, util
  tui_tests.blood       headless UI tests on the tui.TestApp harness
```

## Tests

```bash
blood check
blood test
```

The suite covers formatting, config parsing, collector parsers (macmon JSON, lsof, pmset, ioreg, du),
selection logic and headless renders of every tab and theme through `tui.TestApp`.

## Credits

- Original Rust app: [rbalage/macscope](https://github.com/rbalage/macscope)
- Rootless power: [macmon](https://github.com/vladkens/macmon)
- Language and TUI toolkit: [Blood](https://blood-lang.org)

MIT licensed.
