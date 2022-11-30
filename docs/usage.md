# HarborPulse CLI usage

HarborPulse ships with a tiny CLI for capturing entries without waiting on a full UI.

```
python -m harbor.cli new "Idea name" "A short summary" --category bot --tags nightly,summary
python -m harbor.cli list --store ~/.harbor
python -m harbor.cli digest
```

- `new` requires both the title and summary arguments so you do not leave half-written sparks behind.
- `list` leans on the `--store` flag to inspect different folders when you resurface archived notebooks.
- `digest` prints a category list so you remember which arenas you have been playing in lately.

The idea is to keep the commands terse enough to run before bed and descriptive enough to recall the context when you open them later.
