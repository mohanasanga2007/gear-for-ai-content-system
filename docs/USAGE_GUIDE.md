# Detailed Usage Guide

This guide explains how to use the Gear for AI Research, Content & Product System from the first topic idea to a publishable article, Pinterest plan, lead magnet, and product path.

## Before You Start

You need:

- Python 3
- A terminal
- A Markdown editor
- An AI writing tool such as ChatGPT or Claude
- Optional: Canva for visuals and Pinterest assets

You do not need to install Python packages. The CLI uses only the Python standard library.

## Step 1: Understand the System

Start with these files:

- [CASE_STUDY.md](CASE_STUDY.md)
- [SYSTEM_OVERVIEW.md](SYSTEM_OVERVIEW.md)
- [RESEARCH_AGENT_WORKFLOW.md](RESEARCH_AGENT_WORKFLOW.md)

These explain the project logic:

- AI is used as an assistant, not the final author.
- Research comes before drafting.
- Every article needs a non-generic angle.
- The final article must help the reader make one clearer decision or create one useful thing with AI.

## Step 2: Choose a Content Pillar

Run:

```bash
python3 tools/gear_system.py pillars
```

Pick the pillar that best matches your topic.

Examples:

- Use `small business branding` for brand identity, colours, fonts, logo direction, and voice.
- Use `Canva business ideas` for Canva product ideas, digital product planning, and beginner product workflows.
- Use `product description prompts` for Etsy descriptions, ecommerce product copy, and prompt examples.
- Use `product photography ideas` for AI product images, photo prompts, and visual workflows.

Why this matters:

The pillar keeps the article connected to the larger Gear for AI topical map. It also makes internal linking, Pinterest planning, and product funnel planning easier later.

## Step 3: Generate a Research Plan

Use the CLI:

```bash
python3 tools/gear_system.py research-plan \
  --seed "Canva business ideas" \
  --audience "beginner Canva users and creative small business owners"
```

The command gives you a research structure for:

- Sources to review
- Questions to investigate
- What the research agent should do
- What the research agent should not do
- Pattern notes
- Topic clusters
- Content opportunities
- Evidence notes

To save the plan:

```bash
python3 tools/gear_system.py research-plan \
  --seed "Canva business ideas" \
  --audience "beginner Canva users and creative small business owners" \
  --output generated/canva-business-research-plan.md
```

## Step 4: Collect Audience Research

Use the research plan to review public audience signals such as:

- Reddit discussions
- Forum-style questions
- Pinterest keyword wording
- Google keyword ideas
- Tool documentation
- Your own customer or reader observations

Look for repeated patterns, not one-off comments.

Useful things to capture:

- What people are confused about
- What they have already tried
- What words they use
- What tools they mention
- What sounds emotionally frustrating
- What would count as a small win

Do not invent data. If something is only an observation, label it as an observation.

## Step 5: Turn Research Into Topic Clusters

Use:

[../templates/topic_cluster_map.md](../templates/topic_cluster_map.md)

Example clusters:

| Cluster | Audience Problem | Search Wording | AI Angle | Funnel Asset |
| --- | --- | --- | --- | --- |
| Canva product ideas | I know Canva but do not know what to sell | Canva business ideas | Use AI to choose a simple product | Lead magnet |
| Product descriptions | I made a product but cannot describe it | product description prompts | Use AI to create better Etsy copy | Prompt pack |
| Pinterest promotion | I need traffic but do not know what to pin | Pinterest titles | Use AI to brainstorm pin angles | Pin plan |

The cluster helps you decide whether the topic should become:

- A blog post
- A prompt pack
- A lead magnet
- A Pinterest pin
- A paid product section

## Step 6: Choose a Non-Commodity Angle

Before writing, ask:

Could a generic AI model write this article without the Gear for AI context?

If yes, the angle is too weak.

Add one of these:

- Prompt test
- Mini case study
- Before-after example
- Practical workflow
- Checklist or worksheet
- Decision framework
- Realistic small business example
- Visual process
- Honest mistake or limitation section

Example:

Weak angle:

```text
10 AI tools for small business
```

Stronger angle:

```text
I tested 5 AI prompts for a handmade candle product description. Here is what made the copy sound less generic.
```

## Step 7: Generate an Article Brief

Run:

```bash
python3 tools/gear_system.py brief \
  --topic "write better Etsy product descriptions" \
  --keyword "Etsy product description prompts" \
  --pillar "product description prompts" \
  --output generated/etsy-product-description-brief.md
```

The brief gives you:

- Reader problem
- Search intent
- Keyword and AI prompt map
- Commodity risk
- Unique Gear for AI angle
- Article promise
- Suggested outline
- Original elements to include
- Visual asset plan
- CTA idea
- Internal link suggestions
- External source suggestions

## Step 8: Draft the Article

Use:

[../prompts/03_write_article.md](../prompts/03_write_article.md)

Paste the article brief into the prompt.

The article should:

- Answer the main question in the first paragraph
- Use clear H2 sections
- Include a real or realistic example
- Include prompts, checklists, or frameworks
- Avoid fake authority and unsupported claims
- End with a useful next step

## Step 9: Humanize the Draft

Use:

[../prompts/04_humanize_article.md](../prompts/04_humanize_article.md)

Then apply the 5-pass editing system:

1. Pattern surgery: remove obvious AI-writing patterns.
2. Voice alignment: make it sound like Gear for AI.
3. Clarity pass: simplify sentences and reduce jargon.
4. Specificity pass: add examples, prompts, scenarios, and decisions.
5. Final polish: read it as the target reader and remove anything that feels fake or vague.

## Step 10: Audit the Draft

Run:

```bash
python3 tools/gear_system.py audit path/to/draft.md \
  --keyword "Etsy product description prompts"
```

The audit gives a score and checks for:

- Banned robotic phrases
- Originality markers
- CTA markers
- H2 structure
- Keyword placement
- Second-person language
- Question-style headings

If the score is low, revise the article before publishing.

## Step 11: Plan Visuals

Use the visual asset plan from the article brief.

Common assets:

- Hero image
- Workflow graphic
- Prompt before-after graphic
- Checklist preview
- Pinterest pin
- Worksheet preview

Each image should have:

- Purpose
- Placement
- Filename
- Natural alt text

## Step 12: Plan Pinterest Distribution

Use:

[../templates/pinterest_pin_plan.md](../templates/pinterest_pin_plan.md)

Create multiple pin angles:

- Problem-first pin
- Checklist pin
- AI-help pin
- Before-after pin
- Beginner workflow pin

Remember:

Pinterest users may search for the outcome, not the word AI.

Example:

- Pinterest keyword: `Canva business ideas`
- AI angle: `Use AI to choose a simple digital product idea`
- Lead magnet: `10 Digital Products You Can Make This Weekend`

## Step 13: Add a Lead Magnet or CTA

Use:

[../templates/lead_magnet_plan.md](../templates/lead_magnet_plan.md)

Good lead magnet types:

- Worksheet
- Checklist
- Prompt pack
- Swipe file
- Canva planning sheet
- Scorecard
- Mini workbook
- One-page template

The CTA should feel useful, not pushy.

## Step 14: Connect to a Product Path

Use:

[../templates/product_funnel_map.md](../templates/product_funnel_map.md)

The Gear for AI product funnel is:

```text
Pinterest pin
-> Blog post or landing page
-> Free lead magnet
-> Email list
-> Paid digital product
```

Example product path:

- Topic: Canva business ideas
- Article: Canva Business Ideas for Beginners
- Lead magnet: 10 Digital Products You Can Make This Weekend
- Paid product: The Canva Idea Vault

## Step 15: Publish and Improve

Before publishing, use:

[../templates/article_quality_gate.md](../templates/article_quality_gate.md)

After publishing, improve the article based on:

- Search queries
- Pinterest saves and clicks
- Reader questions
- Better examples
- Tool changes
- Product funnel needs

The system is meant to improve over time.

## Common Mistakes to Avoid

- Starting with a full AI draft before doing research
- Publishing broad AI tips without a specific reader problem
- Writing for keywords without a useful article promise
- Using AI as the final writer
- Adding fake data or fake tests
- Making every Pinterest title sound like AI hype
- Forgetting the lead magnet or next step

## Final Rule

Every piece of content should pass this sentence:

> This helps a creative small business owner make one clearer decision or create one useful thing with AI.
