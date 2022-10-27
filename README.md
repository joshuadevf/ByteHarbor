# HarborPulse

HarborPulse keeps ideas, experiments, and small projects in one quiet log. It mirrors how a solo developer keeps track of the random sparks that come up between day jobs—capturing notes, commitments, and micro-milestones without pretending to be a full product.

## Why this exists
- personal ideation rarely fits regular project board rhythms, so HarborPulse is deliberately tiny and offline-first.
- each entry remembers the feeling, time window, and next action so work can resume later without context loss.

## Core workflows
1. Log a new idea with metadata about the intent, sources, and expected effort.
2. Tag entries as sparks, experiments, or quick wins to queue up what to revisit.
3. Generate a short weekly digest to remind yourself what you tried last week and what got left on the shelf.

## Getting started
- install via `pip install -e .` once the package grows into a proper wheel.
- run `python -m harbor.cli new` to capture a fresh idea.
- keep a `journal/` folder synced with your preferred notes app to store drafts that the CLI can digest later.

## Goals for the next few walls of time
- flesh out storage adapters so entries live both locally and optionally on a private git remote.
- add templates for the most common sorts of experiments (web2 tools, bots, science scripts, and trading side-quests).
- deepen the weekly digest into a shareable Markdown snippet.
