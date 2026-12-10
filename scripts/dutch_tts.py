#!/usr/bin/env python3
"""Backward-compatible wrapper for scripts/tutor_tts.py (defaults to --lang nl)."""

from __future__ import annotations

from tutor_tts import main

if __name__ == "__main__":
    raise SystemExit(main())
