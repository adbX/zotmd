#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///
"""Install one release wheel and exercise its public API outside the checkout."""

import argparse
import os
import subprocess
import tempfile
from pathlib import Path

_IMPORT_CHECK = """\
import sys
from importlib.metadata import version
from pathlib import Path

import zotmd
import zotmd.paper_source

assert version('zotmd') == zotmd.__version__ == sys.argv[1]
for module in (zotmd, zotmd.paper_source):
    assert Path(module.__file__).resolve().is_relative_to(Path(sys.prefix).resolve())
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("python_version")
    parser.add_argument("dist_dir", type=Path)
    parser.add_argument("version")
    args = parser.parse_args()
    wheel = args.dist_dir.resolve() / f"zotmd-{args.version}-py3-none-any.whl"
    tests = Path(__file__).resolve().parents[1] / "tests"
    sync_test = "test_full_sync_records_child_contract_and_each_attachment_identity"
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        venv = root / "venv"
        python = venv / "bin/python"
        env = os.environ.copy()
        env.pop("PYTHONPATH", None)

        def run(*command: str | Path) -> None:
            subprocess.run(command, cwd=root, env=env, check=True)

        run("uv", "venv", "--python", args.python_version, venv)
        run("uv", "pip", "install", "--python", python, wheel, "pytest==9.1.1")
        run(python, "-I", "-c", _IMPORT_CHECK, args.version)
        run(venv / "bin/zotmd", "--help")
        run(
            python,
            "-I",
            "-m",
            "pytest",
            "-W",
            "error::ResourceWarning",
            tests / f"test_core/test_sync_engine.py::{sync_test}",
            tests / "test_paper_models.py",
            tests / "test_paper_source.py",
            tests / "test_public_api.py",
        )


if __name__ == "__main__":
    main()
