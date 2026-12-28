import importlib.util
import tempfile
import tomllib
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("update_navigation", ROOT / "_local-scripts/update_navigation.py")
assert SPEC is not None and SPEC.loader is not None
navigation = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(navigation)


class UpdateNavigationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.docs = self.root / "docs"
        self.tech = self.docs / "tech-docs"
        self.tech.mkdir(parents=True)
        self.config = self.root / "zensical.toml"
        self.config.write_text(
            '[project]\n'
            '# Preserve this comment\n'
            'nav = [\n'
            '  { "Home" = "index.md" },\n'
            '  { "Tech Docs" = [\n'
            '    "tech-docs/index.md",\n'
            '    { "Custom OS label" = [\n'
            '      "tech-docs/os/index.md",\n'
            '      { "Explanation" = "tech-docs/os/explanation/index.md" },\n'
            '    ] },\n'
            '  ] },\n'
            ']\n',
            encoding="utf-8",
        )

    def page(self, name):
        path = self.tech / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# Example\n", encoding="utf-8")

    def test_adds_missing_pages_in_existing_and_new_groups_and_is_idempotent(self):
        for path in ("index.md", "os/index.md", "os/explanation/index.md",
                     "os/explanation/my-journey.md", "new-tool/index.md", "new-tool/how-to.md"):
            self.page(path)
        self.assertEqual(navigation.update_navigation(self.config, self.docs), 3)
        text = self.config.read_text(encoding="utf-8")
        nav = tomllib.loads(text)["project"]["nav"]
        self.assertIn("# Preserve this comment", text)
        self.assertEqual(nav[0], {"Home": "index.md"})
        tech = nav[1]["Tech Docs"]
        self.assertEqual(tech[1]["Custom OS label"][1]["Explanation"], [
            {"Explanation": "tech-docs/os/explanation/index.md"},
            {"My Journey": "tech-docs/os/explanation/my-journey.md"},
        ])
        self.assertEqual(tech[2]["New Tool"], [
            "tech-docs/new-tool/index.md",
            {"How To": "tech-docs/new-tool/how-to.md"},
        ])
        self.assertEqual(navigation.update_navigation(self.config, self.docs), 0)
        self.assertEqual(self.config.read_text(encoding="utf-8"), text)

    def test_existing_misdirected_link_is_retained_and_missing_index_added(self):
        self.config.write_text(
            '[project]\nnav = [{ "Tech Docs" = ['
            '{ "OS" = [{ "macOS" = ["tech-docs/os/macos/index.md", '
            '{ "Explanation" = "tech-docs/os/nix/explanation/index.md" }] }] }'
            '] }]\n', encoding="utf-8",
        )
        self.page("os/macos/index.md")
        self.page("os/macos/explanation/index.md")
        self.assertEqual(navigation.update_navigation(self.config, self.docs), 1)
        tech = tomllib.loads(self.config.read_text(encoding="utf-8"))["project"]["nav"][0]["Tech Docs"]
        self.assertEqual(tech[0]["OS"][0]["macOS"][1]["Explanation"], [
            {"Explanation": "tech-docs/os/nix/explanation/index.md"},
            "tech-docs/os/macos/explanation/index.md",
        ])

    def test_ambiguous_group_fails_without_writing(self):
        self.config.write_text(
            '[project]\nnav = [{ "Tech Docs" = ['
            '{ "New Tool" = [] }, { "new-tool" = [] }] }]\n', encoding="utf-8",
        )
        self.page("new-tool/index.md")
        before = self.config.read_text(encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Ambiguous"):
            navigation.update_navigation(self.config, self.docs)
        self.assertEqual(self.config.read_text(encoding="utf-8"), before)

    def test_existing_site_navigation(self):
        source = (ROOT / "zensical.toml").read_text(encoding="utf-8")
        self.config.write_text(source, encoding="utf-8")
        original = tomllib.loads(source)["project"]["nav"]
        navigation.update_navigation(self.config, ROOT / "docs")
        updated_text = self.config.read_text(encoding="utf-8")
        updated = tomllib.loads(updated_text)["project"]["nav"]
        self.assertEqual(
            [item for item in original if "Tech Docs" not in item],
            [item for item in updated if "Tech Docs" not in item],
        )
        parsed_nav = navigation.tomlkit.parse(updated_text)["project"]["nav"]
        tech = next(item["Tech Docs"] for item in parsed_nav if "Tech Docs" in item)
        indexed = navigation.paths(tech)
        files = {
            path.relative_to(ROOT / "docs").as_posix()
            for path in (ROOT / "docs/tech-docs").rglob("*.md")
            if path.is_file()
        }
        self.assertTrue(files <= indexed)
        self.assertEqual(navigation.update_navigation(self.config, ROOT / "docs"), 0)
        self.assertEqual(self.config.read_text(encoding="utf-8"), updated_text)


if __name__ == "__main__":
    unittest.main()
