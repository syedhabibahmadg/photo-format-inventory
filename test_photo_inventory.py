from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from photo_inventory import inventory


class InventoryTests(unittest.TestCase):
    def test_aliases_and_nonphoto_entries(self):
        with TemporaryDirectory() as temporary:
            folder = Path(temporary)
            (folder / "one.JPG").write_bytes(b"123")
            (folder / "two.jpeg").write_bytes(b"45")
            (folder / "directory.png").mkdir()
            (folder / "notes.txt").touch()
            self.assertEqual(inventory(folder), {"jpeg": {"files": 2, "bytes": 5}})

    def test_missing_folder(self):
        with TemporaryDirectory() as temporary:
            with self.assertRaises(ValueError):
                inventory(Path(temporary) / "missing")
