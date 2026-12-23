"""The README's pictures in English say nothing in Spanish.

The anonymizer names what it covers in Spanish whatever the window's
language («/media/unidad1»), and one of the first English pictures showed it.
"""

import dataclasses
import unittest

from tests.test_equipos import EQUIPOS, shared_snapshot
from tools import capturas_readme


class TestInEnglish(unittest.TestCase):
    def test_a_numbered_substitute(self):
        for covered, english in (("/media/unidad1", "/media/drive1"),
                                 ("/dev/mapper/volumen12-root", "/dev/mapper/volume12-root"),
                                 ("interfaz2", "interface2"), ("unidad", "unidad"),
                                 ("comunidad1", "comunidad1"), ("/media/unidad1x", "/media/unidad1x")):
            with self.subTest(covered=covered):
                self.assertEqual(capturas_readme.in_english(covered), english)

    def test_a_whole_snapshot(self):
        """The mounts change and nothing else does."""
        snapshot = shared_snapshot(EQUIPOS / "5800x3d")
        first, *others = snapshot.disks
        partition, *rest = first.partitions
        covered = dataclasses.replace(snapshot, disks=(dataclasses.replace(first, partitions=(
            dataclasses.replace(partition, mountpoint="/media/unidad1"), *rest)), *others))
        english = capturas_readme.in_english(covered)
        self.assertEqual(english.disks[0].partitions[0].mountpoint, "/media/drive1")
        self.assertNotIn("unidad1", repr(english))
        # What has nothing covered is the same object, not a copy.
        self.assertIs(english.cpu, snapshot.cpu)
        self.assertEqual(english.board, snapshot.board)


if __name__ == "__main__":
    unittest.main()
