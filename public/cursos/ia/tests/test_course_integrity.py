import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

class CourseIntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "course.json").read_text(encoding="utf-8"))

    def test_course_has_four_levels_and_sixteen_modules(self):
        self.assertEqual(len({m["level"] for m in self.data["modules"]}), 4)
        self.assertEqual(len(self.data["modules"]), 16)

    def test_course_has_thirty_two_lessons(self):
        lessons = [l for m in self.data["modules"] for l in m["lessons"]]
        self.assertEqual(len(lessons), 32)
        self.assertEqual(len({l["id"] for l in lessons}), 32)

    def test_every_lesson_has_script_visual_and_code(self):
        for module in self.data["modules"]:
            for lesson in module["lessons"]:
                with self.subTest(lesson=lesson["id"]):
                    self.assertTrue(lesson["narration"].strip())
                    self.assertTrue(lesson["visual"].strip())
                    self.assertTrue(lesson["code"].strip())

    def test_required_course_pages_exist(self):
        for name in ("index.html", "evaluation.html", "report.html", "certificate.html", "verify.html"):
            self.assertTrue((ROOT / name).is_file(), name)

    def test_dashboard_and_mobile_navigation_contract(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        app = (ROOT / "app.js").read_text(encoding="utf-8")
        for marker in ("mobileNavToggle", "courseSidebar", "sidebarBackdrop", "dashboardProgress", "dashboardModules", "dashboardLessons"):
            with self.subTest(marker=marker):
                self.assertIn(marker, html)
        self.assertIn("closeMobileNav", app)
        self.assertIn('aria-selected', html)

    def test_accessibility_and_responsive_styles_are_present(self):
        css = (ROOT / "styles.css").read_text(encoding="utf-8")
        for marker in ("max-width:720px", "prefers-reduced-motion", ":focus-visible", ".sidebar-backdrop"):
            with self.subTest(marker=marker):
                self.assertIn(marker, css)
        self.assertTrue((ROOT / "docs" / "ux-audit.md").is_file())

if __name__ == "__main__":
    unittest.main()
