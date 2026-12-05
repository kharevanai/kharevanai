#!/usr/bin/env python3
"""Regression evals for measure.py, plus an optional no-skill control.

  python3 evals/run_evals.py                 # cases + human controls
  python3 evals/run_evals.py --control DIR   # also score DIR/<case id>.md
                                             # (outputs from a plain "edit this"
                                             # prompt with the skill OFF)
Exit code 1 if any case or control misbehaves.
"""
import argparse, json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MEASURE = os.path.join(HERE, "..", "scripts", "measure.py")


def run(text, flags, source=None):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
        f.write(text)
        path = f.name
    cmd = [sys.executable, MEASURE, path, "--json-only"] + list(flags)
    if source is not None:
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as s:
            s.write(source)
        cmd += ["--source", s.name]
    elif "--author-draft" in flags:
        cmd = [c for c in cmd if c != "--author-draft"]
    out = subprocess.run(cmd, capture_output=True, text=True)
    rep = json.loads(out.stdout)
    fails = sorted(k for k, v in rep["metrics"].items() if not v["pass"])
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--control", help="folder of no-skill outputs named <case id>.md")
    args = ap.parse_args()
    data = json.load(open(os.path.join(HERE, "cases.json")))
    bad = 0
    for c in data["cases"]:
        src = c.get("source", c["input"])
        in_fails = run(c["input"], c["flags"], src)
        ref_fails = run(c["reference"], c["flags"], src)
        missing = [m for m in c["expect_fail"] if m not in in_fails]
        ok = not missing and not ref_fails
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'} {c['id']}: input fails {in_fails}; reference fails {ref_fails or 'none'}"
              + (f"; expected but missing {missing}" if missing else ""))
        if args.control:
            p = os.path.join(args.control, c["id"] + ".md")
            if os.path.exists(p):
                print(f"     control (no skill) fails {run(open(p).read(), c['flags'], src) or 'none'}")
    for h in data["human_controls"]:
        fails = run(h["text"], h["flags"])
        bad += bool(fails)
        print(f"{'PASS' if not fails else 'FAIL'} {h['id']} (human text must pass): fails {fails or 'none'}")
    print("\nALL EVALS PASS" if not bad else f"\n{bad} EVAL(S) FAILED")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
