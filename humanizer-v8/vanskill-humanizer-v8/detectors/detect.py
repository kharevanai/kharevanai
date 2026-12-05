#!/usr/bin/env python3
"""Pluggable detector interface for humanizer v8 Layer 3.

Backend selected via HUMANIZER_DETECTOR env var:
    stub        (default) no detector; returns {"available": false}
    gptzero     requires GPTZERO_API_KEY
    local-proxy requires LOCAL_DETECTOR_CMD (shell command reading text
                on stdin, printing a 0.0-1.0 AI score on stdout)

Usage:
    python3 detect.py --check              # is any backend configured?
    python3 detect.py <file>               # score a file
    cat draft.md | python3 detect.py       # score stdin

Output: JSON on stdout.
    {"available": true, "backend": "gptzero", "ai_score": 0.87}
    {"available": false, "reason": "..."}

Exit code 0 always (availability is data, not an error).
"""

import json
import os
import subprocess
import sys
import urllib.request

BACKEND = os.environ.get("HUMANIZER_DETECTOR", "stub").lower()


def result(payload):
    print(json.dumps(payload, indent=2))
    sys.exit(0)


def read_text():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args:
        with open(args[0], encoding="utf-8") as f:
            return f.read()
    return sys.stdin.read()


def check_only():
    return "--check" in sys.argv


def run_stub():
    result({"available": False, "backend": "stub",
            "reason": "No detector configured. Set HUMANIZER_DETECTOR to "
                      "gptzero or local-proxy. Pangram has no wired backend; point "
                      "local-proxy at a Pangram client if you get API access."})


def run_gptzero():
    key = os.environ.get("GPTZERO_API_KEY")
    if not key:
        result({"available": False, "backend": "gptzero",
                "reason": "GPTZERO_API_KEY not set"})
    if check_only():
        result({"available": True, "backend": "gptzero"})
    text = read_text()
    req = urllib.request.Request(
        "https://api.gptzero.me/v2/predict/text",
        data=json.dumps({"document": text}).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-api-key": key},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        body = json.load(resp)
    # completely_generated_prob per GPTZero v2 API docs; verify the field
    # name against current docs when first wiring a real key.
    doc = body.get("documents", [{}])[0]
    score = doc.get("completely_generated_prob")
    result({"available": True, "backend": "gptzero", "ai_score": score,
            "raw": doc})


def run_local_proxy():
    cmd = os.environ.get("LOCAL_DETECTOR_CMD")
    if not cmd:
        result({"available": False, "backend": "local-proxy",
                "reason": "LOCAL_DETECTOR_CMD not set"})
    if check_only():
        result({"available": True, "backend": "local-proxy"})
    text = read_text()
    proc = subprocess.run(cmd, shell=True, input=text.encode("utf-8"),
                          capture_output=True, timeout=300)
    if proc.returncode != 0:
        result({"available": False, "backend": "local-proxy",
                "reason": "command failed: " + proc.stderr.decode("utf-8", "replace")[:500]})
    score = float(proc.stdout.decode("utf-8").strip())
    result({"available": True, "backend": "local-proxy", "ai_score": score})


def main():
    backends = {"stub": run_stub, "gptzero": run_gptzero,
                "local-proxy": run_local_proxy}
    handler = backends.get(BACKEND)
    if handler is None:
        result({"available": False,
                "reason": f"unknown backend '{BACKEND}', valid: {sorted(backends)}"})
    handler()


if __name__ == "__main__":
    main()
