"""Tests that the judges a caller with its own parser uses are importable from
the package root, each bound to the judge its name says. Two modules both name
theirs `judge`, so a root name pointing at the wrong one would still import;
each case calls the name on a document only its own judge reads correctly."""

from __future__ import annotations

import unittest

from actions_silent_lint import (
    Invalid,
    Pattern,
    Unmodelled,
    compile_entry,
    is_evaluated,
    judge_manifest,
    judge_parents,
    render_position,
    selected,
)


class TheRoot(unittest.TestCase):
    def test_judge_parents_judges_a_whole_repository(self) -> None:
        verdict = judge_parents(
            {
                "build.yml": {"name": "Build and test"},
                "p.yml": {
                    "name": "Publish",
                    "on": {"workflow_run": {"workflows": ["Build"]}},
                },
            }
        )
        self.assertEqual(len(verdict.findings), 1)
        self.assertEqual(verdict.findings[0].path, "p.yml")

    def test_judge_manifest_judges_one_manifest(self) -> None:
        findings = judge_manifest(
            "action.yml",
            {"inputs": {"status": {"description": "${{ job.status }}"}}},
        )
        self.assertEqual(
            [(f.path, f.position) for f in findings],
            [("action.yml", "inputs.status.description")],
        )

    def test_positions(self) -> None:
        self.assertTrue(is_evaluated(("inputs", "x", "default")))
        self.assertFalse(is_evaluated(("inputs", "x", "description")))
        self.assertEqual(
            render_position(("runs", "steps", 0, "run")), "runs.steps[0].run"
        )

    def test_patterns(self) -> None:
        patterns: list[Pattern] = [
            compile_entry("Build*"),
            compile_entry("!Build docs"),
        ]
        self.assertEqual(
            selected(patterns, ["Build", "Build docs", "Deploy"]), {"Build"}
        )
        with self.assertRaises(Invalid):
            compile_entry("[")
        with self.assertRaises(Unmodelled):
            compile_entry("Build****")


if __name__ == "__main__":
    unittest.main()
