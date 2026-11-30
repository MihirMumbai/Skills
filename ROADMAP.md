# Author OS Roadmap

Internal planning document. Not shipped to buyers.

## Positioning

AI marketing team for KDP authors and small publishers. Differentiators:

1. **Built on author unit economics.** Every recommendation is anchored to royalty, KU page-read value and series read-through, not generic ecommerce ROAS.
2. **Governance.** Typed `APPROVE` gate on anything that spends, changes live listings or publishes, plus an audit ledger. Target: enforced in code (plugin hook), not only in instructions.
3. **Works from the data authors already have.** KDP reports, Amazon Ads exports, PublisherChamp exports. No scraping of Amazon.

## Agents

Priority 1 is the launch set. Build fewer, better agents; quality and proof over count.

| # | Agent | Job | Inputs | Risky actions gated | Priority | Status |
|---|---|---|---|---|---|---|
| 1 | author-brain | Workspace setup and author profile, break-even ACoS with read-through | Interview, KDP or PublisherChamp exports | None | 1 | Built |
| 2 | book-ad-factory | Static ad concepts for Meta, BookBub, Amazon Sponsored Brands | AUTHOR.md, ledger | Image generation | 1 | Built |
| 3 | blurb-doctor | Book descriptions: hook, tropes, formatted for KDP (supported HTML, length limit), A/B variants | AUTHOR.md, current blurb, reviews | None (author pastes into KDP) | 1 | Next |
| 4 | keyword-category-scout | KDP backend keywords (7 slots) and category picks from reader language, comps and author-supplied search data | AUTHOR.md, reviews, author research | None | 1 | Planned |
| 5 | amazon-ads-architect | Sponsored Products campaign structure, keyword and product-target lists, starting bids from break-even ACoS, exported as a bulk sheet | AUTHOR.md, keyword list | Uploading the bulk sheet | 1 | Planned |
| 6 | amazon-ads-optimizer | Reads the search term report; recommends bid changes, negatives and harvests using true ACoS with KU reads and read-through | Amazon Ads exports, KDP reports | Applying any change | 1 | Planned |
| 7 | royalty-analyst | True profit per series: sales, KENP reads, ad spend, read-through by month; flags leaks | KDP reports, PublisherChamp, ads exports | None | 2 | Planned |
| 8 | launch-planner | Pre-order, ARC team, promo stacking, price pulses, KDP Select free or Countdown days, day-by-day plan | AUTHOR.md, launch date | Scheduling any send or post | 2 | Planned |
| 9 | newsletter-engine | Reader magnet funnel, welcome sequence, launch and promo emails | AUTHOR.md | Sending | 2 | Planned |
| 10 | a-plus-designer | A+ Content module plan, copy and image briefs | AUTHOR.md, covers | Image generation | 3 | Planned |
| 11 | review-insights | Mines reader reviews (author-supplied) for praise, complaints and ad language | Pasted reviews | None | 3 | Planned |

## Product work beyond agents

- [ ] Plugin hook that blocks spend, live-ad and publishing scripts unless an approval token exists for that exact action (makes the APPROVE rule enforceable, not advisory)
- [ ] Image generation script with built-in approval check and cost display
- [ ] Bulk sheet generator for Amazon Ads (CSV in Amazon's bulk operations format)
- [ ] Test every agent against `demo/` and 3 real authors for 30 days; publish ledger results as proof
- [ ] Buyer onboarding: install guide with screenshots, 5 minute video, FAQ
- [ ] Licensing and delivery: checkout platform, licence terms, update channel
- [ ] Legal: terms of sale, no-results-guarantee disclaimer, Amazon trademark notice, UK consumer law refund terms
- [ ] Product name and trademark check (avoid "KDP" or "Kindle" in the product name)

## Open decisions

- Product name (working name: Author OS)
- Market and currency: UK and US in GBP or USD, or India in INR
- Price model: one-off, one-off plus paid updates, or subscription
- Whether to add a ChatGPT version later
