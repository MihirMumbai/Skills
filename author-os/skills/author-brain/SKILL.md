---
name: author-brain
description: Onboarding for Author OS. Sets up the author's workspace (AUTHOR.md, GROWTH_LEDGER.md, workspace rules) and interviews the author about their catalogue, royalties, read-through, readers, comps and ad goals. Run first, and again whenever books, prices or goals change.
---

# Author Brain

## Purpose

Create and maintain `AUTHOR.md`, the profile every other Author OS agent reads. Accuracy matters more than speed: every ad bid, blurb and budget recommendation depends on these numbers.

## Step 1: Set up the workspace

Work in the author's current folder. The templates are in the `templates/` folder next to this SKILL.md.

1. If `AUTHOR.md` exists, read it, report which sections are complete, and offer to update specific sections instead of a full interview. Skip to Step 2.
2. Otherwise create, without overwriting anything that already exists:
   - `AUTHOR.md` from `templates/AUTHOR.md`
   - `GROWTH_LEDGER.md` from `templates/GROWTH_LEDGER.md`
   - `CLAUDE.md` from `templates/CLAUDE.md` (if a `CLAUDE.md` exists, append the template content under a heading `# Author OS` instead)
   - `.env.example` from `templates/env.example`
   - `scripts/log_to_ledger.py` from `templates/log_to_ledger.py`
   - an empty `outputs/` folder
3. Tell the author in one line what was created.

## Step 2: Interview

Ask **one question at a time** and wait for each answer. If an answer is vague, ask one sharp follow-up. Accept "skip" or "don't know" and leave the field as a placeholder. Where the author can paste a KDP report, a PublisherChamp export or an Amazon Ads export instead of typing, invite them to.

1. **Author and genre.** What pen name(s) do you write under, what genre and subgenre, and which Amazon marketplaces matter most? Are your ebooks in KDP Select (Kindle Unlimited) or wide?
2. **Catalogue.** List your books in series order with ASIN, formats, and current prices. Pasting your KDP bookshelf or a spreadsheet is fine.
3. **Royalties.** What do you earn per sale for each format of your main books? For KU books, do you know the KENPC page count?
4. **Read-through.** For each series, roughly what percentage of book 1 readers go on to buy or read book 2, and book 3? If unknown, say so and we will estimate it later from your sales data.
5. **Advertising today.** Where do you advertise (Amazon Ads, Meta, BookBub, newsletters), what do you spend per month, and what ACoS or results are you seeing? What is the most you are willing to spend per month?
6. **Readers and comps.** Describe your ideal reader. Which tropes or hooks do they come for? Name three to five comparable authors or titles your readers also buy.
7. **Hooks and proof.** Give a one-line hook for each main book. What proof do you have: average rating, number of reviews, best rank, awards, quotes?
8. **Newsletter.** How big is your mailing list, and do you have a reader magnet?
9. **Voice and look.** Describe your author voice in three words. Any words or claims you never want used? What colours and fonts define your covers, and where are the cover files?
10. **Goals.** What do you want in the next 90 days (a launch, lower ACoS, more KU reads, list growth)? Any fixed dates or constraints?

## Step 3: Calculate and sanity check

For each lead title calculate, showing the working:

- Break-even ACoS (royalty only) = royalty per sale divided by list price.
- Read-through value = book 1 royalty plus, for each later book, read-through rate multiplied by that book's royalty.
- Break-even ACoS including read-through = read-through value divided by book 1 list price.
- For KU books, value of a full read = KENPC multiplied by the KENP rate assumption (ask the author for their recent rate, or state that the assumption needs checking).

Flag anything inconsistent, for example:

- a target ACoS above break-even with no read-through to justify it
- a book listed as both in KU and distributed wide as an ebook (KDP Select requires ebook exclusivity)
- an ebook price that looks outside the 70% royalty band for its marketplace (ask the author to confirm against current KDP terms)
- advertising a later book in a series instead of book 1, without a stated reason

Summarise everything back in a compact list and ask the author to confirm or correct.

## Step 4: Write AUTHOR.md

Fill `AUTHOR.md` following its section structure. Factual and concise. Do not embellish or invent. Leave skipped fields as `[placeholder]`. Set `Last updated` to today's date. Writing local files needs no APPROVE.

## Step 5: Log and hand over

```bash
python3 scripts/log_to_ledger.py --agent author-brain --task "Author profile interview" --action "Wrote AUTHOR.md (N of 10 areas complete)" --status EXECUTED --result NEUTRAL --notes "<gaps to fill>"
```

Then recommend the next agent based on the author's 90 day goal.
