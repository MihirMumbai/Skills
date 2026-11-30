---
name: company-brain
description: Interviews the user about their business and writes the answers into COMPANY.md, the brand profile every other agent reads. Run first, and again whenever products, pricing, margins or positioning change.
---

# Company Brain

## Purpose

Build and maintain `COMPANY.md`. Every other agent depends on it, so accuracy matters more than speed.

## Workflow

### Step 1: Check what exists

Read `COMPANY.md`. Note which sections are filled and which still hold `[placeholder]` values. If it is already mostly complete, tell the user and offer to update specific sections instead of a full interview.

### Step 2: Interview

Ask the questions below **one at a time**. Wait for each answer before asking the next. If an answer is vague (for example "everyone" as a target audience, or "good margins"), ask one sharp follow-up to get a specific, usable answer. Accept "skip" and leave that field as a placeholder.

1. **The business.** What do you sell, who do you sell it to, and in one sentence, why should they buy from you instead of anyone else? Include your website and the markets you serve.
2. **Products and pricing.** List your main products or services with their selling price. Which one is the hero product you want to lead with in ads?
3. **Margins.** For each main product, what does it cost you to deliver (product cost, fulfilment, fees)? What is your average order value?
4. **Unit economics.** What is the most you can pay to acquire one customer and still be profitable? Do you have a target ROAS and a monthly ad budget?
5. **The customer.** Describe your best customer precisely: who they are, what situation they are in, and what they are trying to achieve or avoid.
6. **Triggers and objections.** What moment or event makes someone buy? What are the top three reasons people hesitate or do not buy?
7. **Proof.** What evidence do you have that you deliver? Reviews, ratings, customer numbers, results, press, guarantees.
8. **Competition.** Who are your two or three main competitors, and where do you genuinely beat them? Where do they beat you?
9. **Voice.** Describe your brand voice in three words. Are there words, claims or tones you never want used? Brand colours and fonts if you have them.
10. **Constraints.** Are there claims you legally or ethically cannot make (health, earnings, "best" or "number one"), or regulations that apply to your category?

### Step 3: Confirm

Summarise the answers back in a compact list. Flag anything that looks inconsistent, for example a max CPA higher than the gross profit per order, or a hero product with the lowest margin. Ask the user to confirm or correct.

### Step 4: Write

Update `COMPANY.md` following its existing section structure:

- Fill the products table, calculating gross margin % as (price minus cost) divided by price, rounded to the nearest whole number.
- Write in clean, factual, third-person notes. Do not embellish or invent.
- Leave skipped fields as `[placeholder]`.
- Set `Last updated` to today's date.

Writing `COMPANY.md` is a local file change and needs no APPROVE.

### Step 5: Log

Append to the ledger:

```bash
python3 scripts/log_to_ledger.py --agent company-brain --task "Brand profile interview" --action "Wrote COMPANY.md (N of 10 sections complete)" --status EXECUTED --result NEUTRAL --notes "<gaps or follow-ups>"
```

Then recommend the next agent to run, normally `static-ad-factory`.
