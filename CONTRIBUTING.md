# Contributing to Awesome Blood

Thanks for helping people find good Blood projects. The README and the website at
[useblood.dev](https://useblood.dev) are both generated from `data/projects.json`, so that file
is the only one you need to edit.

## What belongs here

- **Public source.** The project links to a public repository or an official page.
- **Real Blood code.** The repository contains `.blood` files, or the project is a tool made
  specifically for Blood (an editor plugin, a package index, a learning resource).
- **Honest description.** Say what it does in one sentence. Leave out speed multipliers,
  benchmark numbers, star counts and words like "fastest" unless the project's own repository
  shows how to reproduce them, and even then prefer a plain description.
- **Not harmful.** No malware, botnets or tools whose main purpose is abuse.

Previews without source, placeholder repositories and unrelated projects that only use the
`blood` or `blood-lang` topic are left out.

## Add an entry

1. Add an object to `data/projects.json`:

   ```json
   {"name": "my-project", "url": "https://github.com/me/my-project", "cat": "devtools",
    "desc": "One sentence that says what it does."}
   ```

   - `cat` is one of the `id` values in `data/categories.json`.
   - `desc` ends with a period and is at most 200 characters.
   - Optional fields: `demo` (a live demo URL) and `video_url` (a demo video by the author).
2. Run `python3 scripts/build.py`. It validates the data and regenerates `README.md` and the site.
3. Open a pull request with the data change and the regenerated files.

You can also [open an issue](https://github.com/ibraschwan/awesome-blood/issues/new) with the link
and a sentence about the project.

## Videos

Add videos to the `videos` category. A project demo should come from the project's author.
For reviews, write that any benchmark results are the reviewer's own.
