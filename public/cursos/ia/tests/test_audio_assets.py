import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
AUDIO = ROOT / "audio"
TIMESTAMP = re.compile(r"^\d{2}:\d{2}:\d{2}\.\d{3} --> \d{2}:\d{2}:\d{2}\.\d{3}$")

class AudioAssetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = json.loads((ROOT / "course.json").read_text(encoding="utf-8"))
        cls.lessons = [lesson for module in data["modules"] for lesson in module["lessons"]]

    def test_every_lesson_has_nonempty_mp3_and_webvtt(self):
        self.assertEqual(len(self.lessons), 32)
        for lesson in self.lessons:
            with self.subTest(lesson=lesson["id"]):
                audio = AUDIO / f"{lesson['id']}.mp3"
                captions = AUDIO / f"{lesson['id']}.vtt"
                self.assertTrue(audio.is_file(), f"Missing narration: {audio.name}")
                self.assertGreater(audio.stat().st_size, 10_000, audio.name)
                self.assertTrue(captions.is_file(), f"Missing subtitles: {captions.name}")
                lines = captions.read_text(encoding="utf-8").splitlines()
                self.assertGreaterEqual(len(lines), 4, captions.name)
                self.assertEqual(lines[0], "WEBVTT", captions.name)
                cue_lines = [line for line in lines if " --> " in line]
                self.assertGreater(len(cue_lines), 0, captions.name)
                self.assertTrue(all(TIMESTAMP.fullmatch(line) for line in cue_lines), captions.name)
                text_lines = [line for line in lines[1:] if line.strip() and " --> " not in line]
                self.assertEqual(len(cue_lines), len(text_lines), captions.name)

if __name__ == "__main__":
    unittest.main()
