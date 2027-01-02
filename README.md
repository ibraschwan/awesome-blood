<div align="center">

<img src="assets/logo.svg" alt="A red blood drop" width="96">

# Awesome Blood

**A curated list of projects, libraries, tools and resources for the [Blood programming language](https://blood-lang.org).**

[Website](https://useblood.dev) · [Contents](#contents) · [Contribute](#contributing) · [Blood on GitHub](https://github.com/anomalyco/blood)

</div>

Blood is a systems programming language by [Anomaly](https://anoma.ly) that compiles to native code and WebAssembly. It checks ownership at compile time without a garbage collector, lets functions declare the services they use (so tests can replace the file system, clock or network), and ships with incremental checking, property-based testing and a large standard library.

> [!WARNING]
> Blood is pre-alpha and changes without backward compatibility. Its own cryptography and TLS are unaudited. Community projects here are independent of Anomaly; check each one before you depend on it.

Every entry links to a public source. Projects in the list contain Blood code, checked by looking for `.blood` files in the repository. 462 projects and resources so far, plus videos.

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
- [Blood transfusions boogaloo](https://github.com/OneNoted/blood-transfusions-boogaloo) - Collection of example programs, including games, a photo editor, a spreadsheet and simulators, running in the browser as WebAssembly. ([demo](https://onenoted.github.io/blood-transfusions-boogaloo/))
- [blood-samples](https://github.com/closetheloop-dev/blood-samples) - Sample programs aimed at TypeScript and Rust developers.
- [blood-seekho](https://github.com/TheAakashSingh/blood-seekho) - Tutorial for learning Blood in Hindi. ([demo](https://blood-seekho.vercel.app))
- [bloodlings](https://github.com/mcncl/bloodlings) - Small exercises for learning Blood step by step.
- [Everyday scripts for beginners](https://github.com/drunk-kraken/everyday-scripts-for-beginners) - Beginner script templates for everyday tasks such as renaming photos, organizing downloads and counting words.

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

- [Awesome Blood (ExtraBinoss)](https://github.com/ExtraBinoss/awesome-blood) - Curated list of apps, libraries, developer tools and learning resources built with Blood. ([demo](https://extrabinoss.github.io/awesome-blood/))
- [Awesome Blood (HOL)](https://github.com/hashgraph-online/awesome-blood) - Curated list of guides, packages, tools and examples for Blood, maintained by Hashgraph Online.
- [Awesome Blood (monikalnbo)](https://github.com/monikalnbo/awesome-blood) - Index of Blood ecosystem packages, libraries, tools, applications and learning resources, with a machine-readable YAML version.
- [Awesome Blood (neiii)](https://github.com/neiii/awesome-blood) - Curated list of apps, libraries, tools, games and articles for Blood.
- [Awesome Blood (TechDev009)](https://github.com/TechDev009/awesome-blood) - Curated index and interactive website of open-source repositories built with Blood. ([demo](https://techdev009.github.io/awesome-blood/))
- [Awesome Blood (Ucok23)](https://github.com/Ucok23/awesome-blood) - Curated list of resources, libraries, tools and projects for Blood.
- [Awesome Blood (usamaejaz)](https://github.com/usamaejaz/awesome-blood) - Curated list of projects, rewrites, tools, benchmarks and discussions for Blood.
- [Awesome Blood Verified](https://github.com/AkashPriyadarshii/awesome-blood) - Community list of Blood projects compile-tested in CI, with a compatibility matrix, badges and open JSON data. Not affiliated with Anomaly. ([demo](https://awesome-blood.pages.dev))
- [Blood Repos](https://github.com/k1lgor/blood-repos) - Dashboard ranking topic:blood repos cross-checked against verified root package.blood and workspace.blood manifests, with sorting and filters. ([demo](https://bloodrepos.dev))
- [bloodbank](https://github.com/consolelabs/bloodbank) - Directory of Blood packages, each installed and type-checked.
- [bloodbank.sh](https://github.com/wes/bloodbank) - Package index that crawls public package.blood manifests on GitHub and shows capability badges, generated API docs and ecosystem stats. Written in Blood. ([demo](https://bloodbank.sh))
- [Made with Blood](https://madewithblood.com) - Independent community directory with project pages, votes and live demos.
- [madewithblood-cli](https://github.com/Versatly/madewithblood-cli) - Blood CLI for the Made with Blood directory.
- [Necronomicon](https://github.com/sxnzs/necronomicon) - Live tracker that ranks Blood projects and serves them over MCP. Written in Blood.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## ✍️ Editor and IDE Support

_Syntax highlighting, language servers, formatters and editor plugins._

- [Blood for VS Code](https://github.com/sankalpmukim/blood-vscode) - Unofficial VS Code support with TextMate grammar, snippets, LSP client, tasks and problem matchers.
- [blood-edit](https://github.com/msalexms/blood-edit) - Full-screen terminal text editor for Windows and Linux.
- [blood-editor](https://github.com/msalexms/blood-editor) - Headless code editor core with buffer, selection, undo, search and line operations.
- [blood-highlight](https://github.com/msalexms/blood-highlight) - Line-based syntax highlighting that detects a file's language and produces coloured spans.
- [blood-ts-mode](https://github.com/GodJeam/blood-ts-mode) - Emacs tree-sitter major mode with Eglot LSP integration and a CLI workflow.
- [blood-zed](https://github.com/WillCraig/blood-zed) - Zed extension with syntax highlighting, LSP support, tasks and runnable tests for Blood.
- [Bloodier](https://github.com/onurceri/bloodier) - Unofficial VS Code support with a code formatter and Test Explorer.
- [Fleam Code Editor](https://github.com/anartz/Blood-Ide) - Native code editor for Blood with autocompletion, inline errors and one-key check, test and run.
- [openidea-blood](https://github.com/distortriver/openidea-blood) - OpenIDEA plugin with highlighting, structure view, file icons, LSP and gutter test runs.
- [vein.code](https://github.com/californiaAlmonds/vein-code) - Lightweight agentic IDE being built in Blood (v0.1 in development; native ui, approval-first agent).

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 📦 Build, Packaging and Toolchains

_Package managers, Nix, Bazel, installers, CI helpers and release tooling._

- [blood-bindgen](https://github.com/DiegoCraft26/blood-bindgen) - Generates Blood bindings from a C header, and checks hand-written ones against it.
- [blood-compat](https://github.com/yuseferi/blood-compat) - Checks which community projects a new Blood release breaks, in the spirit of Rust's Crater.
- [blood-nix (grisetio)](https://github.com/grisetio/blood-nix) - Nix packages, modules, templates and a hermetic builder for Blood.
- [blood-nix (polyvariant)](https://github.com/polyvariant/blood-nix) - Nix packaging for Blood applications.
- [blood-pip](https://github.com/monikalnbo/blood-pip) - Pip-shaped package manager for Blood ecosystem packages with a local index, vendored install and workspace wiring.
- [blood-update](https://github.com/msalexms/blood-update) - Update checking against GitHub releases: builds the API address, parses the JSON, compares versions and picks the installer.
- [blood.nix](https://github.com/sakompella/blood.nix) - Nix packaging for Blood and buildBloodPackage for Blood projects.
- [BloodKit](https://github.com/z99wE/BloodKit) - CLI and GitHub Action that packages Blood code as WebAssembly npm modules with JS/TS bindings, ABI compatibility checks, Vite integration and CI release validation.
- [BloodyRelease](https://github.com/six-tech/BloodyRelease) - Publishes Blood packages from CI using a Release PR, ported from release-plz. ([demo](https://six-tech.github.io/BloodyRelease/))
- [bpip](https://github.com/tryalan-ai/bpip) - Drop-in pip implementation shipped as a native binary.
- [Gush](https://github.com/Grandbusta/gush) - Drop-in npm replacement that installs packages from a shared store and writes the same package-lock.json.
- [hemo](https://github.com/NovusEdge/hemo) - Unofficial terminal installer for the Blood toolchain.
- [packages.blood](https://github.com/infinitytmbots/packages.blood) - Free NAME.bloodpkgs.org subdomains for hosting the docs of Blood packages, handled through pull requests.
- [rules_blood](https://github.com/agluszak/rules_blood) - Community-maintained Bazel 9+ rules with hermetic toolchains for Blood; not affiliated with Anomaly.
- [transfuse](https://github.com/Isaac-Harper/transfuse) - Deploys a Blood web app to Vercel with one command.
- [Vial](https://github.com/mattmartinez/Vial) - Manages local Linux virtual machines for Docker on macOS and Linux, powered by Lima.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🔧 Command-Line Tools

_Everyday CLI tools written in Blood._

- [bbat](https://github.com/anomalyco/blood/tree/dev/apps/bbat) `official` - A cat clone with syntax highlighting and Git change markers.
- [bcsv](https://github.com/anomalyco/blood/tree/dev/apps/bcsv) `official` - Filters, selects, slices and summarizes CSV and TSV files.
- [bdu](https://github.com/anomalyco/blood/tree/dev/apps/bdu) `official` - Interactive and scriptable disk usage analyzer.
- [bgrep](https://github.com/anomalyco/blood/tree/dev/apps/bgrep) `official` - Recursive search that prints matches in a ripgrep-style format.
- [bmd](https://github.com/anomalyco/blood/tree/dev/apps/bmd) `official` - Renders Markdown to a styled terminal document or semantic HTML.
- [baoc](https://github.com/WillCraig/baoc) - Fetches Advent of Code puzzles and submits answers from your shell. ([demo](https://willcraig.github.io/baoc/))
- [bcore](https://github.com/maria-rcks/bcore) - Single binary providing cat, sort, cp and 36 other everyday core utilities compatible with GNU coreutils.
- [bdiff](https://github.com/maria-rcks/bdiff) - Early GNU diff-compatible tool for Linux that hands uncertain cases to the original diff.
- [bed](https://github.com/maria-rcks/bed) - sed for Linux, built on Anomaly's bsed with the same output and exit codes.
- [bh](https://github.com/maria-rcks/bh) - Read-only subset of the GitHub CLI covering the reads that coding agents make most, using gh's own login.
- [bit](https://github.com/maria-rcks/bit) - Early reimplementation of everyday git commands for Linux that hands everything else to the installed git.
- [bkit](https://github.com/maria-rcks/bkit) - Shared base for Blood command-line tools that hands calls it does not cover to the system's own tool.
- [Bleed-Git](https://github.com/duketopceo/bleed-git) - Git-compatible version control engine written only in Blood, without C code or FFI.
- [bleet](https://github.com/maria-rcks/bleet) - Runs jobs on whichever of your machines has room and shows them all on one page; early work.
- [bliggity](https://github.com/Den1zzDev/bliggity) - Unofficial rewrite of ziggity with subprocess-free Git reads.
- [Blood Anything](https://github.com/nazeeh111/blood-anything) - CLI for deciding which parts of a program to port to Blood: profiles a workload, checks the port against the original and measures it through the caller.
- [blood-apidiff](https://github.com/yuseferi/blood-apidiff) - Finds breaking API changes between two versions of a Blood package.
- [blood-backup](https://github.com/msalexms/blood-backup) - Daily config backups for Blood apps with retention and single-file restore.
- [blood-diff](https://github.com/ibraschwan/blood-diff) - Line diff with unified output that patch and git apply accept, plus statistics, JSON hunks and a standalone HTML page.
- [blood-filesearch](https://github.com/msalexms/blood-filesearch) - Text search and line filtering for files too big to load.
- [blood-in-the-browser](https://github.com/blood-school/blood-in-the-browser) - Blood's checker and test runner compiled to WebAssembly so you can check and test programs in a web page (unofficial).
- [blood-logtime](https://github.com/msalexms/blood-logtime) - Jumps to a moment in a huge log file by binary search.
- [blood-repl](https://github.com/MoviaQ/blood-repl) - Interactive REPL for Blood (unofficial).
- [blood-scan](https://github.com/ibraschwan/blood-scan) - Parallel disk-usage scanner that totals folders like du and lists build and dependency folders that are usually safe to delete.
- [blood-snippets](https://github.com/msalexms/blood-snippets) - Parameterized command templates with a TOML snippet store.
- [blood-spec-conformance](https://github.com/Folch/blood-spec-conformance) - Community conformance harness that runs the ownership-spec examples against Blood's checker and publishes a matrix per toolchain release.
- [blood-trace](https://github.com/ibraschwan/blood-trace) - Summarizes Chrome performance traces while streaming them: slowest events, long tasks, per-thread busy time and an HTML report.
- [blood-ts-mapper](https://github.com/RockITFuel/blood-ts-mapper) - Imports Blood API contracts into TypeScript as types and an Effect client without codegen, with live LSP feedback.
- [bloodbox](https://github.com/RahilBhavan/bloodbox) - Everyday command-line tools rebuilt in Blood and checked against the originals.
- [Bloodcept](https://github.com/codeceptjs/bloodcept) - JavaScript test runner with Blood Browser included.
- [Bloodline (evalexpr)](https://github.com/evalexpr/bloodline) - Gource rewrite that replays Git history in a window or exports it as SVG or MP4, with code survival reports.
- [bloodtrail](https://github.com/mattmartinez/bloodtrail) - Offline baseline-vs-incident log diffing and citation checking.
- [Bloody Docs](https://github.com/SetupCZ/bloody-docs) - Generates Markdown API docs for Blood packages, with searchable HTML output and documentation checks.
- [bproc](https://github.com/maria-rcks/bproc) - Single program covering ps, ss, lsof, free, kill, pgrep, pkill, uptime, top, mount and umount on Linux.
- [bq](https://github.com/maria-rcks/bq) - jq-compatible JSON processor for Linux built on bjq that hands uncertain calls to the original jq.
- [brep](https://github.com/maria-rcks/brep) - Grep and find combined in one command-line search tool.
- [bsed](https://github.com/FelineStateMachine/bsed) - Implementation of sed (public mirror).
- [btree](https://github.com/ishaan-jindal/btree) - Rewrite of tree(1) in pure Blood.
- [burl](https://github.com/maria-rcks/burl) - Early curl-compatible tool for everyday downloads that hands other requests to the original curl.
- [CAAC](https://github.com/lazy9sascha/contract-as-a-code) - Locks the contracts in Blood code after the owner accepts them, and blocks a change to a clause, a type or a helper that a contract uses. Written in Rust.
- [ccsync](https://github.com/aoprisan/ccsync/tree/main/blood) - Sync and back up Claude Code state across machines, with git sync, encrypted archives, profiles and a TUI.
- [clot (michidk)](https://github.com/michidk/clot) - Env variables, config files, validation rules and richer help for Blood's std.cli command lines.
- [Compute](https://github.com/Noisemaker111/compute) - Runs builds, tests and GPU jobs locally or on trusted machines, streaming output and returning changed files; early release.
- [CrustyRedForge](https://github.com/cyuxSz/CrustyRedForge) - Experimental engine that searches for Rust and Blood implementations of a function and checks they produce identical output.
- [dialysis](https://github.com/andcross-studio/dialysis) - Early set of architecture rules for Blood, written in Blood, each explaining why it matters and what to write instead.
- [drive](https://github.com/Noisemaker111/drive) - Command-line client and protocol for driving a running game or app and diffing its frame against a reference; early.
- [envfuse](https://github.com/lukeshay/envfuse) - Combines environment variables from different sources, including AWS.
- [fleam](https://github.com/regueiroangel/fleam) - SVG optimizer porting SVGO's default preset, available as a command, WebAssembly module and npm package.
- [flipbook](https://github.com/rashedInt32/flipbook) - Animates a file's git history in the terminal or Neovim so you can see why a line is the way it is.
- [grew](https://github.com/lancekrogers/grew) - macOS command-line tool that snapshots folder sizes and compares them to show what grew on your disk.
- [inkvein](https://github.com/husseymarcos/inkvein) - Turns a CSV file into a formatted PDF report.
- [minecraft-modding-tools](https://github.com/Noisemaker111/minecraft-modding-tools) - Java-vs-Blood compatibility oracle, automated LWJGL and JDK binding codegen and a quick test loop for Minecraft modding.
- [muninn-vault-lint](https://github.com/raythurman2386/muninn-vault-lint) - Read-only Muninn vault linter reporting broken wikilinks, bad heading and block fragments, and duplicate titles.
- [orlok](https://github.com/husseymarcos/orlok) - Drives a real browser from the shell one short command at a time, useful for screenshots and coding agents.
- [paint2blood](https://github.com/haalp/paint2blood) - Ports Python, Go, TypeScript and Rust code to Blood and checks the result against the original.
- [period](https://github.com/puppetto/period) - Open source cron scheduler with local jobs, live reload and optional Cloudflare storage. ([demo](https://period-cli.pages.dev))
- [ramcap](https://github.com/SauravKanchan/ramcap) - Runs a command with a memory cap on macOS and stops it, with everything it started, when their total memory passes the cap.
- [Rotkeeper Blood](https://github.com/drawmeanelephant/rotkeeper-blood) - Offline static site generator and preservation toolkit for Markdown, themes and archives; in development.
- [runut](https://github.com/satyakwok/runut) - Finds failed requests in JSON and logfmt logs and groups them by the first problem seen. ([demo](https://runut.satyakwok.dev))
- [Stackula](https://github.com/evalexpr/stackula) - Interactive flame graph tool, a port of FlameGraph, that collapses profiler stacks, compares profiles and writes self-contained SVGs.
- [Undermind](https://github.com/eznix86/undermind) - Runs a Procfile and cron jobs from one binary on Linux, macOS and in containers.
- [uq](https://github.com/kaumnen/uq) - Command-line processor for YAML, JSON, XML, TOML and more.
- [vessel (cabrinha)](https://github.com/cabrinha/vessel) - Native Kubernetes API client built on Blood's http and yaml packages.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🤖 AI and Agents

_Coding agents, MCP servers, model inference and tools built for AI agents._

- [argos](https://github.com/ribelo/argos) - Headless virtual Wayland window manager for AI agents, built on bwl.
- [b3code](https://github.com/maria-rcks/b3code) - T3 Code rewritten in Blood.
- [BAdk](https://github.com/six-tech/BAdk) - Port of adk-rust v3.1.0 as capability-isolated packages for building AI agents. ([demo](https://six-tech.github.io/BAdk/))
- [bctx](https://github.com/saadel/bctx) - Local codebase context engine and MCP server for coding agents, backed by SQLite FTS5.
- [bleed](https://github.com/adri-cry/bleed) - Finds where AI coding agents waste tokens, for Claude Code, Codex and OpenCode.
- [blood-agent](https://github.com/monikalnbo/blood-agent) - Application-layer building blocks for agents: agent loop, tool registry, memory, RAG retrieval and workflows (source-available license).
- [blood-agent (terminal API)](https://github.com/msalexms/blood-agent) - Local agent API for terminal apps that lets AI tools drive terminals over loopback HTTP.
- [blood-computer-use](https://github.com/robzilla1738/blood-computer-use) - Lets AI agents use Mac apps in the background: MCP server, CLI, C library and Blood package.
- [blood-context](https://github.com/ibraschwan/blood-context) - Packs a source tree into one XML, Markdown or JSON file for LLMs, following .gitignore and leaving out binaries and likely secrets.
- [blood-instructor](https://github.com/Zul-Qarnain/blood-instructor) - Structured extraction library that validates LLM JSON replies against a schema and retries with the exact validation errors.
- [blood-mcp](https://github.com/AndreaGriffiths11/blood-mcp) - An MCP server written in Blood.
- [blood-mcp (ericfode)](https://github.com/ericfode/blood-mcp) - Model Context Protocol servers and clients with input schemas generated from Blood types, over streamable HTTP.
- [blood-mcp (msalexms)](https://github.com/msalexms/blood-mcp) - Model Context Protocol server library over stdio and HTTP, written from the specification.
- [blood-sentencepiece](https://github.com/tedin7/blood-sentencepiece) - SentencePiece Unigram tokenizer for XLM-RoBERTa, multilingual E5 and BGE-M3 models.
- [bloodborne](https://github.com/sxnzs/bloodborne) - A Blood fork of the Pi coding agent.
- [bloodflow](https://github.com/wojteksacewicz/bloodflow) - Google Flow CLI and MCP server for AI agents, a port of gflow-rs.
- [bloodgate](https://github.com/adonm/bloodgate) - Local gateway exposing an OpenAI Responses API that bridges OpenCode to several model backends.
- [BloodGraph](https://github.com/oieduardorabelo/bloodgraph) - Typed graph runtime for durable workflows that survive crashes, inspired by LangGraph; version 0.0.1 and not for production.
- [bloodharness](https://github.com/Tanaboonnnnn/bloodharness) - Lightweight coding-agent harness written entirely in Blood.
- [bpe](https://github.com/superintelligenceco/bpe) - Tiktoken-compatible byte-pair encoding tokenizer supporting cl100k_base, o200k_base and r50k_base.
- [bring](https://github.com/Kevin-Mok/bring) - Tool that runs and coordinates multiple coding agents from one log with one keypress.
- [Cyclops](https://github.com/jimnguyendev/cyclops) - Headless browser for agents with its own HTML, CSS and DevTools protocol implementation and V8 for scripts; young. ([demo](https://jimnguyendev.github.io/cyclops/))
- [dhampir](https://github.com/ArchDaemon87/dhampir) - Plain-English local AI model finder, installer and chat TUI for Omarchy.
- [handoff](https://github.com/Mrgon134/handoff) - Local CLI that turns a Claude Code, Codex CLI or OpenCode session plus git state into a handoff brief for the next agent. ([video](https://x.com/MrGon134/status/2136342483097575866))
- [Hemogram](https://github.com/Maty910/hemogram) - Read-only view over OpenCode sessions, Engram memories and an Obsidian vault.
- [HexEngine](https://github.com/abdelkareemkobo/hexengine) - Local LLM and speech inference for Snapdragon NPUs with a Blood core. Research project; a legacy C host remains in the repo. ([video](https://x.com/Elkhatebai/status/2136194027234218401))
- [LatchScribe](https://github.com/lestercrafton/latchscribe) - Local reference tool runtime for agent drafts with a Blood policy, human approvals, durable retries and a stdio MCP server. ([demo](https://latchscribe.com))
- [MCP Blood SDK](https://github.com/reality-tunnel/mcp-blood-sdk) - Model Context Protocol SDK with servers and clients over HTTP and stdio for protocol revision 2026-07-28.
- [mini](https://github.com/arnavprabhu/mini) - Small terminal coding agent that works with any OpenAI-compatible API and runs shell commands and edits files without asking for confirmation. ([demo](https://mini.arnavprabhu.com))
- [nabz](https://github.com/TheAakashSingh/nabz) - AI phone agents that answer Twilio calls with Gemini Live, plus a simulator for testing calls without a phone.
- [Oh My Blood](https://github.com/G-man3207/oh-my-blood) - Minimal terminal AI coding agent that works with Claude, ChatGPT and Grok.
- [openrouter-blood-sdk](https://github.com/oieduardorabelo/openrouter-blood-sdk) - Unofficial OpenRouter SDK covering chat, streaming, embeddings, images, audio, video, files, batches and account management.
- [pearl](https://github.com/vasilvestre/pearl) - Runs Harbor and Terminal-Bench tasks with OpenCode, with live transcripts and sub-agent support.
- [pib](https://github.com/gilbertsahumada/pib) - Terminal coding agent, rewritten from Pi in Blood, that starts and follows many agents at once, with plugins, spending limits and 40 model providers. ([video](https://x.com/gilbertsahumada/status/2138644595701596602))
- [poppet-blood](https://github.com/poppet-bot/poppet-blood) - Minimal personal AI agent modeled on Poppet, with SQLite storage and OpenAI-compatible model access.
- [RadSim Blood](https://github.com/MBemera/radsimblood) - Native terminal coding agent with persistent memory, rewritten from RadSim.
- [Sanguine](https://github.com/slb350/sanguine) - Extensible terminal coding agent harness.
- [SessionTree](https://github.com/taokeqin/sessiontree-blood) - Port of SessionTree, a desktop app that builds an agent, project and session tree from local agent logs.
- [type-o](https://github.com/oorestisime/type-o) - Port of the AI SDK for building LLM applications.
- [Vampi](https://github.com/nearbycoder/vampi) - Malleable, self-hosted software you drive with coding agents and MCP. ([demo](https://nearbycoder.github.io/vampi/))
- [vein (shubham22)](https://github.com/shubham22/vein) - Locked-down browser for AI agents that drives headless Chrome over MCP with six tools.
- [WikiD](https://github.com/t0dorakis/wikid) - Stores a coding agent's decisions, experiments and runbooks as Markdown in your repository, with search and strict checks.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🖥️ Terminal and TUI

_Terminal UI libraries, terminal emulators and terminal apps._

- [bterm](https://github.com/anomalyco/blood/tree/dev/apps/bterm) `official` - Desktop terminal built with Blood's own UI toolkit.
- [batatui](https://github.com/orhun/batatui) - Terminal UI library, a rewrite of Ratatui.
- [Blood Pressure](https://github.com/fedeya/blood-pressure) - Turns CPU load into a beating heart in your terminal; it flatlines when the process exits.
- [blood-btop](https://github.com/SerJaimeLannister/blood-btop) - Port of the btop terminal resource monitor. ([demo](https://serjaimelannister.github.io/blood-btop/))
- [blood-console](https://github.com/msalexms/blood-console) - Terminal access with raw mode, size and key input on Windows and Linux.
- [blood-htop](https://github.com/tedin7/blood-htop) - Interactive Linux process viewer in the spirit of htop.
- [blood-sessionwatch](https://github.com/msalexms/blood-sessionwatch) - Detects when a long command has finished or a dropped SSH session is worth reopening.
- [blood-settings](https://github.com/msalexms/blood-settings) - Reads ams-term's settings.toml and provides its 21 terminal themes as data.
- [blood-termstream](https://github.com/msalexms/blood-termstream) - Strips ANSI and VT escapes from terminal streams and keeps a bounded output ring.
- [blooddex](https://github.com/Decryptu/blooddex) - Pokemon sprite viewer for your terminal.
- [bloodshot (evalexpr)](https://github.com/evalexpr/bloodshot) - Records terminal sessions from VHS .tape files.
- [bsh](https://github.com/maria-rcks/bsh) - Shell that aims to run bash scripts with the same output and exit codes as bash.
- [btmux](https://github.com/7331/btmux) - tmux 3.5a-compatible terminal multiplexer for running and driving background programs from agents.
- [Plasma for Docker](https://github.com/omnilertlab/plasma) - Terminal dashboard for Docker, Podman, Colima and OrbStack with live memory and disk use per container, space reclaim with a preview and an MCP server. ([demo](https://omnilertlab.github.io/plasma/))
- [Term1zz](https://github.com/Den1zzDev/Term1zz) - Terminal environment manager and dotfile orchestrator for Linux and macOS, built with the batatui terminal UI library.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🪟 Desktop Apps and GUI

_Native desktop apps and GUI frameworks._

- [Appchat](https://github.com/mysbryce/oxy-example-appchat) - Example desktop chat app built with Oxy, using a native window, a WebSocket server and SQLite. ([demo](https://oxy.bloodpkgs.org/showcase))
- [birror](https://github.com/maria-rcks/birror) - Webcam mirror that lives in the macOS menu bar.
- [Blood Writer](https://github.com/inertia026/blood-writer) - Small word processor for Windows shipped as a single file.
- [BloodmarQ](https://github.com/SwonDev/BloodmarQ) - Native macOS bookmark manager with search by meaning on the Mac itself and MCP tools for agents. ([demo](https://swondev.github.io/BloodmarQ/))
- [Bloodroot](https://github.com/Wibias/bloodroot) - Native Windows disk-space explorer with a live map, cleanup findings and read-only Git worktree review.
- [BloodTray](https://github.com/PranshuBasak/BloodTray) - Windows tray app with 103 small tools for images, video, audio, text, the screen and the phone, rewritten from QUANT. ([demo](https://bloodtray.pranshubasak.site))
- [bludcord](https://github.com/binoverfl0w/bludcord) - A Discord client written in Blood. ([demo](https://binoverfl0w.github.io/bludcord/))
- [Calculator](https://github.com/pedrohvsouza/blood-calculator) - Rewrite of GNOME Calculator for Wayland without a toolkit, with basic, advanced, financial and programming modes.
- [Claret](https://github.com/TylerJNewman/claret) - Keyboard launcher for macOS that opens and switches between apps, finds files without Spotlight and tiles windows, with an AppKit layer in Objective-C.
- [clottr](https://github.com/maria-rcks/clottr) - Small screenshot tool for the Mac.
- [Cooktop](https://github.com/ncecil/omarchy-cooktop) - Omarchy bar widget showing CPU, RAM, GPU and I/O history by worktree and app, built with Blood and QML.
- [dev-island](https://github.com/ayoub-bahadda/dev-island) - macOS Dynamic Island-style notch widget for developers showing open ports, Spotify, CPU and memory, and coding agent status.
- [Drip](https://github.com/kriai/drip) - Push-to-talk dictation for macOS that types what you say at the cursor, with speech recognition on the Mac itself. ([video](https://github.com/kriai/drip/blob/main/docs/drip-demo.mp4))
- [Flodd](https://github.com/herox215/flodd) - UI framework that runs one Blood app on Android, iPhone, the web, macOS, Linux and in the terminal, with tests that play the app. ([demo](https://flodd.dev))
- [Galaxy Link](https://github.com/Nainish-Rai/galaxy-link) - Mac menu bar app and Android app that share the clipboard, notifications, files and calls between a Samsung Galaxy phone and a Mac. ([video](https://x.com/Nain1sh/status/2137843836634505664))
- [Glimpse](https://github.com/ExtraBinoss/Glimpse) - Native file previewer for GNOME Files that shows images, PDFs, video and 3D models and edits text in place.
- [Ichor](https://github.com/flazouh/ichor) - Design system for native desktop apps with 221 components in dark and light themes; early and tested on macOS.
- [macsweep](https://github.com/muthhukumar/macsweep-blood) - Native macOS disk cleaner.
- [Marklight](https://github.com/GuilhermeFaga/marklight) - Lightweight Markdown notepad for Linux on Wayland.
- [opah](https://github.com/regueiroangel/opah) - File manager with previews, tags and a dock.
- [oxy](https://github.com/mysbryce/oxy) - Lightweight cross-platform desktop application framework.
- [Pi Dashboard](https://github.com/raulperod/pi-dashboard) - Windows monitor for a Raspberry Pi 5 showing CPU, RAM, temperature and per-project usage, built in both Go and Blood.
- [sbar-blood](https://github.com/starkwm/sbar-blood) - Experimental port of sbar, the macOS status bar.
- [SerumUI](https://github.com/rishabhx29/serumui) - Copy-paste UI component library for Blood with 151 components on pkg/ui and ui.kit, six palettes and an interactive web showcase.
- [splatter](https://github.com/ChiefAnthony/splatter) - App launcher for macOS.
- [stags-blood](https://github.com/starkwm/stags-blood) - Experimental port of stags, a window tagging daemon for macOS.
- [Vein (TryWorld2026)](https://github.com/TryWorld2026/vein) - Windows disk space visualizer and cleaner, a port of Leech with a Chinese and English interface.
- [VeinExplorer](https://github.com/davidsmorais/vein) - Blood-themed file explorer for Windows and Linux with tabs, called Omavein on Linux.
- [vena](https://github.com/odonckers/vena) - Rewrite of the Spaceman macOS tiling window manager.
- [venule](https://github.com/ojwow/venule) - Read-only Kubernetes desktop viewer for Linux with replica history and no Prometheus requirement.
- [Vessel (hectoragofi)](https://github.com/hectoragofi/vessel) - Early agent-safe desktop app framework for Windows: AI agents can use your app and you approve every change they make.
- [Vixen](https://github.com/adonm/vixen) - Capability-gated multi-process web browser written entirely in Blood with no unsafe code.
- [YAHCW](https://github.com/arthurMPBBY/YAHCW) - Hot corners for Windows with a live window overview, search, monitor brightness and sound output switching.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 📱 Mobile

_iOS and Android apps and frameworks._

- [Blood Native](https://github.com/erkamyaman/blood-native) - Write iOS and Android apps in Blood that render real native views through React Native's Fabric, run with Expo. ([video](https://x.com/erkamyaman_ng/status/2135994546345374146))
- [bone-native](https://github.com/tuancookiez-hub/bone-native) - iPhone apps with real iOS views, flexbox and sound, with no JavaScript, Swift or Xcode project.
- [Red Cart](https://github.com/AhmetSIRIM/red-cart-android) - Experimental Android e-commerce app that rebuilds an open-source Kotlin shop app to test Blood on Android.
- [Redspine](https://github.com/lifk/Redspine) - Self-hosted reading library and native Android reader that tracks what you have read; personal test project.
- [Rubro](https://github.com/caionunespn/rubro) - UI components for Blood Native (iOS and Android) and blood-web, copied into your app by a command so that you can edit them. ([demo](https://rubro-ui.pages.dev))
- [vein (atresnjo)](https://github.com/atresnjo/vein) - Write apps in Blood and get real UIKit and AppKit views on iPhone and Mac.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🌐 Web and Servers

_Web frameworks, servers, runtimes and browser apps._

- [25 states](https://github.com/RVYNP/25-states) - Interactive web page showing 59 US House districts as throwable stickers, with physics written in Blood. ([demo](https://25-states.election-crossover.workers.dev))
- [actions-view](https://github.com/abhishekpcnair/actions-view) - Shows in the browser which GitHub Actions jobs and steps would run for an event, and the reason for each one. ([demo](https://abhishekpcnair.github.io/actions-view/))
- [Artery](https://github.com/DavideCarvalho/artery) - Batteries-included application framework with controllers, ORM, HTTP server, auth, sessions, caching, workflows and observability modules. ([demo](https://davidecarvalho.github.io/artery/))
- [BLADE](https://github.com/ryuzcorp/blade) - Proof-of-concept Durable Objects runtime that runs JavaScript and TypeScript apps with KV, queues and cron.
- [Blood SEO](https://github.com/ogentoai/bloodseo) - OpenSEO rebuilt: keyword research, rank tracking, backlinks, site audits and AI visibility, in the browser and over MCP, with data from the paid treg.to API.
- [blood-datastar](https://github.com/logres-io/blood-datastar) - Experimental, unofficial Datastar server SDK that updates pages with HTML and signals over Blood's http package.
- [blood-inertia](https://github.com/logres-io/blood-inertia) - Inertia adapter built on Blood's own http package (experimental, unofficial).
- [blood-oath (baronunread)](https://github.com/baronunread/blood-oath) - Accounts and sign-in for Blood apps.
- [blood-react-compiler](https://github.com/saadel/blood-react-compiler) - Auto-memoizing TSX/JSX React compiler, native and WebAssembly. ([demo](https://saadel.dev/brc/))
- [blood-web](https://github.com/adonm/blood-web) - Modular web engine workspace covering HTML, CSS, layout, paint, JavaScript, storage and a headless browser in pure Blood.
- [Bloodboard](https://github.com/dennist12/bloodboard) - Small kanban board with server-rendered HTML and SQLite.
- [Bloodstat](https://github.com/ogentoai/bloodstat) - Product analytics server for PostHog's own SDKs, with funnels, session replays, feature flags, surveys and error tracking.
- [BSignalR](https://github.com/six-tech/BSignalR) - Port of dXn.SignalR with the SignalR protocol, server, HTTP host, client and codegen. ([demo](https://six-tech.github.io/BSignalR/))
- [compose-view](https://github.com/abhishekpcnair/compose-view) - Draws a docker-compose.yml as a wiring diagram in the browser and marks port clashes, missing names and exposed databases. ([demo](https://abhishekpcnair.github.io/compose-view/))
- [dreyri](https://github.com/aoprisan/dreyri) - Experimental server-run live web apps for Blood, written in the style of Elm.
- [First Blood](https://github.com/hummusonrails/first-blood) - Compares Arbitrum Fast Feed with standard RPC on Arbitrum Sepolia, matching one Solidity event on both feeds with the same Blood WebAssembly module. ([demo](https://hummusonrails.github.io/first-blood/))
- [Hemoglobin](https://github.com/G-man3207/Hemoglobin) - Web browser for Linux written from scratch with its own HTML, CSS and JavaScript engines, usable by people and agents; young and unaudited. ([demo](https://hemoglobin.io))
- [hyper-blood](https://github.com/tunnckoCoreHQ/hyper-blood) - Define an API once and get the server, OpenAPI, MCP tools, auth, a CLI and typed clients.
- [kardio](https://github.com/dzmitrys-dev/kardio) - Pre-alpha web framework with an HTTP server, app scaffolding, code generators and contract checks that suggest patches.
- [lifedashboard](https://github.com/arianjinx/lifedashboard) - Archived to-do and journal app for web and macOS, built as an experiment in writing a real app in Blood.
- [log-view](https://github.com/abhishekpcnair/log-view) - Opens large log files in a browser tab without uploading them, with search, level filters and a timeline of errors. ([demo](https://abhishekpcnair.github.io/log-view/))
- [QR Code Studio](https://github.com/Den1zzDev/qr.den1zz.dev) - Client-side QR code generator and PWA compiled to WebAssembly. ([demo](https://qr.den1zz.dev))
- [The Bloodpress](https://github.com/BenMcH/bloodpress) - Local-first single-user daily newspaper and command center shipped as one native binary and an installable PWA.
- [vein (ferdiunal)](https://github.com/ferdiunal/vein) - Web framework written in Blood.
- [Venna](https://github.com/turdutra/venna) - Self-hosted feed reader that combines RSS and Atom feeds into streams, syncs read state and has an LLM-judged For you feed.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🗄️ Databases and Storage

_Database engines, clients, ORMs, query builders and GUIs._

- [blood-actor](https://github.com/logres-io/blood-actor) - Experimental durable actors stored in SQLite or PostgreSQL that handle one message at a time.
- [blood-bank](https://github.com/andcross-studio/blood-bank) - Early data store for Blood apps where screens read cached data without waiting while another thread fetches and saves.
- [blood-bm25](https://github.com/adonm/blood-bm25) - Pure-Blood BM25 full-text search index with Roaring bitmaps, phrase, prefix and fuzzy queries, and Zstd segments.
- [blood-etcd](https://github.com/wythe-ve/blood-etcd) - etcd v3 key-value client with mutual TLS, compare-and-swap transactions, revision-pinned scans and an in-memory test backend.
- [blood-mongo](https://github.com/tedin7/blood-mongo) - MongoDB client and BSON library.
- [blood-mssql](https://github.com/culpritsql/blood-mssql) - SQL Server driver with streaming queries, transactions and bulk copy over TDS 8.0.
- [blood-mysql](https://github.com/festoinc/blood-mysql) - Pure-Blood MySQL and MariaDB client with TLS 1.3, authentication plugins, typed results and client-side parameter binding.
- [blood-pgkit](https://github.com/ericfode/blood-pgkit) - PostgreSQL toolkit with local sockets, session options, typed tables, schema checks and throwaway test databases, built on Blood's pg client.
- [blood-views](https://github.com/ericfode/blood-views) - Derived views over changing facts that update only the rows affected by a change.
- [bloodbORM](https://github.com/pabloprx/bloodborm) - Experimental SQLite schema migration tool that generates migrations from struct changes, with the SQLite engine also written in Blood. ([demo](https://blood-lang.org))
- [BloodDB](https://github.com/0xkernveil/BloodDB) - Single-file versioned database with branches, three-way merge and vector search, aimed at local data and agent memory.
- [BloodQL](https://github.com/UrosNikolic/bloodql) - Open-source database GUI for PostgreSQL, MySQL, SQLite and ClickHouse on macOS and Linux. ([demo](https://bloodql.com), [video](https://x.com/heyuros/status/2136218581457310039))
- [duckblood](https://github.com/adonm/duckblood) - Columnar SQL OLAP engine in pure Blood with object caching and Parquet and archive file access.
- [iceblood](https://github.com/nicosuave/iceblood) - Apache Iceberg-native analytics engine.
- [linq](https://github.com/dzmitrys-dev/linq-blood-lang) - Pre-alpha query library with C# LINQ-style operators over lists and streams, and a typed SQL builder for SQLite and PostgreSQL.
- [mongo.blood](https://github.com/infinitytmbots/mongo.blood) - MongoDB client. ([demo](https://mongo.bloodpkgs.org/))
- [reylo-blood](https://github.com/RockITFuel/reylo-blood) - Checks Blood SQL queries against a real PostgreSQL schema and migrations for types, nullability and row counts.
- [scab](https://github.com/pabloprx/scab) - Repairs broken SQLite database files.
- [spatter](https://github.com/rvcas/spatter) - Drizzle-style type-safe SQL query builder.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 📡 Networking, Protocols and SDKs

_Protocol implementations, API clients, bots and cloud SDKs._

- [amqp](https://github.com/infinitytmbots/amqp.blood) - RabbitMQ client; not yet for production. ([demo](https://amqp.bloodpkgs.org/))
- [blood-aws (guizmaii)](https://github.com/guizmaii-opensource/blood-aws) - Unofficial AWS SDK generated from AWS Smithy models.
- [blood-inet](https://github.com/adonm/blood-inet) - IPv4 and IPv6 CIDR parsing, containment and subnet math.
- [blood-net](https://github.com/monikalnbo/blood-net) - HTTP server and client, MCP codec and OpenAI-compatible LLM protocol layers (source-available license).
- [blood-osc](https://github.com/TahvoDev/blood-osc) - Open Sound Control library with binary codec, UDP I/O, SLIP framing and address pattern matching.
- [blood-raft](https://github.com/logres-io/blood-raft) - Experimental Raft consensus implementation with elections, snapshots and a crash-safe file store.
- [blood-sessions](https://github.com/msalexms/blood-sessions) - Reads saved SSH sessions from sessions.toml and OpenSSH config files.
- [blood-sftp](https://github.com/msalexms/blood-sftp) - SFTP version 3 client for Linux and Windows, usable over blood-ssh or the system OpenSSH.
- [blood-ssh](https://github.com/msalexms/blood-ssh) - SSH 2 client with terminals, commands, SFTP, tunnels and jump hosts; unaudited.
- [blood-tls](https://github.com/0xMassi/blood-tls) - Experimental TLS 1.2 and 1.3 and HTTP/2 client written from scratch in Blood.
- [blood-transfusion](https://github.com/robzilla1738/blood-transfusion) - End-to-end encrypted file transfer between two computers using a short code.
- [blood-tunnel](https://github.com/msalexms/blood-tunnel) - SSH port forwarding rules (-L, -R, -D).
- [Bloodcord](https://github.com/Logan9312/Bloodcord) - Discord library for building bots; early and subject to breaking changes.
- [dexpaprika-sdk-blood](https://github.com/coinpaprika/dexpaprika-sdk-blood) - Official SDK for the DexPaprika API, with pools, tokens, candles and live price streams from decentralized exchanges.
- [discord.blood (infinitytmbots)](https://github.com/infinitytmbots/discord.blood) - Discord bot library with slash commands, components, typed events, sharding and offline testing. ([demo](https://discord.bloodpkgs.org/))
- [discord.blood (Wolfkid200444)](https://github.com/Wolfkid200444/discord.blood) - Discord bot framework.
- [Gauze](https://github.com/bobgoodson/gauze) - Parent-focused DNS filter for the whole house, shipped as one small file. ([demo](https://gauze.dev))
- [minip2p-blood](https://github.com/deepso7/minip2p-blood) - Experimental Linux bindings for minip2p, a small Rust libp2p implementation.
- [mqtt](https://github.com/infinitytmbots/mqtt.blood) - MQTT 5.0 and 3.1.1 client over TCP, TLS and WebSocket; not for production yet. ([demo](https://mqtt.bloodpkgs.org/))
- [telegram-bot.blood](https://github.com/distortriver/telegram-bot.blood) - Telegram Bot API library covering every method and type, with long polling, webhooks, file uploads and offline tests.
- [Vasweft](https://github.com/nshkrdotcom/vasweft) - Experimental native Blood building blocks for distributed runtimes, with bounded framing, Erlang distribution interoperability, and simulated networking tests.
- [vitals](https://github.com/cabrinha/vitals) - OpenTelemetry traces, metrics and logs over OTLP/HTTP.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🧾 Data Formats and Parsing

_Parsers, encoders and validators for data and document formats._

- [bjsonpath](https://github.com/vedantdadhich21/bjsonpath) - RFC 9535 JSONPath implementation.
- [bleedability](https://github.com/v2nt/bleedability) - Extracts the main article from an HTML page as Markdown, text, HTML or JSON, ported from Mozilla Readability.
- [blood-brotli](https://github.com/arch-fan/blood-brotli) - Brotli (RFC 7932) encoder, also usable as a C library, complementing Blood's decompress-only brotli package.
- [blood-frontmatter](https://github.com/raythurman2386/blood-frontmatter) - Flat YAML-style frontmatter reader for Markdown.
- [blood-gltf](https://github.com/yusakman/blood-gltf) - glTF 2.0 and GLB reader that assembles meshes, materials, nodes, skins and animations.
- [blood-jsonl](https://github.com/ibraschwan/blood-jsonl) - JSONL dataset tool: field stats, filter and project, dedup, OpenAI chat format checks and a deterministic train/test split.
- [blood-wikilink](https://github.com/raythurman2386/blood-wikilink) - Obsidian-style wikilink, heading and block reference parser for Markdown.
- [blood-woff](https://github.com/adonm/blood-woff) - WOFF 1.0 and WOFF 2.0 web font decoder to SFNT/OpenType.
- [blood-xlsx](https://github.com/adonm/blood-xlsx) - Excel .xlsx spreadsheet reader and writer.
- [bpypdf](https://github.com/qnoox/bpypdf) - Read, change, search and clean PDF files from Python, with pypdf's API on an engine written in Blood.
- [bson.blood](https://github.com/infinitytmbots/bson.blood) - MongoDB BSON and Extended JSON. ([demo](https://bson.bloodpkgs.org/))
- [bsoup](https://github.com/dallas-ng/bsoup) - Beautiful Soup port that parses, searches, edits and prints broken HTML, plus RSS and Atom. ([demo](https://bsoup.dallasng.me/))
- [capnp-blood](https://github.com/Hebilicious/capnp-blood) - Cap'n Proto wire format, framing and two-party RPC runtime in pure Blood.
- [jsonschema-blood](https://github.com/Hebilicious/jsonschema-blood) - JSON Schema Draft 2020-12 validator in pure Blood.
- [netexpress](https://github.com/tedin7/netexpress) - Reads NeTEx public transport timetables and writes them as GTFS, as a library and command line.
- [Quiver](https://github.com/anilozdev/quiver) - Apache Arrow and Parquet reading and writing, with nested columns, encodings, compression and predicate pruning.
- [TypeO](https://github.com/kilwizac/TypeO) - Clean-room converter from native SOLIDWORKS files to STEP, glTF/GLB, STL, OBJ and Parasolid XT, with BOM export.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🎨 Graphics, GPU and Rendering

_GPU APIs, renderers, path tracers and visualization._

- [bgpu](https://github.com/Joseluk/bgpu) - Cross-platform graphics API in pure Blood.
- [Blood Experiments](https://github.com/helioLJ/blood-experiments) - Six visual toys built to learn Blood, including a garden, fluid, 3D reef, piano and live shaders, compiled to WebAssembly.
- [Blood Metal](https://github.com/0xZKnw/blood-metal) - Apple Metal compute bindings with typed wrappers.
- [blood-backdrop](https://github.com/msalexms/blood-backdrop) - Soft coloured glow backdrops, still or drifting like a lava lamp, for Blood apps.
- [blood-earcut](https://github.com/lassenordahl/blood-earcut) - Port of Mapbox's earcut polygon triangulation, with holes, 3D polygons and extrusion. ([demo](https://lassenordahl.github.io/blood-earcut/))
- [blood-font-raster](https://github.com/adonm/blood-font-raster) - Anti-aliased TrueType, OpenType and WOFF glyph rasterizer with glyph caches, in pure Blood.
- [blood-graphics](https://github.com/monikalnbo/blood-graphics) - Software graphics package with framebuffer rendering, 3D modelling with OBJ export and a Qt-style UI layer rendered to images.
- [blood-icons](https://github.com/msalexms/blood-icons) - 43 vector icons for apps, available as paintable shapes or SVG.
- [blood-math3d](https://github.com/yusakman/blood-math3d) - Dependency-free 3D math with Mat4, Vec3, quaternions and a spherical camera rig.
- [blood-meshoptimizer](https://github.com/lassenordahl/blood-meshoptimizer) - Port of meshoptimizer for mesh simplification, levels of detail, and vertex cache, overdraw and fetch optimization. ([demo](https://lassenordahl.github.io/blood-meshoptimizer/))
- [blood-note](https://github.com/andcross-studio/blood-note) - Early-stage typesetter: styled text and a width in, positioned lines out.
- [blood-pixel](https://github.com/ibraschwan/blood-pixel) - Screenshot diff for visual regression tests that follows pixelmatch's rules, with its own PNG decoder, changed-area boxes and a WebAssembly build.
- [blood-totem](https://github.com/neiii/blood-totem) - Unofficial port of the TOTEMui instrument components (faders, meters, scopes and readouts) for native apps.
- [blood-webgl](https://github.com/yusakman/blood-webgl) - WebGL2 bindings and a testable host contract, including an in-VM record host.
- [Bloodline (mattmartinez)](https://github.com/mattmartinez/Bloodline) - Visualizes a Git repository as an animated circulatory system.
- [bloodmagic](https://github.com/voidfab/bloodmagic) - Modular UI, graphics and audio toolkit with GPU primitives, plugin architecture and WebAssembly playgrounds. ([demo](https://voidfab.github.io/bloodmagic/))
- [BloodMesh](https://github.com/saahiyo/BloodMesh) - Image studio that reconstructs photos from geometric shapes, with layer exploration and vector export, running on WebAssembly. ([demo](https://bloodmesh.pages.dev))
- [Bloodmoon](https://github.com/Tanaboonnnnn/bloodmoon) - Physically-based path tracer.
- [bloodvh](https://github.com/lassenordahl/bloodvh) - Bounding volume hierarchy library for triangle meshes: raycasts, mouse picking, closest-point queries and collision detection. ([demo](https://lassenordahl.github.io/bloodvh/))
- [Bloody Hopalong](https://github.com/Aditeya/bloody-hopalong) - Real-time Barry Martin Hopalong orbit visualizer with parallel CPU and Metal GPU particle renderers.
- [Bloody Letters](https://github.com/EntasisLabs/bloody-letters) - Hemoglyph, a capability package that renders Grapheme UI applications through Blood's native GPU UI toolkit.
- [BTaffy](https://github.com/six-tech/BTaffy) - Port of the Taffy CSS layout engine covering Flexbox, Grid, Block and Float. ([demo](https://six-tech.github.io/BTaffy/))
- [Clot](https://github.com/TeodorVecerdi/claude-clot-engine) - Small 3D engine and scene editor with physics and scripting that runs in the browser as WebAssembly without a GPU. ([demo](https://vecerdi.ai/claude-clot-engine/dist/))
- [dapple](https://github.com/wlkr-si/dapple) - CPU ray tracer with caustics, physics and sound, with a WebAssembly build and MCP support. ([demo](https://dapple.wlkr.si))
- [Eyedrops](https://github.com/akontadakis/eyedrops) - Claude Code skill with 27 looks for films made in Anomaly's Bloodshot film studio, such as soft shadows, night fog, water and squash and stretch, written in Blood. ([video](https://github.com/akontadakis/eyedrops/raw/main/docs/media/demo.gif))
- [hemocharts](https://github.com/fcaravaca/hemocharts) - Data visualization library with a zero-dependency core and SVG and WebAssembly canvas renderers; an experiment. ([demo](https://fcaravaca.github.io/hemocharts/))
- [hemoglyph](https://github.com/Abaans/hemoglyph) - Icon maker for macOS and the command line that draws matching, animated icons from short text recipes and exports SVG, PNG and Lottie, with an MCP server. ([demo](https://hemoglyph.abaans.dev/))
- [liquid-blood](https://github.com/Abaans/liquid-blood) - Liquid glass renderer for macOS and Linux that bends and lights what is behind a shape, with a command line tool and an MCP server. ([demo](https://liquidblood.abaans.dev/))
- [Lull](https://github.com/wlkr-si/lull) - Painted idle-screen worlds lit by the real sun and moon, with scenes defined in one file.
- [Mandelblood](https://github.com/fbehrens/mandelblood) - Deep-zoom Mandelbrot explorer compiled to WebAssembly. ([demo](https://mandelblood.aufb.de/))
- [retina](https://github.com/BenGFly/retina) - GPU path tracer built for AI agents that make films.
- [splatpack](https://github.com/splat3d/splatpack) - Packs 3D Gaussian splat PLY files into the SOG format on the CPU.
- [The Last Elevator](https://github.com/Adolanium/the-last-elevator) - 45-second short film rendered entirely by a path tracer written in Blood.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🎮 Games and Game Engines

_Games, engines and interactive worlds._

- [bfps](https://github.com/ssebastianoo/bfps) - Multiplayer browser first-person shooter whose game and server share the same Blood code, running as WebAssembly in the page. ([demo](https://bfps.gir8.it))
- [Blood Arcade](https://github.com/luispfreitas/blood-arcade) - Small browser games compiled to WebAssembly modules with no imports.
- [Blood Engine](https://github.com/4cecoder/bloodengine) - Early 3D game engine for Apple silicon Macs, with netcode, physics, cloth, crowds of animated people and a walkable seaside Rio town.
- [Blood for Playdate](https://github.com/kubukoz/playdate-blood) - Library with the full Playdate C API, build script for the Simulator and console, and an example game.
- [Blood Machine](https://github.com/LordEmonad/Blood-Machine) - Programmable mechanical computer inside a game, with two CPUs, a live assembly workshop and a DOOM port.
- [Blood of Duty](https://github.com/nearbycoder/blood-of-duty) - Five-a-side browser FPS where everyone is made of blood, drawn with WebGPU. ([demo](https://nearbycoder.github.io/blood-of-duty/))
- [Blood QBSP](https://github.com/gsimone/blood-qbsp) - Incremental Quake map compiler that builds BSP29 and BSP2 maps with collision, parallel visibility and bounced RGB lighting.
- [Blood Royale](https://github.com/luiscleto/bloodroyale) - Browser battle royale set in Hell for one player or hundreds, using WebGL2, WebAssembly and WebSockets. ([demo](https://cleto.dev/bloodroyale/))
- [Blood Runner](https://github.com/tonyler/blood-runner) - Small playable 3D city-block traversal demo for native Linux X11 and WebAssembly. ([demo](https://tonyler.github.io/blood-runner/))
- [Blood Squared](https://github.com/wmfeht/blood-squared) - Port of the 1997 game Blood derived from NBlood, running as WebAssembly with a WebGL2 renderer. ([demo](https://wmfeht.github.io/blood-squared/))
- [blood-spacemolt](https://github.com/ericfode/blood-spacemolt) - SpaceMolt game client with typed WebSocket API messages, a single poll loop for many connections and a fake game server for tests.
- [Blood2D](https://github.com/sapatevaibhav/blood2D) - Code-first 2D game framework for native Android games, with Aseprite decoding; independent and pre-alpha.
- [BloodCraft](https://github.com/smile-minecraft/BloodCraft) - Headless Minecraft bot engine with a CLI, MCP server and Python SDK for decision models.
- [bloodsweeper](https://github.com/luiscleto/bloodsweeper) - Minesweeper with a no-guess assist and a blood theme, interface included. ([demo](https://cleto.dev/bloodsweeper/))
- [bqtools](https://github.com/phughesmcr/bqtools) - Quake tools: a QuakeC compiler, a virtual machine and translators in both directions between QuakeC and Blood.
- [Hell House](https://github.com/nearbycoder/hell-house) - First-person horror game that runs in the browser, drawn with WebGPU. ([demo](https://nearbycoder.github.io/hell-house/play/))
- [Marrow](https://github.com/MarrowMC/marrow) - Standalone Minecraft mod loader with live reload and headless testing.
- [Only Blood](https://github.com/nearbycoder/only-blood) - WebGL platformer where you climb out of a living body that is filling with blood. ([demo](https://nearbycoder.github.io/only-blood/))
- [OpenARK](https://github.com/Noisemaker111/OpenARK) - Work-in-progress rebuild of the ARK: Survival Evolved client, desktop app and dedicated server from real game files.
- [Parallel Worlds](https://github.com/Taskmaster-1/parallel-worlds) - Small city simulation that runs two futures side by side so you can change one thing and compare the outcomes. ([demo](https://taskmaster-1.github.io/parallel-worlds/))
- [pokeblood](https://github.com/polentino/pokeblood) - Pokemon Red rebuilt from a translation of pret/pokered and compiled to WebAssembly to run in the browser. ([demo](https://polentino.github.io/pokeblood))
- [Pulse](https://github.com/michidk/pulse) - AI-native 3D game engine with Vulkan, Rapier physics, a WebGPU build and a CLI that lets coding agents run and test games headlessly. ([demo](https://michidk.github.io/pulse/))
- [Qooked](https://github.com/donpimponnousacondom-afk/qooked) - Port of Quake (1996) with ray traced lighting, HDR and a chainsaw; Linux first, Windows 11 alpha.
- [Rakt Engine](https://github.com/notakshayp/rakt) - Game engine with Metal shaders on Apple Silicon where agents can play scenes and replay bugs.
- [Vapor](https://github.com/gcole14/Vapor) - Native Windows game library client unifying Steam, Riot, Battle.net, Epic, EA, Minecraft and RSI games.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🎧 Audio, Video and Media

_Audio, music, video, speech and media tooling._

- [arteria](https://github.com/regueiroangel/arteria) - Motion graphics renderer that turns a JSON scene file into an MP4, designed for use by agents.
- [av1enc](https://github.com/librelifecode/av1enc) - AV1 video encoder that turns Y4M input into IVF output.
- [Bandage](https://github.com/Yabuk/bandage) - Written music toolkit: Alda-subset text to notes, Standard MIDI in and out, harmony checks, SVG piano roll and a SoundFont 2 player.
- [blood-av](https://github.com/ibraschwan/blood-av) - ffmpeg alternative for WAV, FLAC and Y4M with ffmpeg's command line: sample formats, trims, volume, afade, resampling, crop/flip/scale.
- [blood-srt](https://github.com/ibraschwan/blood-srt) - Streaming SRT and WebVTT tool: shift timings, convert between formats, fix overlaps, merge tracks and report reading speed.
- [blood-wave](https://github.com/ibraschwan/blood-wave) - Waveform peaks from PCM and float WAV files, written as JSON, audiowaveform's .dat format or SVG.
- [Bloodcast](https://github.com/alexeira/bloodcast) - Early alpha native macOS screen recorder that automatically zooms to follow your pointer.
- [Bloodshot (DaniGarridoNunez)](https://github.com/DaniGarridoNunez/bloodshot) - Native Mac screen recorder and editor with automatic zooms, camera overlay, captions and an MCP server.
- [bloodyframes](https://github.com/tuancookiez-hub/bloodyframes) - Videos from code: SVG, captions, footage, sound, shaders and 3D. A rewrite of fframes.
- [BloodyMary](https://github.com/seed-blocks/BloodyMary) - Animation engine for AI agents that turns a JSON scene with characters, type and sound into a video and reports faults in the movement. Pre-release, for Macs with Apple silicon. ([demo](https://bloodymary.dev), [video](https://youtu.be/z5wDw3ciYVc))
- [converfree](https://github.com/sxoni/converfree-Blood) - Windows video-to-WebM batch converter with a native interface, using AV1 and Opus.
- [Murmur](https://github.com/mattmartinez/Murmur) - Background dictation for Hyprland.
- [remux](https://github.com/8bury/remux.blood) - Reads, writes and remuxes MKV, WebM, MP4 and MOV files in pure Blood.
- [Rushes](https://github.com/ansh2822/rushes) - Shows what a coding agent changes in your videos, pictures and films made in code while it works, circles the changes and keeps every version, for Macs with Apple silicon. ([demo](https://ansh2822.github.io/rushes/), [video](https://x.com/akanshu028/status/2139289494058840308))
- [Silt](https://github.com/ConnMaz/blood-vst3) - Saturation effect whose Blood code runs both as a Windows VST3 plugin and as a WebAssembly demo in the browser, with a check against the native output. ([demo](https://connmaz.github.io/blood-vst3/))
- [siri-tts](https://github.com/harsh2204/siri-tts) - On-device text-to-speech for Apple silicon Macs using Siri voices, with a CLI, a local HTTP API, WAV/CAF/PCM export and word timings.
- [Systole](https://github.com/GabrielCoelhoCruz/systole) - Native Mac music player for Spotify, Audius and local files.
- [Trauma](https://github.com/davidsmorais/trauma) - Meeting recorder for Linux and Windows 11 that transcribes, labels speakers and writes summaries on your computer, saved as Markdown.
- [YuE2 (yue2-web)](https://github.com/khromov/yue2-web/tree/main/blood) - Lyrics-to-song generation: a Blood port of Ruach Studio's YuE song engine that drives Metal on Apple GPUs and Vulkan on Linux and Windows.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🍎 OS and Platform Integration

_Bindings and tools for macOS, Linux, Wayland, Windows and hardware._

- [blood-clicks](https://github.com/msalexms/blood-clicks) - Right, middle and side mouse click support for Blood programs on Windows and X11.
- [blood-embedded](https://github.com/Saie12/blood-embedded) - Bare-metal embedded toolkit with a HAL, a host simulator and STM32 NUCLEO-F446RE examples, using LLVM IR retargeting. ([demo](https://saie12.github.io/blood-embedded/))
- [blood-filedrop](https://github.com/msalexms/blood-filedrop) - Receives files dropped on a window from Windows Explorer.
- [blood-wayland](https://github.com/Levi1Queda/blood-wayland) - Generate typed Wayland client and server bindings from XML with direct libwayland FFI and test an xdg-shell window in headless Linux CI.
- [blood-wayland-shm](https://github.com/adonm/blood-wayland-shm) - Wayland shared-memory window backend with client-side decorations and a software compositor for Blood's ui package.
- [blood-winshells](https://github.com/msalexms/blood-winshells) - Finds installed shells on Windows and Linux, including PowerShell, Git Bash and WSL.
- [bwl](https://github.com/ribelo/bwl) - Pure-Blood Wayland wire codec, protocol codegen, headless compositor and client library.
- [Curfew](https://github.com/adelvillar1/curfew) - Native macOS system observatory and safe cleaner for leftovers from coding-agent sessions, with a window app and a CLI.
- [homebridge-amazon-smart-plug](https://github.com/brandonarrindell/homebridge-amazon-smart-plug) - Homebridge plugin that exposes Amazon Smart Plugs to Apple Home and Siri through the unofficial Alexa API.
- [homebridge-powerview-gen2](https://github.com/brandonarrindell/homebridge-powerview-gen2) - Homebridge plugin to control PowerView Gen 2 shades and scenes through Apple Home and Siri (unofficial).
- [Lark](https://github.com/adonm/lark) - Household voice assistant with ESP32-S3 touchscreen terminals, local speech recognition and synthesis, intercom, timers and weather.
- [macml-blood](https://github.com/pottekkat/macml-blood) - Bindings for Apple's on-device Vision, Speech, Natural Language, Translation and Foundation Models frameworks.
- [native-kit](https://github.com/danielwh2/native-kit) - macOS SDK for background browser automation, embedded WebKit and Apple Silicon media.
- [prana](https://github.com/mark-groves/prana) - Hardware companion, read-only diagnostics CLI and UEFI firmware inspector for the Lenovo Yoga Pro 9 16IMH9 on Omarchy Linux.
- [rofi-monitor-selector-blood](https://github.com/gmatheu/rofi-monitor-selector-blood) - Port of rofi-monitor-selector, a rofi menu for switching XRandR monitor outputs on and off.
- [sennctl](https://github.com/binoverfl0w/sennctl) - Controls Sennheiser MOMENTUM 5 headphones from the Linux terminal. Unofficial.
- [skbd-blood](https://github.com/starkwm/skbd-blood) - Experimental Blood port of skbd, the macOS keyboard shortcut daemon.
- [stark-blood](https://github.com/starkwm/stark-blood) - Blood libraries for macOS system services: global hotkeys, app lifecycle, timers and fd watching.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## ⚙️ Systems, Runtimes and Emulators

_Kernels, virtual machines, language runtimes, compilers and emulators._

- [bcsx2](https://github.com/maria-rcks/bcsx2) - PlayStation 2 emulator for macOS and Linux.
- [bernel](https://github.com/maria-rcks/bernel) - A kernel that runs Linux programs.
- [blibc](https://github.com/maria-rcks/blibc) - C library intended as a replacement for glibc.
- [Blood OS](https://github.com/rezk2ll/blood-os) - Desktop operating system written from the boot sector to the web browser, with no Linux underneath.
- [blood-workers](https://github.com/ericfode/blood-workers) - Isolated worker processes with deadlines, memory limits and restarts.
- [BloodLoss](https://github.com/LevitateOS/bloodloss) - Tools of a Linux distribution where your own AI agent looks after the system and a breaking change has a way back: package manager, A/B roots, MCP server.
- [BloodVessel](https://github.com/z99wE/BloodVessel) - Container engine written in Blood: content-addressed blob store, OCI image verification, streaming SHA-256 and verified rootfs assembly, without a daemon.
- [bloopsub](https://github.com/fathiraz/bloopsub) - In-memory Google Cloud Pub/Sub emulator with gRPC and REST, for local development and tests. ([demo](https://fathiraz.github.io/bloopsub/), [video](https://github.com/user-attachments/assets/6c5f1e40-ca60-4f2e-8ff6-f1c5f869a9c6))
- [blu](https://github.com/cortesi/blu) - Embeddable Luau runtime with type checker, bytecode compiler, VM and WebAssembly playground.
- [bsys](https://github.com/maria-rcks/bsys) - Single program that boots a Linux machine, acting as init, service manager and package manager.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🔬 Science, Math and Data

_Numerics, data analysis, bioinformatics and machine learning._

- [Blood AI (BML)](https://github.com/mozayed007/BML) - Independent machine learning and scientific computing stack with arrays, DataFrames, statistics, deep learning, vision and optional CUDA.
- [blood-geo](https://github.com/adonm/blood-geo) - Geospatial library with WKB, WKT and GeoJSON, an R-tree, CRS transforms, H3 and vector tiles.
- [blood-hnsw](https://github.com/adonm/blood-hnsw) - SIMD vector similarity kernels and an HNSW approximate nearest-neighbor index in pure Blood.
- [blood-numerics](https://github.com/gamenerds/blood-numerics) - Numerical packages including numpy-compatible random numbers, FFT, curves, marching cubes and OpenCV-compatible drawing and filters.
- [blood-touchstone](https://github.com/ibraschwan/blood-touchstone) - Batch analysis of Touchstone .sNp files for RF and antenna work: resonance, bandwidth below a threshold and VSWR, as CSV or JSON.
- [bloodsheds](https://github.com/raythurman2386/bloodsheds) - Port of pysheds for raster hydrology with a CLI and WebAssembly build.
- [gyrase](https://github.com/zaydiscold/gyrase) - Searches, aligns, translates and cleans DNA and protein files on Mac and Linux.
- [Hematite](https://github.com/desboisGIT/hematite) - NumPy-style f32 and f64 arrays with views, broadcasting, statistics, linear algebra and matrix products. ([demo](https://desboisgit.github.io/hematite/))
- [Heme](https://github.com/useCallback/heme) - Machine learning library: tensors and autograd, LLM training and LoRA, CPU inference with an OpenAI-compatible server, safetensors, GGUF, ONNX, tokenizers and DataFrames.
- [hnsw (superintelligenceco)](https://github.com/superintelligenceco/hnsw) - SIMD-accelerated HNSW approximate nearest neighbor vector index.
- [kicad-blood](https://github.com/nyaaarc/kicad-blood) - Pre-alpha clean-room KiCad rewrite with a headless CLI, DRC/ERC, fabrication exports and an MCP server.
- [microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) - Minimal, dependency-free GPT training and inference.
- [simpulse](https://github.com/gernot-ohner/simpulse) - Discrete-event simulation library with the resource types, events and interrupts of SimPy, plus random-number streams, replications and confidence intervals. ([demo](https://simpulse.ohner.dev))

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🔐 Security

_Security tooling, scanners and formal verification. Blood's own crypto and TLS are unaudited._

- [Blood Oath](https://github.com/komplexkonjugat/blood-oath) - Proves requires/ensures contracts on Blood functions or returns a counterexample, with Lean 4 cross-checks.
- [Blood Scanner](https://github.com/hashgraph-online/blood-scanner) - Static security scanner and trust scoring for Blood projects, also available as a GitHub Action.
- [blood-credentials](https://github.com/msalexms/blood-credentials) - Saves, reads and deletes secrets in the Windows Credential Manager and the Linux Secret Service over D-Bus.
- [blood-oauth](https://github.com/ericfode/blood-oauth) - OAuth 2.1 authorization server with Model Context Protocol sign-in rules.
- [blood-passkey](https://github.com/ericfode/blood-passkey) - Passkey (WebAuthn) sign-in.
- [BloodChef](https://github.com/slfg/bloodChef) - Single-binary CyberChef-style CLI for encoding, hashing, regex and forensics pipelines.
- [BloodLog](https://github.com/0xkernveil/BloodLog) - Local streaming log analysis engine with VRL remapping, Sigma detection, temporal correlation and process trees.
- [BloodTriage](https://github.com/0xkernveil/BloodTriage) - Preflight security scanner for AI model packages and release binaries from Hugging Face, Ollama and local files.
- [Hemlock](https://github.com/bunkerlab-net/hemlock) - Identity and access management server reimplementing Keycloak, with PostgreSQL and SQLite support; still a target design.
- [html-sanitizer](https://github.com/distortriver/html-sanitizer.blood) - HTML sanitizer that cleans untrusted HTML against an allowlist to prevent XSS, in the spirit of ammonia and DOMPurify.
- [Sherlock Blood](https://github.com/irazasyed/sherlock-blood) - Experimental native port of Sherlock that searches for a username across many social networks.
- [tfscan-blood](https://github.com/shramanb113/tfscan-blood) - Runs 375 of checkov's AWS Terraform checks from a single Blood binary, with a pre-commit hook and a GitHub Action.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## 🧩 Libraries and Utilities

_General-purpose libraries that do not fit a more specific category._

- [4ad-blood](https://github.com/tombell/4ad-blood) - Port of 4ad.js that parses and rolls dice syntax like 2d20+2 with basic modifiers.
- [aorte](https://github.com/elcoosp/aorte) - CLI experience layer for Blood: man pages, shell completions, config provenance and a zero-allocation argv scanner.
- [BDtcg](https://github.com/six-tech/BDtcg) - Design-token core, expressions and two-stage codegen for DTCG 2025.10, ported from dXn.Dtcg. ([demo](https://six-tech.github.io/BDtcg/))
- [Bi18n](https://github.com/six-tech/Bi18n) - Unicode MessageFormat 2 translation workspace, ported from dXn.I18n. ([demo](https://six-tech.github.io/Bi18n/))
- [BIntl](https://github.com/six-tech/BIntl) - Internationalization workspace covering CLDR, UCA, IANA time zones and ECMA-402, ported from dXn.Intl. ([demo](https://six-tech.github.io/BIntl/))
- [biopsy](https://github.com/rvcas/biopsy) - Miette-inspired pretty diagnostic and error reporting for terminals.
- [BJs](https://github.com/six-tech/BJs) - Swappable JavaScript and TypeScript engine, analyzer and compiler workspace with QuickJS-NG and OXC backends. ([demo](https://six-tech.github.io/BJs/))
- [blood-aws](https://github.com/adonm/blood-aws) - AWS SigV4 request signer, S3 XML handling, S3 Tables ARN parsing and multi-cloud URI library in pure Blood.
- [blood-dotenv](https://github.com/oieduardorabelo/blood-dotenv) - Dotenv library that reads environment variables with .env file fallback or parses .env text directly.
- [blood-fault](https://github.com/ibraschwan/blood-fault) - Fault injection layer for std.sys.Fs in tests: fail chosen calls or fill the disk, log every call, and sweep every failure point.
- [blood-kit](https://github.com/monikalnbo/blood-kit) - General-purpose library with math, strings, collections, JSON, time, random, logging, crypto, schema validation and testing modules.
- [blood-mail](https://github.com/simciudev/blood-mail) - Compose HTML or plain-text email and send it through SMTP or 15 email providers, with an in-memory outbox for tests.
- [blood-nfd](https://github.com/tedin7/blood-nfd) - Unicode NFD decomposition and accent-insensitive text folding for search.
- [blood-qr](https://github.com/adonm/blood-qr) - ISO/IEC 18004 QR code encoder with a terminal half-block renderer.
- [blood-token](https://github.com/arihantbansal/blood-token) - Solana SPL token transfer program written in Blood.
- [blood58](https://github.com/echohtp/blood58) - Drop-in bs58 replacement: Base58 for JavaScript, written in Blood and shipped as WebAssembly. ([demo](https://echohtp.github.io/blood58/))
- [BReactive](https://github.com/six-tech/BReactive) - Framework-independent reactive state and incremental collections, ported from dXn.Reactive. ([demo](https://six-tech.github.io/BReactive/))
- [cicatrix](https://github.com/elcoosp/cicatrix) - Incremental computation engine for Blood: memoized queries, dependency scars, red-green validation and early cutoff.
- [clot (elcoosp)](https://github.com/elcoosp/clot) - Struct-first ORM for Blood with typed SQLite entities, batched relations and never-drop migrations.
- [coag](https://github.com/elcoosp/coag) - Campaign engine for Blood's property-testing and fuzzing stack: persistent corpus, parallel coverage-guided runs and replayable witnesses.
- [fibrine](https://github.com/elcoosp/fibrine) - CRDT library for Blood (LWW/MV registers, OR-Set, PN-counter, RGA and Fugue text, undo, Merkle range sync) whose merge laws are proven in-language.
- [glotte](https://github.com/elcoosp/glotte) - CLDR internationalization for Blood: MessageFormat 2, UCA collation and zero runtime parsing.
- [humanize.blood](https://github.com/infinitytmbots/humanize.blood) - Formats numbers, byte sizes, durations and times as readable text.
- [libphonenumber.blood](https://github.com/distortriver/libphonenumber.blood) - Port of Google's libphonenumber to parse, validate and format international phone numbers.
- [Man UI](https://github.com/andcross-studio/man-ui) - Early library for list behavior, motion and screen reader stops in Blood apps; you draw the visuals.
- [parla-blood](https://github.com/parlajs/parla-blood) - Typed i18n where a macro reads ICU and MessageFormat 2 messages at compile time. ([demo](https://parlajs.github.io/parla-blood/))
- [thrombin](https://github.com/elcoosp/thrombin) - Typed errors and diagnostics for Blood: derive once, render terminal, JSON, logs and CI.
- [trabecule](https://github.com/elcoosp/trabecule) - Approximate nearest-neighbour index in pure Blood: HNSW over BLAS distances, IVF/PQ, in-language graph invariants.
- [uuid (superintelligenceco)](https://github.com/superintelligenceco/uuid) - UUID (v4, v5, v7), ULID and NanoID library with zero-allocation parsing and formatting.

<div align="right"><a href="#contents">back to contents ↑</a></div>

## Contributing

Built something in Blood, or found a good resource? Add it. Read [CONTRIBUTING.md](CONTRIBUTING.md), then open a pull request that edits `data/projects.json` (the README and the website are generated from it), or [open an issue](https://github.com/ibraschwan/awesome-blood/issues/new) with the link.

A project belongs here when its source is public, it contains Blood code, and its description says what it does without unverified claims.

## License

The list is released under [CC0 1.0](LICENSE). Each linked project keeps its own license. Blood is a project of Anomaly; this list is independent and not affiliated with Anomaly.

<!-- Keywords: Blood programming language, Blood lang, blood-lang, Blood language projects, Blood libraries, Blood packages, Blood tools, awesome Blood, made with Blood, Anomaly Blood, blood-lang.org -->
