#!/usr/bin/env python3
"""Command-line helpers for the Gear for AI content system."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


def load_json(filename: str) -> dict:
    with (DATA_DIR / filename).open("r", encoding="utf-8") as file:
        return json.load(file)


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-{2,}", "-", value)
    return value.strip("-")


def titleize(value: str) -> str:
    small_words = {"a", "an", "and", "as", "for", "in", "of", "or", "the", "to", "with"}
    words = re.split(r"(\s+)", value.strip())
    titled: list[str] = []
    word_index = 0

    for word in words:
        if word.isspace():
            titled.append(word)
            continue

        lower = word.lower()
        if lower == "ai":
            titled.append("AI")
        elif word_index > 0 and lower in small_words:
            titled.append(lower)
        else:
            titled.append(lower[:1].upper() + lower[1:])
        word_index += 1

    return "".join(titled)


def normalize_task(value: str) -> str:
    task = value.strip()
    task = re.sub(r"^how\s+to\s+", "", task, flags=re.IGNORECASE)
    task = re.sub(r"^use\s+ai\s+to\s+", "", task, flags=re.IGNORECASE)
    task = re.sub(r"\s+(with|using)\s+ai$", "", task, flags=re.IGNORECASE)
    return task.strip()


def sentence_case(value: str) -> str:
    value = value.strip()
    return value[:1].upper() + value[1:] if value else value


def contains_any(text: str, phrases: Iterable[str]) -> list[str]:
    lower = text.lower()
    return [phrase for phrase in phrases if phrase.lower() in lower]


@dataclass
class AuditResult:
    score: int
    passed: list[str]
    warnings: list[str]
    failed: list[str]


def audit_text(text: str, keyword: str | None = None) -> AuditResult:
    rules = load_json("quality_rules.json")
    lower = text.lower()
    score = 100
    passed: list[str] = []
    warnings: list[str] = []
    failed: list[str] = []

    banned = contains_any(text, rules["banned_phrases"])
    if banned:
        score -= min(25, 5 * len(banned))
        failed.append("Remove robotic or hype phrases: " + ", ".join(sorted(banned)))
    else:
        passed.append("No banned robotic phrases found.")

    markers = contains_any(text, rules["originality_markers"])
    if markers:
        passed.append("Originality markers found: " + ", ".join(sorted(set(markers))[:6]))
    else:
        score -= 20
        failed.append("Add an original element, such as a test, example, framework, checklist, or before-after section.")

    ctas = contains_any(text, rules["cta_markers"])
    if ctas:
        passed.append("CTA markers found: " + ", ".join(sorted(set(ctas))[:4]))
    else:
        score -= 10
        warnings.append("Add a helpful CTA, worksheet, checklist, or next step.")

    h2_count = len(re.findall(r"^##\s+", text, flags=re.MULTILINE))
    if h2_count >= 3:
        passed.append(f"Clear section structure found with {h2_count} H2 sections.")
    else:
        score -= 10
        warnings.append("Use at least three H2 sections based on real reader questions.")

    if keyword:
        first_block = lower[:900]
        if keyword.lower() in first_block:
            passed.append("Focus keyword appears near the beginning.")
        else:
            score -= 10
            warnings.append("Place the focus keyword naturally near the beginning.")

    you_count = len(re.findall(r"\byou\b|\byour\b", lower))
    if you_count >= 3:
        passed.append("Second-person language is present.")
    else:
        score -= 10
        warnings.append("Use more direct second-person language where natural.")

    question_headings = len(re.findall(r"^##\s+.*\?", text, flags=re.MULTILINE))
    if question_headings:
        passed.append("Question-style headings support AI-search readability.")
    else:
        score -= 5
        warnings.append("Consider adding at least one question-style heading.")

    score = max(0, min(100, score))
    return AuditResult(score=score, passed=passed, warnings=warnings, failed=failed)


def format_audit(result: AuditResult) -> str:
    lines = [f"# Gear for AI Draft Audit", "", f"Score: {result.score}/100", ""]

    if result.failed:
        lines.extend(["## Fix First", ""])
        lines.extend(f"- {item}" for item in result.failed)
        lines.append("")

    if result.warnings:
        lines.extend(["## Improve", ""])
        lines.extend(f"- {item}" for item in result.warnings)
        lines.append("")

    if result.passed:
        lines.extend(["## Passed", ""])
        lines.extend(f"- {item}" for item in result.passed)
        lines.append("")

    return "\n".join(lines)


def list_pillars() -> str:
    data = load_json("content_pillars.json")
    lines = ["# Gear for AI Content Pillars", ""]
    for index, pillar in enumerate(data["pillars"], start=1):
        formats = ", ".join(pillar["formats"])
        lines.append(f"{index}. {pillar['name']} - {formats}")
    return "\n".join(lines)


def build_brief(topic: str, keyword: str, pillar: str, reader: str | None = None) -> str:
    profile = load_json("brand_profile.json")
    slug = slugify(keyword or topic)
    audience = reader or "creative small business owners who are not technical"
    promise = profile["promise"]
    task = normalize_task(topic)
    task_title = titleize(task)
    audience_sentence = sentence_case(audience)

    title = f"How to {task_title} With AI for Your Small Business"

    return f"""# Article Brief: {title}

## Reader Problem

{audience_sentence} want to {task}, but they need the process to feel practical, clear, and not technical.

## Search Intent

The reader wants a beginner-friendly workflow they can use to make one clearer decision or create one useful asset with AI.

## Keyword and AI Prompt Map

- Main keyword: {keyword}
- Secondary keywords: {keyword} for small business, AI prompts for {task}, beginner AI workflow
- AI-style prompts: how can a creative small business owner use AI to {task} without technical skills?
- Beginner wording: simple way to {task} with AI
- Pinterest wording: AI checklist for {task}
- Lead magnet angle: {task_title} Worksheet

## Commodity Risk

Medium. This topic needs a concrete example, practical prompt, and original framework so it does not become generic advice.

## Unique Gear for AI Angle

Use a small example business and show a before-after prompt upgrade. The goal is to make the method feel useful for a real creative business, not just explain AI in general.

## Article Promise

After reading, the reader will be able to prepare a clearer AI prompt and use it to move one step forward as they {task}.

## Brand Voice Reminder

{promise}

## Suggested Outline

H1: {title}

H2: What should you know before using AI to {task}?

H2: Can AI help a beginner {task}?

H2: What should you prepare before asking AI?

H2: A simple Gear for AI workflow

H2: Example: applying the workflow to a handmade business

H2: Beginner mistakes to avoid

H2: Prompt you can try

## Original Elements to Include

- Example: A handmade or Canva-based small business
- Prompt: A weak prompt and an improved prompt
- Before-after: Show why the improved version works better
- Checklist: A one-page preparation checklist
- Image: Worksheet preview and Pinterest pin

## Visual Asset Plan

| Asset | Purpose | Placement | Filename | Alt text |
| --- | --- | --- | --- | --- |
| Hero image | Set the article mood | Top of article | {slug}-hero.jpg | Creative small business owner planning how to {task} with AI |
| Workflow graphic | Explain the method | Middle section | {slug}-workflow.png | Simple AI workflow to {task} |
| Pinterest pin | Drive visual discovery | Pinterest | {slug}-pin.png | AI checklist to {task} |

## CTA Idea

Download the {task_title} Worksheet so you can organise the details before asking AI for ideas.

## Internal Link Suggestions

- AI brand identity workflow
- AI product description prompts
- AI content planning for small business

## External Source Suggestions

- Official tool documentation for any tools mentioned
- Google Search Central documentation where SEO guidance is discussed

## Project Pillar

{pillar}
"""


def build_research_plan(seed: str, audience: str) -> str:
    workflow = load_json("research_workflow.json")
    seed_title = titleize(seed)
    source_lines = "\n".join(f"- {source}" for source in workflow["research_sources"])
    strength_lines = "\n".join(f"- {item}" for item in workflow["agent_strengths"])
    limit_lines = "\n".join(f"- {item}" for item in workflow["agent_limits"])

    return f"""# Research Plan: {seed_title}

## Audience

{sentence_case(audience)}

## Research Goal

Find repeated audience problems, emotional language, tool confusion, search wording, Pinterest angles, and product opportunities around {seed}.

## Sources to Review

{source_lines}

## Questions to Investigate

- What are beginners confused about?
- What language do they use when they describe the problem?
- What tools do they already mention?
- What have they already tried?
- What emotional blocks show up?
- What practical next step would help them?
- What could become a blog post, pin, lead magnet, or product?

## What the Agent Should Do

{strength_lines}

## What the Agent Should Not Do

{limit_lines}

## Pattern Notes

| Pattern | Evidence Type | Why It Matters |
| --- | --- | --- |
|  | Observation / keyword / tool doc / test |  |

## Topic Clusters

| Cluster | Reader Problem | Keyword Direction | Pinterest Direction | Content Angle |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

## Content Opportunities

- Blog article:
- Prompt pack:
- Lead magnet:
- Pinterest pin:
- Product idea:

## Evidence Notes

Label what is observed, tested, assumed, or still needs research. Do not invent quotes, screenshots, survey numbers, or test results.

## Final Rule

{workflow["final_rule"]}
"""


def brief_command(args: argparse.Namespace) -> int:
    brief = build_brief(args.topic, args.keyword, args.pillar, args.reader)
    if args.output:
        output = Path(args.output)
        if not output.is_absolute():
            output = ROOT / output
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(brief, encoding="utf-8")
        print(f"Wrote brief to {output}")
    else:
        print(brief)
    return 0


def research_plan_command(args: argparse.Namespace) -> int:
    plan = build_research_plan(args.seed, args.audience)
    if args.output:
        output = Path(args.output)
        if not output.is_absolute():
            output = ROOT / output
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(plan, encoding="utf-8")
        print(f"Wrote research plan to {output}")
    else:
        print(plan)
    return 0


def audit_command(args: argparse.Namespace) -> int:
    path = Path(args.path)
    if not path.is_absolute():
        path = ROOT / path
    text = path.read_text(encoding="utf-8")
    result = audit_text(text, args.keyword)
    print(format_audit(result))
    return 1 if result.score < args.min_score else 0


def pillars_command(_: argparse.Namespace) -> int:
    print(list_pillars())
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Gear for AI content system helpers.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    brief = subparsers.add_parser("brief", help="Generate a Gear for AI article brief.")
    brief.add_argument("--topic", required=True, help="Article topic or task.")
    brief.add_argument("--keyword", required=True, help="Focus keyword.")
    brief.add_argument("--pillar", required=True, help="Content pillar.")
    brief.add_argument("--reader", help="Specific reader situation.")
    brief.add_argument("--output", help="Optional output markdown path.")
    brief.set_defaults(func=brief_command)

    research_plan = subparsers.add_parser("research-plan", help="Generate a Gear for AI research plan.")
    research_plan.add_argument("--seed", required=True, help="Seed topic to research.")
    research_plan.add_argument("--audience", required=True, help="Audience segment for the research.")
    research_plan.add_argument("--output", help="Optional output markdown path.")
    research_plan.set_defaults(func=research_plan_command)

    audit = subparsers.add_parser("audit", help="Audit a draft or brief against Gear for AI quality rules.")
    audit.add_argument("path", help="Markdown file to audit.")
    audit.add_argument("--keyword", help="Focus keyword to check near the beginning.")
    audit.add_argument("--min-score", type=int, default=70, help="Exit with failure below this score.")
    audit.set_defaults(func=audit_command)

    pillars = subparsers.add_parser("pillars", help="List Gear for AI content pillars.")
    pillars.set_defaults(func=pillars_command)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
