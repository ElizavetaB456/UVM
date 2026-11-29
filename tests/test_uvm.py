"""Specification and execution tests."""
import unittest
from pathlib import Path
from assembler import parse
from isa import encode
from interpreter import VM

ROOT = Path(__file__).resolve().parents[1]


class TestUVM(unittest.TestCase):
    """Check all required examples."""

    def test_spec(self):
        """Check fields and exact machine bytes."""
        fields = parse((ROOT / 'examples/spec.asm').read_text())
        self.assertEqual(fields, [(5, 121, 51), (7, 81, 284),
                                  (6, 102, 32), (3, 67, 7, 3)])
        self.assertEqual(b''.join(map(encode, fields)), bytes.fromhex(
            'CD 03 00 98 01 8F 72 04 00 00 36 83 00 1B 1E 06'))

    def test_examples(self):
        """Check copied and compared vectors."""
        cases = {'copy': [12, 34, 56], 'alu': [0, 1, 1],
                 'vector1': [0, 0, 1, 1, 1], 'vector2': [0]*5,
                 'vector3': [1]*5}
        for name, expected in cases.items():
            with self.subTest(name=name):
                source = (ROOT / 'examples' / (name+'.asm')).read_text()
                vm = VM(b''.join(map(encode, parse(source))))
                vm.run()
                self.assertEqual([vm.memory[1100+i]
                                  for i in range(len(expected))], expected)
