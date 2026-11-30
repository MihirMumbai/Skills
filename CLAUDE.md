# Repository Guide: Author OS (product development)

This repository builds **Author OS**, a Claude plugin sold to KDP authors and small publishers. Buyers install the plugin; they never see this file.

## Layout

- `author-os/`: the shippable plugin.
  - `.claude-plugin/plugin.json`: plugin manifest.
  - `skills/<agent>/SKILL.md`: one folder per agent, with optional `config.yaml`, `scripts/`, `templates/`.
  - `skills/author-brain/templates/`: files copied into each buyer's workspace (`AUTHOR.md`, `GROWTH_LEDGER.md`, workspace `CLAUDE.md` with the APPROVE rules, `log_to_ledger.py`).
  - `README.md`: buyer-facing.
- `demo/`: a fictional author workspace for testing agents and sales demos. Run agents from inside `demo/`.
- `ROADMAP.md`: agent roadmap and open product decisions.
- `skills/remotion-best-practices/`: unrelated skill, not part of Author OS.

## Rules for building agents

1. Each agent is self-contained in `author-os/skills/<agent>/`. Scripts are referenced relative to the skill folder; outputs are written to the buyer's workspace (current folder), never into the plugin.
2. Every agent reads `AUTHOR.md` and the last 20 rows of `GROWTH_LEDGER.md` first, and logs one ledger row when done.
3. Any step that spends money, changes live ads, bids, budgets or KDP listings, or publishes or sends anything must print the exact action and require the buyer to type `APPROVE`. Scripts that do such things must also enforce approval in code. `auto_run` defaults to `false`.
4. Ground recommendations in author unit economics: royalty per format, KENP value, read-through, break-even ACoS.
5. No scraping of Amazon. Agents work from data the author supplies or exports.
6. Never suggest paid or incentivised reviews. Respect Amazon Ads creative policies.
7. Python scripts use the standard library where possible; PyYAML is optional with a fallback.
8. Test each change against `demo/` before committing.

## Writing standards

- British English in internal docs; agents follow the author's conventions from `AUTHOR.md`.
- Never use em dashes or en dashes in any file or output.
- Direct and specific. No filler.
