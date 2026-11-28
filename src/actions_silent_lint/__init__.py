"""Check that every workflow_run trigger names a workflow that exists, and that
no action manifest holds an expression GitHub refuses to load. See
the README.

The command (cli.py) finds a repository's files and parses them with yq.
Library callers supply one JSON-compatible document per file, equivalent to
what the command decodes from yq after alias expansion, with `on` kept as a
string key and scalar types preserved. Treat parse errors as lint failures
before invoking the judges. Report the `unchecked` entries from `judge_parents`
even if it returns no findings.

The package root exports these names. The definitions document their behavior:

    judge_parents        parents.judge, over every workflow of a repository
    judge_manifest       manifests.judge, over one action manifest
    is_evaluated         manifests.is_evaluated
    render_position      manifests.render
    compile_entry, selected, Pattern, Invalid, Unmodelled   from patterns.py
"""

import sys

# Checked here, before any other module of the package is imported, so an older
# interpreter gets this message rather than a syntax error from a newer form.
if sys.version_info < (3, 12):  # noqa: UP036 - the point is to run on older ones
    sys.exit("actions-silent-lint needs Python 3.12 or newer")

# Below the version check, for the reason it gives.
from actions_silent_lint.manifests import is_evaluated
from actions_silent_lint.manifests import judge as judge_manifest
from actions_silent_lint.manifests import render as render_position
from actions_silent_lint.parents import judge as judge_parents
from actions_silent_lint.patterns import (
    Invalid,
    Pattern,
    Unmodelled,
    compile_entry,
    selected,
)

__all__ = [
    "Invalid",
    "Pattern",
    "Unmodelled",
    "compile_entry",
    "is_evaluated",
    "judge_manifest",
    "judge_parents",
    "render_position",
    "selected",
]
