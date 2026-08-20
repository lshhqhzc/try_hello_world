# -*- coding: utf-8 -*-
"""hello.py 的单元测试(标准库 unittest)"""
import unittest
from datetime import datetime

from hello import build_greeting, main


class TestBuildGreeting(unittest.TestCase):
    def test_basic(self):
        lines = build_greeting("World")
        self.assertEqual(len(lines), 1)
        self.assertIn("Hello, World!", lines[0])

    def test_repeat(self):
        lines = build_greeting("Python", repeat=3)
        self.assertEqual(len(lines), 3)
        self.assertIn("Hello, Python!", lines[0])

    def test_time_included(self):
        today = datetime.now().strftime("%Y-%m-%d")
        self.assertIn(today, build_greeting("A")[0])

    def test_empty_name_raises(self):
        with self.assertRaises(ValueError):
            build_greeting("")

    def test_invalid_repeat_raises(self):
        with self.assertRaises(ValueError):
            build_greeting("A", repeat=0)


class TestMain(unittest.TestCase):
    def test_main_ok(self):
        self.assertEqual(main(["World"]), 0)

    def test_main_bad_repeat(self):
        self.assertEqual(main(["--repeat", "0", "World"]), 1)


if __name__ == "__main__":
    unittest.main()
