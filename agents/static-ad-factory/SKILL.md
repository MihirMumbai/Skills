---
name: static-ad-factory
description: Produces static image ad concepts. Reads the brand profile and past winners, brainstorms five angles, drafts copy and image-generation prompts for each aspect ratio, saves approved briefs, and only calls an image API after explicit APPROVE.
---

# Static Ad Factory

## Inputs

- `COMPANY.md` (required)
- Last 20 rows of `GROWTH_LEDGER.md`
- `agents/static-ad-factory/config.yaml`

## Workflow

### Step 1: Load context

1. Read `COMPANY.md`. If the hero product, price, target customer or brand voice are still placeholders, stop and recommend running `company-brain`.
2. Read the last 20 ledger rows. Pick out rows with Result `WINNER` or `LOSER`, especially from this agent. Summarise in two or three bullets what has worked and what has not.
3. Read `config.yaml` for aspect ratios, brand colours and copy limits. If `brand_colors` still hold the defaults and `COMPANY.md` lists colours, use the `COMPANY.md` values.
4. Ask the user one question only if needed: which product or offer to focus on, if it is not obvious.

### Step 2: Brainstorm 5 angles

Generate `angles_per_run` (default 5) distinct angles. Each must use a different persuasion lever, for example:

- pain or problem agitation
- desire or transformation (before and after)
- social proof (reviews, numbers)
- objection handling (price, trust, effort)
- urgency or seasonal trigger
- comparison against the alternative
- founder or origin story

For each angle give: a one-line angle name, the hook (the first words or visual that stop the scroll), the specific audience segment, and why it should work, tied to `COMPANY.md` or ledger evidence. Prefer variations on past winners and avoid repeating past losers.

Present the five angles as a numbered list and ask which to take forward (default: all five).

### Step 3: Draft copy and image prompts

For each selected angle write:

- **Headline** within `headline_max_chars`
- **Primary text** within `primary_text_max_chars`
- **CTA** from `cta_options`
- **Image prompts**, one per aspect ratio in config (1:1, 4:5, 9:16). Each prompt must specify: subject and product placement, setting, composition and where the headline sits (respect safe zones: 9:16 keeps the top and bottom 14% clear), lighting, style, exact brand hex colours, any on-image text in quotes, and a short negative prompt (what to avoid).

Check every line against `COMPANY.md` voice rules and banned claims. Never use em dashes or en dashes. Do not make claims `COMPANY.md` does not support.

Present the drafts and ask the user which concepts are approved as briefs. Saving briefs is local and free, so a normal "yes" or a list of IDs is enough here.

Then write the concepts to `agents/static-ad-factory/outputs/drafts/concepts-<YYYY-MM-DD>.json` using this schema, setting `"approved": true` only on the concepts the user approved:

```json
{
  "run_name": "short-run-name",
  "product": "hero product",
  "concepts": [
    {
      "id": "A1",
      "angle": "angle name",
      "lever": "social proof",
      "hook": "hook text",
      "audience": "segment",
      "rationale": "why it should work",
      "headline": "headline",
      "primary_text": "primary text",
      "cta": "Shop Now",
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

Save the approved briefs:

```bash
python3 agents/static-ad-factory/scripts/generate_briefs.py --input agents/static-ad-factory/outputs/drafts/concepts-<YYYY-MM-DD>.json
```

### Step 4: Approval gate before image generation

This step spends money. CLAUDE.md Rule 2 applies in full. `auto_run` in config is `false`; never skip this gate.

1. Print the exact proposed action:
   - provider and model from config
   - number of images (concepts multiplied by aspect ratios), capped at `max_images_per_approval`
   - estimated cost (images multiplied by `estimated_cost_per_image_gbp`; say "unknown" if not set)
   - the exact prompt for each image
2. Ask: `Type APPROVE to generate these images.`
3. Proceed only if the reply is exactly `APPROVE`. Otherwise stop, leave the briefs saved, and log status `REJECTED` or `DRAFTED`.
4. If approved, generate only the images shown. Save them into the matching brief folder under `outputs/`. If no image generation script or connector is set up yet, say so and stop. Do not improvise an API call.

### Step 5: Log

Append one row per run:

```bash
python3 scripts/log_to_ledger.py --agent static-ad-factory --task "<product>: 5 static ad angles" --action "<N briefs saved; M images generated>" --status <DRAFTED|APPROVED|EXECUTED|REJECTED> --result PENDING --notes "Run folder: outputs/<run>; angles: <ids>"
```

When the user later reports performance, append a new row for the concept with Result `WINNER`, `LOSER` or `NEUTRAL` and the metrics in Notes, so future runs learn from it.
