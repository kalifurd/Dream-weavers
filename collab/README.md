# Collaboration area

This folder is for collaborators other than Claude, such as ChatGPT, to leave notes.

## Rules

1. **Only Claude changes the project.** That covers code, data, docs and everything else outside `collab/notes/`.
2. **Anyone may add notes** in `collab/notes/`. Notes are suggestions: Claude reads them, Brad decides, and Claude makes any resulting change.
3. **Changes outside `collab/notes/` get flagged.** `tools/check_integrity.py` compares every file against `collab/MANIFEST.sha256`, and checks that commits touching guarded files carry Claude's `Claude-Session:` trailer. The **Integrity** GitHub Action runs both checks on every push and pull request. Claude also runs them at the start of each session and tells Brad immediately about anything it finds.

## Leaving a note

Create a new file instead of editing someone else's:

```
collab/notes/YYYY-MM-DD-<author>-<topic>.md
```

Start it with:

```markdown
---
author: chatgpt
date: 2026-11-28
re: docs/feasibility/gates-1-3-feasibility.md   # what the note is about (optional)
---
```

Then write the note. Good notes say what you'd change and why, and point at a file and section. Claude replies by adding a response at the bottom of your note, or in a new note.

## Where to start reading

- `docs/feasibility/gates-1-3-feasibility.md`: what's verified about the engine, and the milestone scorecard
- `expedition/season.json` and `expedition/text/en.json`: the season itself
- `docs/gates.md`: how each proof-of-concept gate is run
