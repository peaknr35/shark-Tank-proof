"""The handoff from the plan to a builder: one brief, scoped by the verdict, with labels on every fact."""
import os
import unittest

from _load import ROOT, SKILLS_DIR

BRIEF = os.path.join(SKILLS_DIR, "kill-or-build", "build-brief.md")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


class BuildBrief(unittest.TestCase):
    def test_the_template_exists_and_the_skill_points_at_it(self):
        self.assertTrue(os.path.isfile(BRIEF))
        skill = read(os.path.join(SKILLS_DIR, "kill-or-build", "SKILL.md"))
        self.assertIn("${CLAUDE_SKILL_DIR}/build-brief.md", skill)
        self.assertIn("founder/build-brief.md", skill)

    def test_every_verdict_says_what_to_build(self):
        for text in (read(BRIEF), read(os.path.join(SKILLS_DIR, "kill-or-build", "SKILL.md"))):
            for verdict in ("| Incomplete |", "| Not yet |", "| Unproven |", "| Profitable |"):
                self.assertIn(verdict, text)
            self.assertIn("Not the product.", text)

    def test_an_unproven_plan_never_asks_for_the_product(self):
        row = [line for line in read(BRIEF).splitlines() if line.startswith("| Unproven |")][0]
        self.assertIn("/prove-it", row)
        self.assertIn("Not the product.", row)

    def test_the_brief_carries_labels_and_refuses_to_fill_gaps(self):
        text = read(BRIEF)
        for word in ("MEASURED", "PLANNED", "SIMULATED", "NOT FOUND", "[no claim]", "gate public"):
            self.assertIn(word, text)

    def test_built_is_not_sold(self):
        for path in (BRIEF, os.path.join(SKILLS_DIR, "kill-or-build", "SKILL.md"), os.path.join(ROOT, "README.md")):
            self.assertIn("Built is not sold", read(path), os.path.relpath(path, ROOT))
        self.assertIn("It is not a demand claim.", read(BRIEF))

    def test_the_stage_map_has_the_build_stage(self):
        text = read(os.path.join(SKILLS_DIR, "receipts", "templates", "CONTEXT.md"))
        self.assertIn("| 14 | the build", text)
        self.assertIn("`build-brief.md`", text)
        self.assertIn("never `demand`", text)


if __name__ == "__main__":
    unittest.main()
