---
name: book-ad-factory
description: Produces static image ad concepts for books on Meta, BookBub and Amazon Sponsored Brands. Reads AUTHOR.md and past winners, brainstorms five reader-focused angles, drafts copy and image prompts per placement, saves approved briefs, and only calls an image API after the author types APPROVE.
---

# Book Ad Factory

## Inputs

- `AUTHOR.md` in the workspace (required)
- Last 20 rows of `GROWTH_LEDGER.md`
- `config.yaml` next to this SKILL.md (a workspace file `config/book-ad-factory.yaml` overrides it if present)

## Step 1: Load context

1. Read `AUTHOR.md`. If the lead title, prices, ideal reader, tropes or voice are placeholders, stop and recommend `author-brain`.
2. Read the last 20 ledger rows. Summarise in two or three bullets which angles and placements have won or lost.
3. Read the config. Use series colours from `AUTHOR.md` if the config still holds defaults.
4. Ask only if unclear: which book or series, which platform, and whether the offer is full price, a discount, free or "free in Kindle Unlimited".

## Step 2: Brainstorm 5 angles

Generate `angles_per_run` (default 5) angles, each using a different lever that works for fiction and non-fiction readers:

- trope or premise hook ("A cursed lighthouse. A widow who can hear the dead.")
- emotional promise (how the reader will feel)
- comparable authors or titles ("For fans of ...")
- social proof (rating, review count, reader quote), only if `AUTHOR.md` contains it
- series binge value ("All 6 books, free in Kindle Unlimited")
- price or promotion urgency, only if a real promotion exists
- character or setting intrigue

For each: angle name, hook, target reader segment, the platform it suits best, and why it should work, citing `AUTHOR.md` or ledger evidence. Build on past winners; avoid repeating past losers.

**Platform checks, before presenting:**

- Comparable author names in copy suit BookBub and Meta targeting, but Amazon Ads creative policies restrict references to other authors and customer reviews. Do not put comps or review quotes in Amazon placements.
- "Bestseller", ratings and awards only if verified in `AUTHOR.md`.
- Flag any angle that may need checking against the platform's current ad policy.

Present the five as a numbered list and ask which to take forward (default: all).

## Step 3: Draft copy and image prompts

For each selected angle write a headline, primary text and CTA within `copy_limits`, then one image prompt per placement in `default_placements` (or the placements the author asked for).

**Book cover rule:** image models garble cover text and must never recreate the cover. Each prompt describes the scene, background or mood only, plus a clearly reserved area where the real cover file will be placed later in a design tool (Canva, Photoshop). State the cover position (for example "empty space lower right, 35% of frame, for book cover") and where any headline text sits. For 9:16, keep the top and bottom 14% clear.

Each prompt specifies: scene and mood matching the genre, composition, cover placement area, lighting, style consistent with the cover art, series hex colours, and a short negative prompt (no text, no book, no logos, no distorted hands).

Check every line against `AUTHOR.md` voice rules and banned claims. Never use em dashes or en dashes.

Present the drafts and ask which concepts to save as briefs. Saving is local and free, so a normal yes or a list of IDs is enough.

Write the concepts to `outputs/book-ad-factory/drafts/concepts-<YYYY-MM-DD>.json` with `"approved": true` only on the chosen ones:

```json
{
  "run_name": "series-book1-meta",
  "book": "Title (Series #1)",
  "concepts": [
    {
      "id": "A1",
      "angle": "angle name",
      "lever": "trope hook",
      "platform": "Meta",
      "hook": "hook text",
      "audience": "reader segment",
      "rationale": "why it should work",
      "headline": "headline",
      "primary_text": "primary text",
      "cta": "Read Now",
      "cover_placement": "lower right, 35% of frame",
      "image_prompts": [
        {"aspect_ratio": "1:1", "prompt": "...", "negative_prompt": "..."},
        {"aspect_ratio": "4:5", "prompt": "...", "negative_prompt": "..."},
        {"aspect_ratio": "9:16", "prompt": "...", "negative_prompt": "..."}
      ],
      "approved": true
    }
  ]
}
```

Then save the approved briefs (path to the script is relative to this skill's folder):

```bash
python3 <this-skill-folder>/scripts/generate_briefs.py --input outputs/book-ad-factory/drafts/concepts-<YYYY-MM-DD>.json
```

## Step 4: Approval gate before image generation

This spends money. Workspace Rule 2 applies in full and `auto_run: false` must be respected.

1. Print the exact proposed action: provider and model, number of images (capped at `max_images_per_approval`), estimated cost (or "unknown"), and every prompt.
2. Ask: `Type APPROVE to generate these images.`
3. Proceed only on exactly `APPROVE`. Otherwise stop, keep the briefs, and log `REJECTED` or `DRAFTED`.
4. If approved, generate only the images shown and save them into the matching brief folder. If no image generation tool or script is configured, say so and stop. Never improvise an API call.

## Step 5: Log

```bash
python3 scripts/log_to_ledger.py --agent book-ad-factory --task "<book>: <N> ad angles for <platform>" --action "<N briefs saved; M images generated>" --status <DRAFTED|APPROVED|EXECUTED|REJECTED> --result PENDING --notes "Run: outputs/book-ad-factory/<run>; angles: <ids>"
```

When the author reports results, append a new row per concept with `WINNER`, `LOSER` or `NEUTRAL` and the metrics (CTR, CPC, sales, KU reads) in Notes.
