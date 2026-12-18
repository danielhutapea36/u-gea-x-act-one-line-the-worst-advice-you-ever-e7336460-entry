"""Unit tests for the worst-advice one-liner entry."""

import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main

EXPECTED = "They said 'never turn down free food', so I ate the day-old office sushi and spent the weekend hugging the toilet."


class TestLine(unittest.TestCase):
    def test_exact_content(self):
        self.assertEqual(main.LINE, EXPECTED)

    def test_char_count(self):
        self.assertEqual(len(main.LINE), 114)
        self.assertLessEqual(len(main.LINE), 140)
        self.assertGreaterEqual(len(main.LINE), 1)

    def test_word_count(self):
        self.assertEqual(len(main.LINE.split()), 21)

    def test_one_line(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)

    def test_ends_with_full_stop(self):
        self.assertTrue(main.LINE.endswith("."))

    def test_gate_accepts_line(self):
        self.assertIsNone(main.validate(main.LINE))

    def test_names_advice_and_cost(self):
        # Judge criterion 3: a concrete piece of advice and a hint of the damage.
        self.assertIn("never turn down free food", main.LINE)
        self.assertIn("hugging the toilet", main.LINE)


class TestGateRejections(unittest.TestCase):
    def test_two_lines(self):
        self.assertIsNotNone(main.validate("They said eat it.\nI did."))

    def test_overlong(self):
        self.assertIsNotNone(main.validate("x" * 140 + "."))

    def test_empty(self):
        self.assertIsNotNone(main.validate(""))
        self.assertIsNotNone(main.validate("   "))

    def test_no_full_stop(self):
        self.assertIsNotNone(main.validate("They said eat the sushi"))

    def test_double_space_rejected(self):
        self.assertIsNotNone(main.validate("They said  eat the sushi."))

    def test_leading_whitespace_rejected(self):
        self.assertIsNotNone(main.validate(" They said eat the sushi."))


class TestOutputPath(unittest.TestCase):
    def test_positional_arg(self):
        self.assertEqual(main.resolve_output_path(["main.py", "/tmp/a.txt"]), "/tmp/a.txt")

    def test_output_flag_separate(self):
        self.assertEqual(
            main.resolve_output_path(["main.py", "--output", "/tmp/b.txt"]),
            "/tmp/b.txt",
        )

    def test_output_flag_equals(self):
        self.assertEqual(
            main.resolve_output_path(["main.py", "--output=/tmp/c.txt"]),
            "/tmp/c.txt",
        )

    def test_env_var(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = os.environ.get("MAKEFUN_OUTPUT_DIR")
            os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
            try:
                self.assertEqual(
                    main.resolve_output_path(["main.py"]),
                    os.path.join(tmp, "entry.txt"),
                )
            finally:
                if old is None:
                    del os.environ["MAKEFUN_OUTPUT_DIR"]
                else:
                    os.environ["MAKEFUN_OUTPUT_DIR"] = old

    def test_default(self):
        old = os.environ.pop("MAKEFUN_OUTPUT_DIR", None)
        try:
            self.assertEqual(main.resolve_output_path(["main.py"]), "/output/entry.txt")
        finally:
            if old is not None:
                os.environ["MAKEFUN_OUTPUT_DIR"] = old


class TestRun(unittest.TestCase):
    def test_run_writes_exact_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            result = subprocess.run(
                [sys.executable, "-P", "-s", "main.py", out],
                cwd=os.path.dirname(os.path.abspath(__file__)),
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            with open(out, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), EXPECTED + "\n")

    def test_determinism(self):
        with tempfile.TemporaryDirectory() as tmp:
            outs = []
            for name in ("one.txt", "two.txt"):
                out = os.path.join(tmp, name)
                subprocess.run(
                    [sys.executable, "-P", "-s", "main.py", out],
                    cwd=os.path.dirname(os.path.abspath(__file__)),
                    capture_output=True,
                    check=True,
                )
                with open(out, encoding="utf-8") as handle:
                    outs.append(handle.read())
            self.assertEqual(outs[0], outs[1])


if __name__ == "__main__":
    unittest.main()
