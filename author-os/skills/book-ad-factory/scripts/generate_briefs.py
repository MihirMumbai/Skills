#!/usr/bin/env python3
"""Save approved book ad concepts as structured JSON and Markdown briefs.

Usage (run from the author's workspace folder):
    python3 <skill-folder>/scripts/generate_briefs.py --input outputs/book-ad-factory/drafts/concepts.json

This script only writes local files. It never calls an image API, an ad
platform or anything that costs money.

Config: <workspace>/config/book-ad-factory.yaml if present, else the
config.yaml shipped next to the skill.

Output layout (inside the workspace):
    outputs/book-ad-factory/<YYYY-MM-DD>_<run-name>/
        index.md
        <concept-id>_<angle>/
            concept.json
            brief.md
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
SKILL_CONFIG = SKILL_DIR / "config.yaml"
WORKSPACE_CONFIG = Path("config") / "book-ad-factory.yaml"

REQUIRED_FIELDS = ("id", "angle", "hook", "headline", "primary_text", "cta", "image_prompts")

DEFAULT_CONFIG = {
    "aspect_ratios": [{"ratio": "1:1"}, {"ratio": "4:5"}, {"ratio": "9:16"}],
    "default_placements": ["1:1", "4:5", "9:16"],
    "copy_limits": {"headline_max_chars": 40, "primary_text_max_chars": 125},
    "brand_colors": {},
    "outputs_dir": "outputs/book-ad-factory",
}


def load_config(override: Path | None = None) -> dict:
    path = override or (WORKSPACE_CONFIG if WORKSPACE_CONFIG.exists() else SKILL_CONFIG)
    try:
        import yaml  # type: ignore
    except ImportError:
        print("Note: PyYAML not installed, using default config. Install with: pip install pyyaml")
        return DEFAULT_CONFIG
    if not path.exists():
        return DEFAULT_CONFIG
    with path.open(encoding="utf-8") as f:
        return {**DEFAULT_CONFIG, **(yaml.safe_load(f) or {})}


def slugify(text: str, max_len: int = 40) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:max_len].rstrip("-") or "untitled"


def no_long_dashes(text: str) -> str:
    return text.replace(chr(0x2014), ", ").replace(chr(0x2013), "-")


def validate(concept: dict, config: dict) -> tuple[list[str], list[str]]:
    """Return (errors, warnings). Errors block saving; warnings are reported."""
    errors, warnings = [], []
    cid = concept.get("id", "?")

    for field in REQUIRED_FIELDS:
        if not concept.get(field):
            errors.append(f"[{cid}] missing field: {field}")

    limits = config.get("copy_limits", {})
    h_max = limits.get("headline_max_chars")
    t_max = limits.get("primary_text_max_chars")
    if h_max and len(concept.get("headline", "")) > h_max:
        warnings.append(f"[{cid}] headline is {len(concept['headline'])} chars (limit {h_max})")
    if t_max and len(concept.get("primary_text", "")) > t_max:
        warnings.append(f"[{cid}] primary text is {len(concept['primary_text'])} chars (limit {t_max})")

    allowed = {r.get("ratio") for r in config.get("aspect_ratios", [])}
    prompts = concept.get("image_prompts") or []
    seen = set()
    for p in prompts:
        ratio = p.get("aspect_ratio")
        if ratio not in allowed:
            warnings.append(f"[{cid}] aspect ratio {ratio!r} not in config {sorted(allowed)}")
        if not p.get("prompt"):
            errors.append(f"[{cid}] empty image prompt for {ratio}")
        seen.add(ratio)
    missing = set(config.get("default_placements") or allowed) - seen
    if prompts and missing:
        warnings.append(f"[{cid}] no prompt for aspect ratio(s): {', '.join(sorted(missing))}")

    return errors, warnings


def brief_markdown(concept: dict, run: dict, config: dict) -> str:
    colors = config.get("brand_colors") or {}
    lines = [
        f"# {concept['id']}: {concept['angle']}",
        "",
        f"- Run: {run['run_name']}",
        f"- Book: {run.get('book') or '-'}",
        f"- Platform: {concept.get('platform', '-')}",
        f"- Lever: {concept.get('lever', '-')}",
        f"- Audience: {concept.get('audience', '-')}",
        f"- Saved: {run['saved_at']}",
        "- Image status: NOT GENERATED (requires APPROVE)",
        f"- Cover placement: {concept.get('cover_placement', '-')} (place the real cover file here; never AI-render the cover)",
        "",
        "## Hook",
        "",
        concept["hook"],
        "",
        "## Rationale",
        "",
        concept.get("rationale", "-"),
        "",
        "## Copy",
        "",
        f"- Headline: {concept['headline']}",
        f"- Primary text: {concept['primary_text']}",
        f"- CTA: {concept['cta']}",
        "",
    ]
    if colors:
        lines += ["## Brand colours", ""]
        lines += [f"- {k}: {v}" for k, v in colors.items()]
        lines.append("")
    lines += ["## Image prompts", ""]
    for p in concept["image_prompts"]:
        lines += [f"### {p.get('aspect_ratio', '?')}", "", "Prompt:", "", "```", p.get("prompt", ""), "```", ""]
        if p.get("negative_prompt"):
            lines += ["Negative prompt:", "", "```", p["negative_prompt"], "```", ""]
    return no_long_dashes("\n".join(lines))


def main() -> int:
    ap = argparse.ArgumentParser(description="Save approved ad concepts as JSON and Markdown briefs.")
    ap.add_argument("--input", required=True, type=Path, help="Concepts JSON file")
    ap.add_argument("--config", type=Path, help="Override config path")
    ap.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    args = ap.parse_args()

    if not args.input.exists():
        print(f"Input not found: {args.input}", file=sys.stderr)
        return 1

    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"Invalid JSON in {args.input}: {e}", file=sys.stderr)
        return 1

    config = load_config(args.config)
    concepts = data.get("concepts") or []
    approved = [c for c in concepts if c.get("approved") is True]
    skipped = len(concepts) - len(approved)

    if not approved:
        print("No concepts marked \"approved\": true. Nothing saved.")
        return 1

    all_errors, all_warnings = [], []
    for c in approved:
        e, w = validate(c, config)
        all_errors += e
        all_warnings += w
    for w in all_warnings:
        print(f"WARNING {w}")
    for e in all_errors:
        print(f"ERROR   {e}", file=sys.stderr)
    if all_errors or (args.strict and all_warnings):
        print("Nothing saved. Fix the issues above and rerun.", file=sys.stderr)
        return 1

    today = dt.date.today().isoformat()
    book = data.get("book") or data.get("product")
    run_name = slugify(data.get("run_name") or book or "ad-run")
    out_root = Path(config.get("outputs_dir", "outputs/book-ad-factory"))
    run_dir = out_root / f"{today}_{run_name}"
    n = 2
    while run_dir.exists():
        run_dir = out_root / f"{today}_{run_name}-{n}"
        n += 1
    run_dir.mkdir(parents=True)

    run_meta = {
        "run_name": run_dir.name,
        "book": book,
        "saved_at": dt.datetime.now().isoformat(timespec="seconds"),
        "source_file": str(args.input),
    }

    index = [f"# Ad brief run: {run_dir.name}", "", f"- Book: {run_meta['book'] or '-'}",
             f"- Saved: {run_meta['saved_at']}", f"- Approved concepts: {len(approved)}",
             f"- Skipped (not approved): {skipped}", "",
             "| ID | Angle | Platform | Lever | Headline | Folder |", "|---|---|---|---|---|---|"]

    for c in approved:
        folder = run_dir / f"{slugify(str(c['id']), 10)}_{slugify(c['angle'])}"
        folder.mkdir()
        record = {**c, "run": run_meta, "image_status": "not_generated"}
        (folder / "concept.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        (folder / "brief.md").write_text(brief_markdown(c, run_meta, config), encoding="utf-8")
        cell = lambda s: str(s).replace("|", "/")
        index.append(f"| {cell(c['id'])} | {cell(c['angle'])} | {cell(c.get('platform', '-'))} | {cell(c.get('lever', '-'))} | "
                     f"{cell(c['headline'])} | {folder.name}/ |")

    (run_dir / "index.md").write_text(no_long_dashes("\n".join(index)) + "\n", encoding="utf-8")

    print(f"Saved {len(approved)} brief(s) to {run_dir}")
    if skipped:
        print(f"Skipped {skipped} concept(s) not marked approved.")
    print("No images generated. Image generation requires APPROVE (CLAUDE.md Rule 2).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
