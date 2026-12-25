<div align="center">

<img src="assets/logo.svg" alt="A red blood drop" width="96">

# Awesome Blood

**A curated list of projects, libraries, tools and resources for the [Blood programming language](https://blood-lang.org).**

[Website](https://useblood.dev) · [Contents](#contents) · [Contribute](#contributing) · [Blood on GitHub](https://github.com/anomalyco/blood)

</div>

Blood is a systems programming language by [Anomaly](https://anoma.ly) that compiles to native code and WebAssembly. It checks ownership at compile time without a garbage collector, lets functions declare the services they use (so tests can replace the file system, clock or network), and ships with incremental checking, property-based testing and a large standard library.

> [!WARNING]
> Blood is pre-alpha and changes without backward compatibility. Its own cryptography and TLS are unaudited. Community projects here are independent of Anomaly; check each one before you depend on it.

Every entry links to a public source. Projects in the list contain Blood code, checked by looking for `.blood` files in the repository. 91 projects and resources so far, plus videos.

## Featured

- [Blood Native](https://github.com/erkamyaman/blood-native) - Write iOS and Android apps in Blood that render real native views through React Native's Fabric, run with Expo. ([video](https://x.com/erkamyaman_ng/status/2135994546345374146))
- [BloodQL](https://github.com/UrosNikolic/bloodql) - Open-source database GUI for PostgreSQL, MySQL, SQLite and ClickHouse on macOS and Linux. ([demo](https://bloodql.com), [video](https://x.com/heyuros/status/2136218581457310039))
- [HexEngine](https://github.com/abdelkareemkobo/hexengine) - Local LLM and speech inference for Snapdragon NPUs with a Blood core. Research project; a legacy C host remains in the repo. ([video](https://x.com/Elkhatebai/status/2136194027234218401))
- [handoff](https://github.com/Mrgon134/handoff) - Local CLI that turns a Claude Code, Codex CLI or OpenCode session plus git state into a handoff brief for the next agent. ([video](https://x.com/MrGon134/status/2136342483097575866))

## Contents

- [🩸 Official](#-official)
- [📚 Learning](#-learning)
- [🎬 Videos](#-videos)
- [🗂️ Directories and Trackers](#️-directories-and-trackers)
- [✍️ Editor and IDE Support](#️-editor-and-ide-support)
- [📦 Build, Packaging and Toolchains](#-build-packaging-and-toolchains)
- [🔧 Command-Line Tools](#-command-line-tools)
- [🤖 AI and Agents](#-ai-and-agents)
- [🖥️ Terminal and TUI](#️-terminal-and-tui)
- [🪟 Desktop Apps and GUI](#-desktop-apps-and-gui)
- [📱 Mobile](#-mobile)
- [🌐 Web and Servers](#-web-and-servers)
- [🗄️ Databases and Storage](#️-databases-and-storage)
- [📡 Networking, Protocols and SDKs](#-networking-protocols-and-sdks)
- [🧾 Data Formats and Parsing](#-data-formats-and-parsing)
- [🎨 Graphics, GPU and Rendering](#-graphics-gpu-and-rendering)
- [🎮 Games and Game Engines](#-games-and-game-engines)
- [🎧 Audio, Video and Media](#-audio-video-and-media)
- [🍎 OS and Platform Integration](#-os-and-platform-integration)
- [⚙️ Systems, Runtimes and Emulators](#️-systems-runtimes-and-emulators)
- [🔬 Science, Math and Data](#-science-math-and-data)
- [🔐 Security](#-security)
- [🧩 Libraries and Utilities](#-libraries-and-utilities)
- [Contributing](#contributing)

## 🩸 Official

_The language, its toolchain and the resources maintained by Anomaly._

- [Blood](https://github.com/anomalyco/blood) - The language repository: self-hosting compiler, standard library, first-party packages, apps, editor support and docs.
- [blood-lang.org](https://blood-lang.org) - Official website with the install command, feature overview and links.
- [Releases](https://github.com/anomalyco/blood/releases) - Prebuilt toolchains for macOS arm64, Linux x86-64 and Linux arm64, with SHA256SUMS.
- [Guide](https://github.com/anomalyco/blood/blob/dev/docs/guide/README.md) - The official guide: language, ownership, effects, testing, packages, FFI, concurrency, UI and performance.
- [Examples](https://github.com/anomalyco/blood/blob/dev/examples/README.md) - Small programs from the language repository.
- [Agent skill](https://github.com/anomalyco/blood/blob/dev/skills/blood/SKILL.md) - Instructions for coding agents: syntax to write, std signatures, pitfalls and the CLI.
- [Editor support](https://github.com/anomalyco/blood/blob/dev/editors/README.md) - Official setup for VS Code, Zed, Neovim and Sublime Text, using the built-in language server.
- [Discord](https://discord.gg/blood-lang) - Community server linked from blood-lang.org.
- [tree-sitter-blood](https://github.com/anomalyco/tree-sitter-blood) - Tree-sitter grammar for Blood, a generated parser mirror.
- [blood-benchmarks](https://github.com/anomalyco/blood-benchmarks) - Benchmark suite comparing Blood with Rust, C, C++, Go and Zig, with the code to reproduce it.
- [thorn](https://github.com/anomalyco/thorn) - Package manager and build system with JavaScript recipes, written in Blood.
- [thorn-packages](https://github.com/anomalyco/thorn-packages) - The default package registry for thorn.
- [bpack](https://github.com/anomalyco/bpack) - Builds Linux OCI images from Dockerfiles without Docker, BuildKit or a daemon.
- [casket](https://github.com/anomalyco/casket) - Native build isolation for Linux and macOS.
- [blood-watch](https://github.com/anomalyco/blood-watch) - Tracks public Blood repositories on GitHub. Written in Blood.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 📚 Learning

_Courses, books, guides and runnable examples for learning Blood._

- [Blood by Example](https://github.com/Auhely/blood-by-example) - Runnable examples, tests and exercises in English and Spanish.
- [blood-samples](https://github.com/closetheloop-dev/blood-samples) - Sample programs aimed at TypeScript and Rust developers.
- [bloodlings](https://github.com/mcncl/bloodlings) - Small exercises for learning Blood step by step.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🎬 Videos

_Project demos and reviews of the language. Claims made in videos are the creators' own._

- [Blood Native demo](https://x.com/erkamyaman_ng/status/2135994546345374146) - Launch video for Blood Native by its author.
- [BloodQL demo](https://x.com/heyuros/status/2136218581457310039) - Launch video for BloodQL by its author.
- [HexEngine demo](https://x.com/Elkhatebai/status/2136194027234218401) - Author's video of HexEngine running local inference on Snapdragon hardware.
- [handoff demo](https://x.com/MrGon134/status/2136342483097575866) - Author's introduction to handoff.
- [Blood Programming Language Tested: 13x Faster, or a Tie?](https://www.youtube.com/watch?v=cGYjkdwOkx4) - Language review by Eigen Panda. Its benchmark results are the reviewer's own.
- [Is This The New Rust? Blood Language First Look](https://www.youtube.com/watch?v=kSsBdt8bqr8) - First-look review by WEBdoze. Its benchmark results are the reviewer's own.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🗂️ Directories and Trackers

_Other places that index Blood projects._

- [bloodbank](https://github.com/consolelabs/bloodbank) - Directory of Blood packages, each installed and type-checked.
- [Made with Blood](https://madewithblood.com) - Independent community directory with project pages, votes and live demos.
- [madewithblood-cli](https://github.com/Versatly/madewithblood-cli) - Blood CLI for the Made with Blood directory.
- [Necronomicon](https://github.com/sxnzs/necronomicon) - Live tracker that ranks Blood projects and serves them over MCP. Written in Blood.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## ✍️ Editor and IDE Support

_Syntax highlighting, language servers, formatters and editor plugins._

- [Fleam Code Editor](https://github.com/anartz/Blood-Ide) - Native code editor for Blood with autocompletion, inline errors and one-key check, test and run.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 📦 Build, Packaging and Toolchains

_Package managers, Nix, Bazel, installers, CI helpers and release tooling._

- [blood-nix (grisetio)](https://github.com/grisetio/blood-nix) - Nix packages, modules, templates and a hermetic builder for Blood.
- [blood-nix (polyvariant)](https://github.com/polyvariant/blood-nix) - Nix packaging for Blood applications.
- [blood.nix](https://github.com/sakompella/blood.nix) - Nix packaging for Blood and buildBloodPackage for Blood projects.
- [bpip](https://github.com/tryalan-ai/bpip) - Drop-in pip implementation shipped as a native binary.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🔧 Command-Line Tools

_Everyday CLI tools written in Blood._

- [bbat](https://github.com/anomalyco/blood/tree/dev/apps/bbat) `official` - A cat clone with syntax highlighting and Git change markers.
- [bcsv](https://github.com/anomalyco/blood/tree/dev/apps/bcsv) `official` - Filters, selects, slices and summarizes CSV and TSV files.
- [bdu](https://github.com/anomalyco/blood/tree/dev/apps/bdu) `official` - Interactive and scriptable disk usage analyzer.
- [bgrep](https://github.com/anomalyco/blood/tree/dev/apps/bgrep) `official` - Recursive search that prints matches in a ripgrep-style format.
- [bmd](https://github.com/anomalyco/blood/tree/dev/apps/bmd) `official` - Renders Markdown to a styled terminal document or semantic HTML.
- [baoc](https://github.com/WillCraig/baoc) - Fetches Advent of Code puzzles and submits answers from your shell. ([demo](https://willcraig.github.io/baoc/))
- [bliggity](https://github.com/Den1zzDev/bliggity) - Unofficial rewrite of ziggity with subprocess-free Git reads.
- [paint2blood](https://github.com/haalp/paint2blood) - Ports Python, Go, TypeScript and Rust code to Blood and checks the result against the original.
- [Undermind](https://github.com/eznix86/undermind) - Runs a Procfile and cron jobs from one binary on Linux, macOS and in containers.
- [uq](https://github.com/kaumnen/uq) - Command-line processor for YAML, JSON, XML, TOML and more.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🤖 AI and Agents

_Coding agents, MCP servers, model inference and tools built for AI agents._

- [argos](https://github.com/ribelo/argos) - Headless virtual Wayland window manager for AI agents, built on bwl.
- [b3code](https://github.com/maria-rcks/b3code) - T3 Code rewritten in Blood.
- [bctx](https://github.com/saadel/bctx) - Local codebase context engine and MCP server for coding agents, backed by SQLite FTS5.
- [blood-computer-use](https://github.com/robzilla1738/blood-computer-use) - Lets AI agents use Mac apps in the background: MCP server, CLI, C library and Blood package.
- [blood-mcp](https://github.com/AndreaGriffiths11/blood-mcp) - An MCP server written in Blood.
- [bloodborne](https://github.com/sxnzs/bloodborne) - A Blood fork of the Pi coding agent.
- [handoff](https://github.com/Mrgon134/handoff) - Local CLI that turns a Claude Code, Codex CLI or OpenCode session plus git state into a handoff brief for the next agent. ([video](https://x.com/MrGon134/status/2136342483097575866))
- [HexEngine](https://github.com/abdelkareemkobo/hexengine) - Local LLM and speech inference for Snapdragon NPUs with a Blood core. Research project; a legacy C host remains in the repo. ([video](https://x.com/Elkhatebai/status/2136194027234218401))

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🖥️ Terminal and TUI

_Terminal UI libraries, terminal emulators and terminal apps._

- [bterm](https://github.com/anomalyco/blood/tree/dev/apps/bterm) `official` - Desktop terminal built with Blood's own UI toolkit.
- [batatui](https://github.com/orhun/batatui) - Terminal UI library, a rewrite of Ratatui.
- [Blood Pressure](https://github.com/fedeya/blood-pressure) - Turns CPU load into a beating heart in your terminal; it flatlines when the process exits.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🪟 Desktop Apps and GUI

_Native desktop apps and GUI frameworks._

- [bludcord](https://github.com/binoverfl0w/bludcord) - A Discord client written in Blood. ([demo](https://binoverfl0w.github.io/bludcord/))
- [clottr](https://github.com/maria-rcks/clottr) - Small screenshot tool for the Mac.
- [oxy](https://github.com/mysbryce/oxy) - Lightweight cross-platform desktop application framework.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 📱 Mobile

_iOS and Android apps and frameworks._

- [Blood Native](https://github.com/erkamyaman/blood-native) - Write iOS and Android apps in Blood that render real native views through React Native's Fabric, run with Expo. ([video](https://x.com/erkamyaman_ng/status/2135994546345374146))
- [vein (atresnjo)](https://github.com/atresnjo/vein) - Write apps in Blood and get real UIKit and AppKit views on iPhone and Mac.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🌐 Web and Servers

_Web frameworks, servers, runtimes and browser apps._

- [BLADE](https://github.com/ryuzcorp/blade) - Proof-of-concept Durable Objects runtime that runs JavaScript and TypeScript apps with KV, queues and cron.
- [blood-oath (baronunread)](https://github.com/baronunread/blood-oath) - Accounts and sign-in for Blood apps.
- [blood-react-compiler](https://github.com/saadel/blood-react-compiler) - Auto-memoizing TSX/JSX React compiler, native and WebAssembly. ([demo](https://saadel.dev/brc/))
- [Bloodboard](https://github.com/dennist12/bloodboard) - Small kanban board with server-rendered HTML and SQLite.
- [hyper-blood](https://github.com/tunnckoCoreHQ/hyper-blood) - Define an API once and get the server, OpenAPI, MCP tools, auth, a CLI and typed clients.
- [vein (ferdiunal)](https://github.com/ferdiunal/vein) - Web framework written in Blood.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🗄️ Databases and Storage

_Database engines, clients, ORMs, query builders and GUIs._

- [BloodDB](https://github.com/0xkernveil/BloodDB) - Single-file versioned database with branches, three-way merge and vector search, aimed at local data and agent memory.
- [BloodQL](https://github.com/UrosNikolic/bloodql) - Open-source database GUI for PostgreSQL, MySQL, SQLite and ClickHouse on macOS and Linux. ([demo](https://bloodql.com), [video](https://x.com/heyuros/status/2136218581457310039))
- [iceblood](https://github.com/nicosuave/iceblood) - Apache Iceberg-native analytics engine.
- [mongo.blood](https://github.com/infinitytmbots/mongo.blood) - MongoDB client. ([demo](https://mongo.bloodpkgs.org/))
- [spatter](https://github.com/rvcas/spatter) - Drizzle-style type-safe SQL query builder.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 📡 Networking, Protocols and SDKs

_Protocol implementations, API clients, bots and cloud SDKs._

- [blood-aws (guizmaii)](https://github.com/guizmaii-opensource/blood-aws) - Unofficial AWS SDK generated from AWS Smithy models.
- [blood-transfusion](https://github.com/robzilla1738/blood-transfusion) - End-to-end encrypted file transfer between two computers using a short code.
- [discord.blood](https://github.com/infinitytmbots/discord.blood) - Discord bot library with slash commands, components, typed events, sharding and offline testing. ([demo](https://discord.bloodpkgs.org/))
- [vitals](https://github.com/cabrinha/vitals) - OpenTelemetry traces, metrics and logs over OTLP/HTTP.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🧾 Data Formats and Parsing

_Parsers, encoders and validators for data and document formats._

- [bson.blood](https://github.com/infinitytmbots/bson.blood) - MongoDB BSON and Extended JSON. ([demo](https://bson.bloodpkgs.org/))
- [bsoup](https://github.com/dallas-ng/bsoup) - Beautiful Soup port that parses, searches, edits and prints broken HTML, plus RSS and Atom. ([demo](https://bsoup.dallasng.me/))

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🎨 Graphics, GPU and Rendering

_GPU APIs, renderers, path tracers and visualization._

- [bgpu](https://github.com/Joseluk/bgpu) - Cross-platform graphics API in pure Blood.
- [Blood Metal](https://github.com/0xZKnw/blood-metal) - Apple Metal compute bindings with typed wrappers.
- [blood-note](https://github.com/andcross-studio/blood-note) - Early-stage typesetter: styled text and a width in, positioned lines out.
- [Mandelblood](https://github.com/fbehrens/mandelblood) - Deep-zoom Mandelbrot explorer compiled to WebAssembly. ([demo](https://mandelblood.aufb.de/))
- [retina](https://github.com/BenGFly/retina) - GPU path tracer built for AI agents that make films.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🎮 Games and Game Engines

_Games, engines and interactive worlds._

- [Marrow](https://github.com/MarrowMC/marrow) - Standalone Minecraft mod loader with live reload and headless testing.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🎧 Audio, Video and Media

_Audio, music, video, speech and media tooling._

- [bloodyframes](https://github.com/tuancookiez-hub/bloodyframes) - Videos from code: SVG, captions, footage, sound, shaders and 3D. A rewrite of fframes.
- [Murmur](https://github.com/mattmartinez/Murmur) - Background dictation for Hyprland.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🍎 OS and Platform Integration

_Bindings and tools for macOS, Linux, Wayland, Windows and hardware._

- [bwl](https://github.com/ribelo/bwl) - Pure-Blood Wayland wire codec, protocol codegen, headless compositor and client library.
- [macml-blood](https://github.com/pottekkat/macml-blood) - Bindings for Apple's on-device Vision, Speech, Natural Language, Translation and Foundation Models frameworks.
- [native-kit](https://github.com/danielwh2/native-kit) - macOS SDK for background browser automation, embedded WebKit and Apple Silicon media.
- [sennctl](https://github.com/binoverfl0w/sennctl) - Controls Sennheiser MOMENTUM 5 headphones from the Linux terminal. Unofficial.
- [skbd-blood](https://github.com/starkwm/skbd-blood) - Experimental Blood port of skbd, the macOS keyboard shortcut daemon.
- [stark-blood](https://github.com/starkwm/stark-blood) - Blood libraries for macOS system services: global hotkeys, app lifecycle, timers and fd watching.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## ⚙️ Systems, Runtimes and Emulators

_Kernels, virtual machines, language runtimes, compilers and emulators._

- [bernel](https://github.com/maria-rcks/bernel) - A kernel that runs Linux programs.
- [blu](https://github.com/cortesi/blu) - Embeddable Luau runtime with type checker, bytecode compiler, VM and WebAssembly playground.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🔬 Science, Math and Data

_Numerics, data analysis, bioinformatics and machine learning._

- [gyrase](https://github.com/zaydiscold/gyrase) - Searches, aligns, translates and cleans DNA and protein files on Mac and Linux.
- [microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) - Minimal, dependency-free GPT training and inference.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🔐 Security

_Security tooling, scanners and formal verification. Blood's own crypto and TLS are unaudited._

- [Blood Oath](https://github.com/komplexkonjugat/blood-oath) - Proves requires/ensures contracts on Blood functions or returns a counterexample, with Lean 4 cross-checks.
- [BloodChef](https://github.com/slfg/bloodChef) - Single-binary CyberChef-style CLI for encoding, hashing, regex and forensics pipelines.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🧩 Libraries and Utilities

_General-purpose libraries that do not fit a more specific category._

- [humanize.blood](https://github.com/infinitytmbots/humanize.blood) - Formats numbers, byte sizes, durations and times as readable text.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## Contributing

Built something in Blood, or found a good resource? Add it. Read [CONTRIBUTING.md](CONTRIBUTING.md), then open a pull request that edits `data/projects.json` (the README and the website are generated from it), or [open an issue](https://github.com/ibraschwan/awesome-blood/issues/new) with the link.

A project belongs here when its source is public, it contains Blood code, and its description says what it does without unverified claims.

## License

The list is released under [CC0 1.0](LICENSE). Each linked project keeps its own license. Blood is a project of Anomaly; this list is independent and not affiliated with Anomaly.

<!-- Keywords: Blood programming language, Blood lang, blood-lang, Blood language projects, Blood libraries, Blood packages, Blood tools, awesome Blood, made with Blood, Anomaly Blood, blood-lang.org -->
