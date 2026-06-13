import unittest

from tools.gear_system import audit_text, build_brief, build_research_plan, normalize_task, slugify, titleize


class GearSystemTests(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(slugify("Brand Identity With AI!"), "brand-identity-with-ai")

    def test_titleize_preserves_ai(self):
        self.assertEqual(titleize("create a brand identity with ai"), "Create a Brand Identity with AI")

    def test_normalize_task_removes_ai_suffix(self):
        self.assertEqual(normalize_task("create a brand identity with AI"), "create a brand identity")

    def test_audit_flags_banned_phrase(self):
        result = audit_text("Unlock the power of AI for your business.", keyword="AI")
        self.assertLess(result.score, 100)
        self.assertTrue(result.failed)

    def test_audit_rewards_specific_article_shape(self):
        text = """# How to Create a Brand Identity With AI

You can create a simple brand identity with AI by preparing your audience, product, brand feeling, and visual direction before asking for design ideas.

## What should you prepare?

Use a checklist before writing the prompt.

## Example

For Linen & Light, a candle business, the improved prompt included customer type, product details, and brand feeling.

## Before and After

Before: make a brand.
After: create a calm, giftable candle brand for thoughtful buyers.

## CTA

Download the worksheet as your next step.
"""
        result = audit_text(text, keyword="brand identity with AI")
        self.assertGreaterEqual(result.score, 80)

    def test_build_brief_contains_topic(self):
        brief = build_brief(
            topic="create a brand identity with AI",
            keyword="brand identity with AI",
            pillar="small business branding",
        )
        self.assertIn("brand identity with AI", brief)
        self.assertIn("small business branding", brief)
        self.assertNotIn("with AI with AI", brief)
        self.assertNotIn("help with create", brief)

    def test_build_research_plan_contains_seed_and_evidence_rules(self):
        plan = build_research_plan("Canva business ideas", "beginner Canva users")
        self.assertIn("Canva Business Ideas", plan)
        self.assertIn("Beginner Canva users", plan)
        self.assertIn("Do not invent quotes", plan)


if __name__ == "__main__":
    unittest.main()
