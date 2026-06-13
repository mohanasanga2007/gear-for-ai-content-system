# GitHub Publishing Guide

Use this guide to publish the Gear for AI Research, Content & Product System as a public GitHub project for your portfolio.

## Recommended Repository Name

```text
gear-for-ai-content-system
```

## Recommended GitHub Description

Use this in the GitHub "About" description field:

```text
AI-assisted research, SEO content, humanizer, Pinterest, and digital product workflow system for Gear for AI.
```

## Recommended Topics

Add these GitHub topics:

```text
ai-content-system
content-strategy
seo
ai-search
prompt-engineering
canva
pinterest-marketing
digital-products
python-cli
portfolio-project
```

## Before Publishing

Run the tests:

```bash
python3 -m unittest discover -s tests
```

Run the example audit:

```bash
python3 tools/gear_system.py audit examples/ai-brand-identity-brief.md \
  --keyword "brand identity with AI"
```

Generate a sample research plan:

```bash
python3 tools/gear_system.py research-plan \
  --seed "Canva business ideas" \
  --audience "beginner Canva users and creative small business owners"
```

## Option 1: Publish With GitHub CLI

From the project folder:

```bash
git init
git add .
git commit -m "Add Gear for AI research content system"
git branch -M main
gh repo create gear-for-ai-content-system --public --source=. --remote=origin --push
```

If GitHub CLI asks you to log in:

```bash
gh auth login
```

Then rerun:

```bash
gh repo create gear-for-ai-content-system --public --source=. --remote=origin --push
```

## Option 2: Publish Manually on GitHub

1. Go to GitHub.
2. Click `New repository`.
3. Repository name: `gear-for-ai-content-system`.
4. Set visibility to `Public`.
5. Do not add a README, license, or gitignore on GitHub because this project already has them.
6. Create the repository.
7. Copy the repository URL.

Then run:

```bash
git init
git add .
git commit -m "Add Gear for AI research content system"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/gear-for-ai-content-system.git
git push -u origin main
```

## After Publishing

In the GitHub repository sidebar:

1. Add the description.
2. Add the topics.
3. Add the website link: `https://gearforai.com/`.
4. Make sure the README renders correctly.
5. Check that the GitHub Actions workflow runs.

## Portfolio Link Text

Use this near the project link in your portfolio:

```text
View the public GitHub project
```

## Portfolio Project Description

You can use this description:

```text
Gear for AI is an AI-assisted research, content, and product system for creative small business owners. I built the system to show how AI can support audience research, SEO planning, article briefs, humanized content editing, Pinterest planning, lead magnets, and digital product strategy without producing generic AI content. The repository includes reusable prompts, templates, documentation, examples, and a Python CLI for generating research plans, article briefs, and quality audits.
```

## Short Portfolio Description

```text
Built a public AI-assisted content operating system for Gear for AI, including research workflows, SEO article briefs, humanizer prompts, Pinterest planning, lead magnet templates, product funnel mapping, and a Python CLI for content quality checks.
```

## What to Highlight in Your Portfolio

Mention these points:

- You designed the content system, not just individual prompts.
- You used AI for research, structure, and workflow support.
- You kept human judgment responsible for strategy, voice, quality, and usefulness.
- You connected SEO content with Pinterest, lead magnets, and digital products.
- You built a small CLI to make the system more concrete and reusable.

## Common Publishing Mistakes

Avoid:

- Creating the GitHub repo with a second README that conflicts with this one
- Forgetting to make the repository public
- Publishing before running tests
- Leaving the GitHub description blank
- Forgetting to add topics
- Linking to the folder locally instead of the public GitHub URL

## Final Check

Before adding the GitHub link to your portfolio, confirm:

- The repository is public.
- The README appears on the repo homepage.
- The project description is visible in the GitHub sidebar.
- The topics are added.
- The Actions tab shows the quality workflow.
- The portfolio link opens the public GitHub repository.
