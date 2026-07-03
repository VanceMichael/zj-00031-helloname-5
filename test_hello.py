import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import hello


class GreetingToolValidationTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.history_file = Path(self.temp_dir.name) / "greetings.txt"
        self.history_patch = patch.object(hello, "HISTORY_FILE", self.history_file)
        self.history_patch.start()

    def tearDown(self):
        self.history_patch.stop()
        self.temp_dir.cleanup()

    def test_input_name_writes_history(self):
        with patch("builtins.input", return_value="小明"), patch("sys.stdout", new_callable=io.StringIO) as output:
            hello.add_greeting()

        self.assertIn("你好，小明！", output.getvalue())
        records = hello.get_history_records()
        self.assertEqual(1, len(records))
        self.assertTrue(records[0].endswith(" - 小明"))

    def test_show_history_reads_written_record(self):
        self.history_file.write_text("2026-07-03 10:00:00 - 小明\n", encoding="utf-8")

        with patch("sys.stdout", new_callable=io.StringIO) as output:
            hello.show_history()

        self.assertIn("历史问候记录：", output.getvalue())
        self.assertIn("2026-07-03 10:00:00 - 小明", output.getvalue())

    def test_empty_name_does_not_write_history(self):
        with patch("builtins.input", side_effect=["", "q"]), patch("sys.stdout", new_callable=io.StringIO) as output:
            hello.add_greeting()

        self.assertIn("名字不能为空，请重新输入，或输入 q 退出。", output.getvalue())
        self.assertFalse(self.history_file.exists())
        self.assertEqual([], hello.get_history_records())


if __name__ == "__main__":
    unittest.main()
