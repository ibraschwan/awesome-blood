#!/usr/bin/env python3
"""Build README.md (and the website, when site/ exists) from data/*.json.

Python standard library only. Run from the repository root:

    python3 scripts/build.py           # write README.md and site/dist
    python3 scripts/build.py --check   # fail if README.md is out of date
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SITE_URL = "https://useblood.dev"


def load():
    cats = json.loads((DATA / "categories.json").read_text())
    projects = json.loads((DATA / "projects.json").read_text())
    return cats, projects


def validate(cats, projects):
    errors = []
    ids = {c["id"] for c in cats}
    seen_urls, seen_names = set(), set()
    for p in projects:
        where = p.get("name", "?")
        for key in ("name", "url", "cat", "desc"):
            if not p.get(key):
                errors.append(f"{where}: missing {key}")
        if p.get("cat") not in ids:
            errors.append(f"{where}: unknown category {p.get('cat')!r}")
        url = p.get("url", "")
        if urlparse(url).scheme != "https":
            errors.append(f"{where}: url must be https: {url}")
        key = url.rstrip("/").lower()
        if key in seen_urls:
            errors.append(f"{where}: duplicate url {url}")
        seen_urls.add(key)
        if p["name"].lower() in seen_names:
            errors.append(f"{where}: duplicate name")
        seen_names.add(p["name"].lower())
        desc = p.get("desc", "")
        if not desc.endswith("."):
            errors.append(f"{where}: description must end with a period")
        if len(desc) > 200:
            errors.append(f"{where}: description longer than 200 characters")
        for k in ("demo", "video_url"):
            if k in p and urlparse(p[k]).scheme != "https":
                errors.append(f"{where}: {k} must be https")
    if errors:
        sys.exit("data errors:\n  " + "\n  ".join(errors))


def anchor(title):
    """GitHub's heading anchor: lowercase, drop punctuation and emoji, spaces to hyphens."""
    a = title.lower()
    a = re.sub(r"[^\w\- \ufe0f]", "", a)  # GitHub keeps emoji variation selectors
    return a.replace(" ", "-")


def grouped(cats, projects):
    out = []
    for c in cats:
        items = [p for p in projects if p["cat"] == c["id"]]
        if c["id"] not in ("official", "videos"):
            items.sort(key=lambda p: (not p.get("official"), p["name"].lower()))
        if items:
            out.append((c, items))
    return out


def md_line(p):
    extras = []
    if p.get("demo"):
        extras.append(f"[demo]({p['demo']})")
    if p.get("video_url"):
        extras.append(f"[video]({p['video_url']})")
    tail = f" ({', '.join(extras)})" if extras else ""
    mark = " `official`" if p.get("official") and p["cat"] != "official" else ""
    return f"- [{p['name']}]({p['url']}){mark} - {p['desc']}{tail}"


def render_readme(cats, projects):
    groups = grouped(cats, projects)
    count = sum(1 for p in projects if p["cat"] not in ("videos",))
    featured = [p for p in projects if p.get("featured")]
    L = []
    L.append('<div align="center">')
    L.append("")
    L.append('<img src="assets/logo.svg" alt="A red blood drop" width="96">')
    L.append("")
    L.append("# Awesome Blood")
    L.append("")
    L.append("**A curated list of projects, libraries, tools and resources for the [Blood programming language](https://blood-lang.org).**")
    L.append("")
    L.append(f"[Website]({SITE_URL}) · [Contents](#contents) · [Contribute](#contributing) · [Blood on GitHub](https://github.com/anomalyco/blood)")
    L.append("")
    L.append("</div>")
    L.append("")
    L.append("Blood is a systems programming language by [Anomaly](https://anoma.ly) that compiles to native code and WebAssembly. "
             "It checks ownership at compile time without a garbage collector, lets functions declare the services they use "
             "(so tests can replace the file system, clock or network), and ships with incremental checking, property-based testing "
             "and a large standard library.")
    L.append("")
    L.append("> [!WARNING]")
    L.append("> Blood is pre-alpha and changes without backward compatibility. Its own cryptography and TLS are unaudited. "
             "Community projects here are independent of Anomaly; check each one before you depend on it.")
    L.append("")
    L.append(f"Every entry links to a public source. Projects in the list contain Blood code, checked by looking for `.blood` files in the repository. "
             f"{count} projects and resources so far, plus videos.")
    L.append("")
    if featured:
        L.append("## Featured")
        L.append("")
        for p in featured:
            L.append(md_line(p))
        L.append("")
    L.append("## Contents")
    L.append("")
    for c, items in groups:
        L.append(f"- [{c['icon']} {c['title']}](#{anchor(c['icon'] + ' ' + c['title'])})")
    L.append("- [Contributing](#contributing)")
    L.append("")
    for c, items in groups:
        L.append(f"## {c['icon']} {c['title']}")
        L.append("")
        L.append(f"_{c['blurb']}_")
        L.append("")
        for p in items:
            L.append(md_line(p))
        L.append("")
        L.append('<div align="right"><a href="#contents">back to contents ↑</a></div>')
        L.append("")
    L.append("## Contributing")
    L.append("")
    L.append("Built something in Blood, or found a good resource? Add it. Read [CONTRIBUTING.md](CONTRIBUTING.md), then open a pull request "
             "that edits `data/projects.json` (the README and the website are generated from it), or [open an issue]"
             "(https://github.com/ibraschwan/awesome-blood/issues/new) with the link.")
    L.append("")
    L.append("A project belongs here when its source is public, it contains Blood code, and its description says what it does without unverified claims.")
    L.append("")
    L.append("## License")
    L.append("")
    L.append("The list is released under [CC0 1.0](LICENSE). Each linked project keeps its own license. "
             "Blood is a project of Anomaly; this list is independent and not affiliated with Anomaly.")
    L.append("")
    L.append("<!-- Keywords: Blood programming language, Blood lang, blood-lang, Blood language projects, Blood libraries, Blood packages, "
             "Blood tools, awesome Blood, made with Blood, Anomaly Blood, blood-lang.org -->")
    L.append("")
    return "\n".join(L)


def main():
    check = "--check" in sys.argv
    cats, projects = load()
    validate(cats, projects)
    readme = render_readme(cats, projects)
    target = ROOT / "README.md"
    if check:
        if target.read_text() != readme:
            sys.exit("README.md is out of date: run python3 scripts/build.py")
    else:
        target.write_text(readme)
    site = ROOT / "site" / "build_site.py"
    if site.exists() and not check:
        import importlib.util
        spec = importlib.util.spec_from_file_location("build_site", site)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.build(cats, projects, grouped(cats, projects))
    print(f"ok: {len(projects)} entries in {len(grouped(cats, projects))} categories")


if __name__ == "__main__":
    main()
