# Gear for AI Research, Content & Product System

A public, portfolio-ready research, content, and product operating system for [Gear for AI](https://gearforai.com/), an independent project that helps creative small business owners use AI in simple, practical ways.

This repository turns the Gear for AI strategy into reusable documentation, research workflows, prompts, templates, examples, and a small command-line tool for planning and auditing AI-assisted articles.

## GitHub Repository Description

Use this as the short GitHub repo description:

```text
AI-assisted research, SEO content, humanizer, Pinterest, and digital product workflow system for Gear for AI.
```

Suggested GitHub topics:

```text
ai-content-system, content-strategy, seo, ai-search, prompt-engineering, canva, pinterest-marketing, digital-products, python-cli, portfolio-project
```

## Project Purpose

Gear for AI is not a generic AI blog project. The system is designed around one practical question:

> How can a small creator build a repeatable content system using AI without producing generic AI content?

The answer became a layered workflow where AI supports research, planning, drafting, visual production, repurposing, and product development while human judgment controls the strategy, voice, examples, and final quality.

This project is especially useful for people who want to understand how AI can support a real content and product workflow without turning the output into generic AI-written articles.

## Who This Is For

This project is built around a clear audience:

- Handmade product sellers
- Etsy sellers
- Canva users
- Local creative business owners
- New brand owners
- Solopreneurs
- Small ecommerce sellers
- Creative people who feel behind with AI

The reader is usually not looking for advanced AI theory. They want one clear, practical next step.

## What This Repository Proves

This repo demonstrates:

- Audience-led content strategy for a real niche brand
- Reddit and forum-style audience research translated into topic clusters
- ChatGPT Agent Mode and Claude workflows for research and structure
- AI-assisted workflow design beyond basic prompt writing
- SEO and AI-search planning for useful, structured articles
- Human editing standards for warm, non-robotic content
- Pinterest and product-led content funnel planning
- Reusable templates for briefs, quality checks, lead magnets, and pin planning
- A lightweight Python CLI that generates article briefs, research plans, and draft audits

## What You Can Do With This Project

You can use this repository to:

- Generate a research plan from a seed topic
- Turn audience research into topic clusters
- Choose a content pillar for a new article
- Create a detailed article brief
- Draft an AI-assisted article with better structure
- Humanize a draft so it sounds warmer and less robotic
- Audit an article against Gear for AI quality rules
- Plan Pinterest pins, lead magnets, and digital product paths
- Show a public proof project on a portfolio

## Repository Structure

```text
gear-for-ai-content-system/
|-- data/                  # Brand profile, content pillars, quality rules, and research workflow data
|-- docs/                  # Case study, system docs, SEO method, research workflow, and usage guides
|-- examples/              # Example briefs, research output, content ladders, and before/after edits
|-- prompts/               # Reusable prompts for research, brainstorming, writing, and humanizing
|-- templates/             # Markdown templates for research, briefs, quality gates, pins, and products
|-- tools/                 # Python CLI for research plans, article briefs, pillars, and draft audits
|-- tests/                 # Unit tests for the CLI
`-- .github/workflows/     # GitHub Actions quality check
```

## Quick Start

This project uses only the Python standard library. You do not need to install any packages.

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/gear-for-ai-content-system.git
cd gear-for-ai-content-system
```

List the Gear for AI content pillars:

```bash
python3 tools/gear_system.py pillars
```

Generate a research plan:

```bash
python3 tools/gear_system.py research-plan \
  --seed "Canva business ideas" \
  --audience "beginner Canva users and creative small business owners"
```

Generate an article brief:

```bash
python3 tools/gear_system.py brief \
  --topic "create a brand identity with AI" \
  --keyword "brand identity with AI" \
  --pillar "small business branding" \
  --output generated/brand-identity-brief.md
```

Audit an article or brief:

```bash
python3 tools/gear_system.py audit examples/ai-brand-identity-brief.md \
  --keyword "brand identity with AI"
```

Run tests:

```bash
python3 -m unittest discover -s tests
```

## Detailed Usage Workflow

### 1. Start With the Case Study

Read the case study first:

[docs/CASE_STUDY.md](docs/CASE_STUDY.md)

This explains the project thinking: why Gear for AI exists, how the research workflow works, why AI is used as an assistant instead of the final author, and how the content connects to Pinterest, lead magnets, and digital products.

### 2. Choose a Content Pillar

Run:

```bash
python3 tools/gear_system.py pillars
```

Use the output to choose a pillar such as:

- Small business branding
- Canva business ideas
- Product description prompts
- Product photography ideas
- Social media prompts for small business

The pillar keeps the article connected to the larger topical map.

### 3. Generate a Research Plan

Run:

```bash
python3 tools/gear_system.py research-plan \
  --seed "product description prompts" \
  --audience "Etsy sellers and handmade business owners"
```

This creates a research structure that helps you look for:

- Repeated audience problems
- Beginner questions
- Emotional language
- Search wording
- Pinterest angles
- Lead magnet opportunities
- Product ideas

The research plan is not the final article. It is the thinking layer before the article.

### 4. Fill the Research Template

Use:

[templates/research_plan.md](templates/research_plan.md)

or:

[templates/topic_cluster_map.md](templates/topic_cluster_map.md)

Document what you find from public audience research, keyword research, Pinterest research, or tool documentation.

Important rule:

Do not invent quotes, screenshots, survey numbers, or test results. If something is an observation, label it as an observation.

### 5. Create an Article Brief

After the research is clear, generate a brief:

```bash
python3 tools/gear_system.py brief \
  --topic "write better Etsy product descriptions" \
  --keyword "Etsy product description prompts" \
  --pillar "product description prompts" \
  --output generated/etsy-product-description-brief.md
```

The generated brief includes:

- Reader problem
- Search intent
- Main keyword
- AI-style prompt
- Pinterest wording
- Commodity risk
- Unique Gear for AI angle
- Article promise
- Suggested outline
- Original elements to include
- Visual asset plan
- CTA idea
- Internal link suggestions

### 6. Draft With the Writing Prompt

Use:

[prompts/03_write_article.md](prompts/03_write_article.md)

Paste the article brief into the prompt and draft the article with your AI tool of choice.

The goal is not to let AI write freely. The goal is to give it enough structure so the draft starts in the right place.

### 7. Humanize the Draft

Use:

[prompts/04_humanize_article.md](prompts/04_humanize_article.md)

Then apply the 5-pass humanizer workflow:

1. Pattern surgery
2. Gear for AI voice alignment
3. Clarity pass
4. Specificity pass
5. Final human polish

Read more here:

[docs/HUMANIZER_WORKFLOW.md](docs/HUMANIZER_WORKFLOW.md)

### 8. Audit the Draft

Save your draft as a Markdown file, then run:

```bash
python3 tools/gear_system.py audit path/to/draft.md \
  --keyword "your focus keyword"
```

The audit checks for:

- Robotic or hype-heavy phrases
- Originality markers
- CTA markers
- Clear section structure
- Keyword placement
- Second-person language
- AI-search friendly question headings

This is not a replacement for human editing, but it is a useful quality check.

### 9. Plan Visuals, Pinterest Pins, and Product Path

Use these templates:

- [templates/pinterest_pin_plan.md](templates/pinterest_pin_plan.md)
- [templates/lead_magnet_plan.md](templates/lead_magnet_plan.md)
- [templates/product_funnel_map.md](templates/product_funnel_map.md)

Each article should connect to at least one practical next step:

- A worksheet
- A checklist
- A prompt pack
- A Pinterest pin
- A related article
- A digital product path

### 10. Publish and Improve

Before publishing, run the quality gate:

[templates/article_quality_gate.md](templates/article_quality_gate.md)

Then improve the article over time based on:

- Search queries
- Pinterest performance
- Reader questions
- Product funnel needs
- New examples or tests

## CLI Command Reference

### List Content Pillars

```bash
python3 tools/gear_system.py pillars
```

Use this when you want to choose a strategic content area before creating a new article.

### Generate Research Plan

```bash
python3 tools/gear_system.py research-plan \
  --seed "Canva business ideas" \
  --audience "beginner Canva users"
```

Optional output file:

```bash
python3 tools/gear_system.py research-plan \
  --seed "Canva business ideas" \
  --audience "beginner Canva users" \
  --output generated/canva-business-research-plan.md
```

### Generate Article Brief

```bash
python3 tools/gear_system.py brief \
  --topic "create a brand identity with AI" \
  --keyword "brand identity with AI" \
  --pillar "small business branding"
```

Optional output file:

```bash
python3 tools/gear_system.py brief \
  --topic "create a brand identity with AI" \
  --keyword "brand identity with AI" \
  --pillar "small business branding" \
  --output generated/brand-identity-brief.md
```

### Audit a Draft

```bash
python3 tools/gear_system.py audit examples/ai-brand-identity-brief.md \
  --keyword "brand identity with AI"
```

Set a stricter minimum score:

```bash
python3 tools/gear_system.py audit path/to/draft.md \
  --keyword "your keyword" \
  --min-score 85
```

## Example Workflow

Here is one complete example:

1. Pick the pillar: `Canva business ideas`
2. Generate a research plan for beginner Canva users
3. Fill the research template with observed audience problems
4. Choose the article angle: "Canva Business Ideas for Beginners: How to Use AI to Choose a Simple Product"
5. Generate the article brief
6. Draft with the writing prompt
7. Humanize the draft
8. Audit the draft with the CLI
9. Create a Pinterest pin plan
10. Offer the lead magnet: "10 Digital Products You Can Make This Weekend"
11. Connect the article to The Canva Idea Vault product concept

## Core Workflow

The Gear for AI workflow has eleven stages:

1. Choose one audience problem
2. Research real discussions and pain points
3. Group problems into clusters
4. Map the keyword, Pinterest wording, and AI-style question
5. Choose a non-commodity angle
6. Create the article brief
7. Generate an AI-assisted draft
8. Run the humanizer workflow
9. Plan visuals, Pinterest pins, and CTA
10. Connect the article to a lead magnet or product path
11. Improve based on search, reader, and product feedback

## Quality Standard

Every article should pass this sentence:

> This article helps a creative small business owner make one clearer decision or create one useful thing with AI.

If the article does not do that, the idea needs more work before publishing.

## Key Docs

- [Project Case Study](docs/CASE_STUDY.md)
- [System Overview](docs/SYSTEM_OVERVIEW.md)
- [Research Agent Workflow](docs/RESEARCH_AGENT_WORKFLOW.md)
- [AI Search SEO Method](docs/AI_SEARCH_SEO_METHOD.md)
- [Humanizer Workflow](docs/HUMANIZER_WORKFLOW.md)
- [Pinterest and Product Funnel](docs/PINTEREST_PRODUCT_FUNNEL.md)
- [Detailed Usage Guide](docs/USAGE_GUIDE.md)
- [GitHub Publishing Guide](docs/GITHUB_PUBLISHING_GUIDE.md)

## Publish This Project on GitHub

If the folder is not a git repository yet, run:

```bash
git init
git add .
git commit -m "Add Gear for AI research content system"
git branch -M main
```

Then create a public GitHub repository and push it:

```bash
git remote add origin https://github.com/YOUR-USERNAME/gear-for-ai-content-system.git
git push -u origin main
```

Or use the GitHub CLI:

```bash
gh repo create gear-for-ai-content-system --public --source=. --remote=origin --push
```

For a more detailed publishing checklist, read:

[docs/GITHUB_PUBLISHING_GUIDE.md](docs/GITHUB_PUBLISHING_GUIDE.md)

## Portfolio Description You Can Use

```text
Gear for AI is an AI-assisted research, content, and product system for creative small business owners. I built the system to show how AI can support audience research, SEO planning, article briefs, humanized content editing, Pinterest planning, lead magnets, and digital product strategy without producing generic AI content. The project includes reusable prompts, templates, documentation, examples, and a Python CLI for generating research plans, article briefs, and quality audits.
```

## License and Use

The software files in `tools/` and `tests/` are MIT licensed. The Gear for AI brand strategy, prompts, templates, case study, examples, and written content are shared for portfolio review and educational reference only. See [LICENSE](LICENSE).
