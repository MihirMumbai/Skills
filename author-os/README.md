# Author OS

An AI marketing team for self-published authors and small publishers selling on Amazon. Built as a Claude plugin.

Each agent drafts real marketing work (ads, blurbs, keyword plans, launch plans) from your own catalogue and royalty numbers. Nothing that spends money, changes a live ad or listing, or publishes anything happens until you type `APPROVE`. Every action is recorded in an audit log, the Growth Ledger.

## What you need

- A Claude account with plugins and skills enabled (Claude desktop app or Claude Code)
- A folder on your computer for your Author OS workspace
- Optional: an image generation API key, if you want ad images generated for you

## Getting started

1. Install the plugin (installation steps depend on how you received it; see the purchase email).
2. Open Claude in an empty folder for your author business.
3. Say: `run author-brain`. It sets up your workspace and interviews you about your books, royalties, readers and goals. About 15 minutes.
4. Then run any other agent by name, for example `run book-ad-factory`.

## Agents

| Agent | What it does | Status |
|---|---|---|
| author-brain | Sets up your workspace and builds your author profile, including break-even ACoS with series read-through | Ready |
| book-ad-factory | Five ad angles with copy and image prompts for Meta, BookBub and Amazon | Ready |

More agents are on the roadmap.

## Your workspace

| File | Purpose |
|---|---|
| `AUTHOR.md` | Your profile: books, prices, royalties, readers, voice, goals |
| `GROWTH_LEDGER.md` | Append-only log of everything the agents did and how it performed |
| `CLAUDE.md` | Workspace rules, including the APPROVE gate |
| `outputs/` | Everything the agents produce |

## Safety

- Agents never spend money, change live ads or KDP listings, or publish without your typed `APPROVE`.
- Your data stays in your workspace folder.
- Agents never suggest paid or incentivised reviews.
- Results are not guaranteed. Always review drafts before use, and check each platform's current advertising policies.

Author OS is not affiliated with or endorsed by Amazon. Kindle, Kindle Unlimited and KDP are trademarks of Amazon.com, Inc. or its affiliates.
