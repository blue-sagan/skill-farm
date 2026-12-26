import unittest

from install_skills import remove_leading_frontmatter, safe_skill_name, valid_source_url


class InstallerTests(unittest.TestCase):
    def test_skill_names_are_safe_and_stable(self):
        first = safe_skill_name("../Cloudflare Agents SDK", "provider:cloudflare:agents")
        second = safe_skill_name("../Cloudflare Agents SDK", "provider:cloudflare:agents")
        self.assertEqual(first, second)
        self.assertNotIn("/", first)
        self.assertNotIn("..", first)

    def test_raw_github_skill_urls_are_accepted(self):
        self.assertTrue(valid_source_url(
            "https://raw.githubusercontent.com/cloudflare/skills/main/skills/agents-sdk/SKILL.md"
        ))

    def test_non_skill_and_untrusted_hosts_are_rejected(self):
        self.assertFalse(valid_source_url("https://example.com/SKILL.md"))
        self.assertFalse(valid_source_url("https://raw.githubusercontent.com/cloudflare/skills/main/README.md"))
        self.assertFalse(valid_source_url("http://raw.githubusercontent.com/cloudflare/skills/main/SKILL.md"))

    def test_leading_yaml_frontmatter_is_removed(self):
        markdown = "---\nname: old-name\ndescription: old\n---\n\n# Body\n"
        self.assertEqual(remove_leading_frontmatter(markdown), "# Body")

    def test_body_without_frontmatter_is_preserved(self):
        self.assertEqual(remove_leading_frontmatter("# Title\n\nBody"), "# Title\n\nBody")


if __name__ == "__main__":
    unittest.main()
