#!/usr/bin/env python3
"""Run from the ROM root after syncing the pinned Apollo manifest."""
import argparse
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
cli = argparse.ArgumentParser(description=__doc__)
cli.add_argument("--check", action="store_true", help="check without changing source files")
args = cli.parse_args()
pending = []
errors = []
for row in (here / "patches.list").read_text().splitlines():
    project, base, filename = row.split()
    patch = str(here / "patches" / filename)
    git = ["git", "-C", project]
    if not (Path(project) / ".git").exists():
        errors.append(f"{project}: missing checkout")
        continue
    head = subprocess.check_output(git + ["rev-parse", "HEAD"], text=True).strip()
    if head != base:
        errors.append(f"{project}: expected {base}, found {head}")
        continue
    def matches(*flags):
        return subprocess.run(git + ["apply", "--check", *flags, patch],
                              capture_output=True).returncode == 0
    if matches("--reverse"):
        print("Already applied", project)
    elif matches():
        pending.append((git, patch))
        print("Ready", project)
    else:
        errors.append(f"{project}: incompatible edits, inspect {filename}")

link = Path("hardware/qcom-caf/sdm845/Android.bp")
src = Path("hardware/qcom-caf/common/os_pickup_qssi.bp")
if not src.is_file() or not link.is_symlink() or link.resolve() != src.resolve():
    errors.append(f"Check repo sync linkfile {link}")
if errors:
    sys.exit("\n".join(errors))
if not args.check:
    for git, patch in pending:
        subprocess.run(git + ["apply", patch], check=True)
    print(f"Applied {len(pending)} patches.")

