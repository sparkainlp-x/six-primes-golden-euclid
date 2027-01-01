# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import subprocess, sys
for args in (["checks.py"], ["checks.py", "--repair"], ["tests/test_checks.py"]):
    print("+", " ".join(args))
    subprocess.run([sys.executable] + args, check=True)
print("dry run only — not external replication")
