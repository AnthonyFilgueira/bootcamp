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

if __name__ == "__main__":
    unittest.main()
