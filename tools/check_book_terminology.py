#!/usr/bin/env python3
"""
CLI entrypoint for the modular Anti-Frankenstein Terminology & Prose Hygiene Orchestrator.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.terminology.orchestrator import run_cli

if __name__ == "__main__":
    sys.exit(run_cli())
