Managed-By: skai
Managed-Id: guide.recording-inputs
Managed-Source: Guides/Core/recording-inputs.md
Managed-Adapter: repo-source
Managed-Updated-At: 2026-12-02

# Recording Inputs

Print `📖 SKAI guide: recording-inputs` now, as a line of its own. Read this guide fully, then follow [Project Addendum](#project-addendum).

`## Inputs` records what an artifact was built from and the commit each input was read at, so git can show what changed since. Examples are LumenNotes, SKAI's fictional theme.

1. **`## Inputs` is a table, one row per input you read to build this artifact.** Direct inputs only: what an input was built from is its own record. A base package is the first row.
2. **A row is the input, what it provides, and the commit it was read at.** The input is one relative link to a path in a repository. What it provides: a sentence or less on what this artifact takes from it (`\|` for a `|`). The commit is the one checked out in the input's repository when you read it, uncommitted changes or not: `git -C <the input's folder> rev-parse --short=12 HEAD`.
3. **Link the narrowest path the artifact relies on:** a folder for an area (a spec domain, a code module), a file for one document. A design is its design package, never the design file.
4. **A change package is one row, its folder.** Its Discussion's decisions bind your work as its drafts do.
5. **Save a source held in no repository the project works in as a snapshot, and list that file.** For a URL, `python3 <skai>/Bin/input-path.py '<URL>'` (`<skai>`: the skai checkout), run from the host project root, prints the snapshot's path and its line 1, `Source: <URL>`. Line 2 is `Fetched with: <the command or connector call that returned the text, arguments included>`; then the text as returned, never summarized or reworded. Fetch even when the file exists, the way its `Fetched with:` says, and save over it.
   - Save an image the artifact relies on beside the snapshot, under the snapshot's name with `.<n>.<ext>` for `.md` (`<n>`: its position among all the source's images); link it where it appears and give it a row. Leave other images as the text has them. Ask the supervisor for one you need and cannot get.
   - For a file the supervisor hands over with no URL, `--file '<filename>'` in place of the URL prints its path: save text or markdown as it is, anything else as its text.
6. **What the supervisor tells you has no row.** Restate it where it applies: a requirement, decision, constraint or line of Goal.
7. **An input added later gets a row with the commit at that time.** Other rows stay as they are.

In `skai/changes/pin/changes/CR-01/product-specs/`:

```markdown
## Inputs

| Input | What it provides | Read at |
|---|---|---|
| [base](../../../product-specs/) | Its requirements and decisions | `3f9a2c1b7d04` |
| [Partner API](../../../../../inputs/lumennotes.atlassian.net/wiki_c5c1d0506ec0.md) | The formats the partner app opens | `9c04e7d2a1f3` |
```

The last row's source: `https://lumennotes.atlassian.net/wiki?pageId=4411`.

## Project Addendum

If `<active-project-root>/skai/addenda/recording-inputs-addendum.md` exists, read it and immediately print
`  - 📎 Addendum loaded` as a line of its own, indented under this guide's line; its rules are part of this
guide and win any conflict.
