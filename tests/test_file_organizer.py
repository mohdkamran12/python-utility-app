import os
import tempfile
import unittest

from utility_app.file_organizer import FileOrganizerError, organize_files


class FileOrganizerTests(unittest.TestCase):
    def test_missing_directory_raises(self):
        with self.assertRaises(FileOrganizerError):
            organize_files(r"C:\\does-not-exist\\utility-app")

    def test_organize_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            txt_path = os.path.join(temp_dir, "note.txt")
            other_path = os.path.join(temp_dir, "image.png")
            with open(txt_path, "w", encoding="utf-8") as handle:
                handle.write("hello")
            with open(other_path, "w", encoding="utf-8") as handle:
                handle.write("data")

            summary = organize_files(temp_dir)

            self.assertEqual(summary["moved_count"], 2)
            self.assertTrue(os.path.exists(os.path.join(temp_dir, "txt", "note.txt")))
            self.assertTrue(os.path.exists(os.path.join(temp_dir, "png", "image.png")))


if __name__ == "__main__":
    unittest.main()
