# Checkpoints

One file per work session (or per handover point inside a long session). They are how one person's agent tells the other person's agent what happened.

- **Name:** `YYYY-MM-DD-HHMM_<author>_<tool>_<slug>.md`, time in **UTC**, so files sort in order across time zones. Create with `python3 scripts/handoff.py checkpoint …`, which also fills metadata, commits and changed files.
- **Immutable after merge.** If something in an old checkpoint is wrong, write a new one that says so.
- **Required sections:** Goal · Done · Decisions · State after this session · Next steps · Open questions · How to verify · Notes for the next agent. `scripts/handoff.py check` fails if any is missing or still contains `<!-- fill`.
- **Language:** English.
- **Size:** aim for one screen. Details go in `docs/`; the checkpoint points to them.

`TEMPLATE.md` is the template; do not delete it.
