#!/usr/bin/env python3
"""Tests for the one-line worst-advice entry.

Runs main.py as a subprocess and checks the exact output line,
the 1-140 character gate, output-path handling, and determinism.
"""

import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")

EXPECTED = (
    "They said 'never turn down free food', so I ate the day-old "
    "office sushi and spent the weekend hugging the toilet."
)


def run_entry(*extra_args, env_extra=None):
    """Run main.py in a subprocess and return the CompletedProcess."""
    env = dict(os.environ)
    env.pop("MAKEFUN_OUTPUT_DIR", None)
    if env_extra:
        env.update(env_extra)
    return subprocess.run(
        [sys.executable, MAIN, *extra_args],
        capture_output=True,
        text=True,
        env=env,
        timeout=30,
    )


class TestExactOutput(unittest.TestCase):
    def test_stdout_is_exactly_the_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_path = os.path.join(tmp, "entry.txt")
            result = run_entry(out_path)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, EXPECTED + "\n")
            self.assertEqual(result.stderr, "")

    def test_output_file_matches_stdout(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_path = os.path.join(tmp, "entry.txt")
            result = run_entry(out_path)
            self.assertEqual(result.returncode, 0, result.stderr)
            with open(out_path, encoding="utf-8") as handle:
                content = handle.read()
            self.assertEqual(content, EXPECTED + "\n")

    def test_line_is_114_characters(self):
        self.assertEqual(len(EXPECTED), 114)

    def test_output_is_one_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_path = os.path.join(tmp, "entry.txt")
            result = run_entry(out_path)
            self.assertEqual(result.returncode, 0, result.stderr)
            lines = result.stdout.splitlines()
            self.assertEqual(len(lines), 1)
            self.assertEqual(lines[0], EXPECTED)

    def test_deterministic_across_two_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = os.path.join(tmp, "first.txt")
            second = os.path.join(tmp, "second.txt")
            run_a = run_entry(first)
            run_b = run_entry(second)
            self.assertEqual(run_a.returncode, 0, run_a.stderr)
            self.assertEqual(run_b.returncode, 0, run_b.stderr)
            self.assertEqual(run_a.stdout, run_b.stdout)
            with open(first, encoding="utf-8") as handle:
                content_a = handle.read()
            with open(second, encoding="utf-8") as handle:
                content_b = handle.read()
            self.assertEqual(content_a, content_b)
            self.assertEqual(content_a, EXPECTED + "\n")


class TestGateValidation(unittest.TestCase):
    def _load_validate(self):
        import importlib.util

        spec = importlib.util.spec_from_file_location("entry_main", MAIN)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.validate

    def test_gate_accepts_the_line(self):
        validate = self._load_validate()
        self.assertTrue(validate(EXPECTED))

    def test_gate_accepts_short_line(self):
        validate = self._load_validate()
        self.assertTrue(validate("ok"))

    def test_gate_accepts_140_characters(self):
        validate = self._load_validate()
        self.assertTrue(validate("x" * 140))

    def test_gate_rejects_empty(self):
        validate = self._load_validate()
        self.assertFalse(validate(""))

    def test_gate_rejects_whitespace_only(self):
        validate = self._load_validate()
        self.assertFalse(validate("   "))
        self.assertFalse(validate("\t\n"))

    def test_gate_rejects_over_140_characters(self):
        validate = self._load_validate()
        self.assertFalse(validate("x" * 141))
        self.assertFalse(validate("word " * 40))

    def test_gate_rejects_two_lines(self):
        validate = self._load_validate()
        self.assertFalse(validate("first line\nsecond line"))
        self.assertFalse(validate("first line\rsecond line"))

    def test_gate_rejects_non_string(self):
        validate = self._load_validate()
        self.assertFalse(validate(None))
        self.assertFalse(validate(123))


class TestOutputPaths(unittest.TestCase):
    def test_positional_output_argument(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_path = os.path.join(tmp, "nested", "entry.txt")
            result = run_entry(out_path)
            self.assertEqual(result.returncode, 0, result.stderr)
            with open(out_path, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), EXPECTED + "\n")

    def test_flag_output_argument(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_path = os.path.join(tmp, "entry.txt")
            result = run_entry("--output", out_path)
            self.assertEqual(result.returncode, 0, result.stderr)
            with open(out_path, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), EXPECTED + "\n")

    def test_env_output_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = run_entry(env_extra={"MAKEFUN_OUTPUT_DIR": tmp})
            self.assertEqual(result.returncode, 0, result.stderr)
            entry_path = os.path.join(tmp, "entry.txt")
            with open(entry_path, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), EXPECTED + "\n")

    def test_cli_path_beats_env_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            cli_path = os.path.join(tmp, "cli.txt")
            result = run_entry(cli_path, env_extra={"MAKEFUN_OUTPUT_DIR": tmp})
            self.assertEqual(result.returncode, 0, result.stderr)
            with open(cli_path, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), EXPECTED + "\n")


if __name__ == "__main__":
    unittest.main()
