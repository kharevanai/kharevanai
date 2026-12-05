#!/usr/bin/env python3
"""Deterministic text statistics for humanizer v8 Layer 2 (quality pass).

Stdlib only. Reads a text/markdown file (or stdin), strips markdown
structure, measures the prose against numeric targets, and prints a
JSON pass/fail report.

Format modes (--mode email|article|igi|auto):
  email   - relaxed targets for short outreach emails with bullet lists
  article - original v4 targets for long-form prose
  igi     - article targets, but measures body sections only
             (skips abstract, KEY TERMS, REFERENCES)
  auto    - detect mode from content (default):
              < 400 words AND bullet-line ratio > 0.15 -> email
              contains KEY TERMS heading -> igi
              otherwise -> article

--van adds Van voice checks on top of any mode: sentence mean 6 to 14,
no sentence over 25 words, burstiness off, zero slop words. Baseline from
617 of Van's own chat messages (2026-10-10): median sentence 5 words,
p90 14, zero dashes.

Usage:
    python3 measure.py draft.md
    python3 measure.py draft.md --mode email --van
    cat draft.md | python3 measure.py --mode article
    python3 measure.py draft.md --json-only   (suppress human summary)

Exit code 0 if all hard metrics pass, 1 otherwise.
"""

import argparse
import json
import os
import re
import statistics
import sys

# article/igi targets (original v4)
ARTICLE_SENTENCE_MEAN_RANGE = (17.0, 20.0)
ARTICLE_SHORT_MAX = 8    # sentence has < 8 words to count as "short"
ARTICLE_LONG_MIN = 35    # sentence has > 35 words to count as "long"

# email targets (relaxed for bullet-heavy short emails)
EMAIL_SENTENCE_MEAN_RANGE = (10.0, 18.0)
EMAIL_SHORT_MAX = 6
EMAIL_LONG_MIN = 25

BURSTINESS_MIN_PARA_SENTENCES = 3
TRANSITIONS_PER_1000_WORDS = 1.0
MAX_CONSECUTIVE_SAME_OPENING = 2
MTLD_TTR_THRESHOLD = 0.72
MTLD_REPORT_FLOOR = 60.0

DISCOURSE_MARKERS = [
    "moreover", "furthermore", "in addition", "additionally", "overall",
    "in summary", "in conclusion", "notably", "importantly",
    "it is important to note", "it is worth noting", "consequently",
    "thus", "hence", "therefore",
]

# Van voice targets (--van). Raw chat median sentence is 5 words, p90 14;
# cleaned prose merges some fragments, so the band sits a little higher.
VAN_SENTENCE_MEAN_RANGE = (6.0, 14.0)
VAN_SENTENCE_MAX = 25
SLOP_WORDS_PER_1000 = 2.0
# v8: Van's rule "use the contrast formula once at most in the whole piece".
CONTRAST_ALLOWED = 1
SHORT_TEXT_WORDS = 40

_SLOP_FILE = os.path.join(os.path.dirname(__file__), "..", "references", "slop-words.txt")
with open(_SLOP_FILE, encoding="utf-8") as _f:
    SLOP_WORDS = {l.split("#")[0].strip() for l in _f if l.split("#")[0].strip()}

# "Not X but Y" contrast family. First regex is v6's. The rest are ported
# from sam-paech/slop-score js/regexes-stage1.js (EQ-Bench, commit 2025-11-22)
# and catch the cross-sentence form ("It's not X. It's Y.") v6 missed.
# v8 fix: v7 required a space in "It 's", so "It's Y" never matched, and the
# comma form ("It's not X, it's Y") was not covered.
_PRON = r"(?:it|they|this|that)"
_BE = r"(?:is|are|was|were)"
_BE_NEG = r"(?:is\s+not|are\s+not|was\s+not|were\s+not|isn't|aren't|wasn't|weren't)"
_START = r"(?:^|(?<=[.?!]\s))\s*[\"'\u201c]?"
_REPORTER = r"(?![^.?!]{0,80}\b(?:knew|know|thought|think|said|says|told|heard|learned)\b[^.?!]{0,40}?\bthat\b)"
CONTRAST = [re.compile(p, re.IGNORECASE | re.MULTILINE) for p in (
    r"\bnot\s+(?:just|only|merely|simply)\b.{1,80}?\b(?:but|it'?s|it\s+is)\b",
    r"\b(?:" + _BE_NEG + r"|not(?!\s+(?:that|only)\b))\s+(?:(?!\bbut\b|[.?!]).){1,100}?[,;:]\s*but\s+"
    r"(?!when\b|while\b|which\b|who\b|where\b|if\b|that\b|as\b|because\b|although\b|though\b|until\b|unless\b|"
    r"here\b|there\b|then\b|my\b|we\b|i\b|you\b|he\b|she\b|they\b|it\s+seems\b|it\s+looks?\b|anything\b)",
    _START + r"(?:" + _PRON + r"\s+" + _BE + r"\s+not|" + _PRON + r"\s+" + _BE + r"n't|(?:it's|they're|that's)\s+not)\b"
    r"[^.?!,]{0,160}[.;:?!,]\s*[\"'\u201d]?" + _PRON + r"(?:\s+" + _BE + r"|'s|'re|\u2019s|\u2019re)\b(?!\s+not\b)",
    _START + r"[^.?!]{0,160}\bno\s+longer\b[^.;:?!]{0,160}[.;:?!]\s*" + _PRON + r"\s+" + _BE + r"\b(?!\s+not\b)",
    _START + r"[^.?!]*?\b(?:do|does|did)n't\b\s+(?:(?:\w+\s+){0,2})([a-z]{3,})\b[^.?!]*[.?!]\s*" + _PRON + r"\s+\1(?:ed|es|s|ing)?\b",
    _START + r"(?!he\b|she\b|i\b|you\b|we\b)" + _REPORTER + r"[^.?!]{0,160}?\b" + _BE_NEG + r"\b[^.?!]{0,160}[.;:?!]\s*[\"']?it(?:'s|\s+" + _BE + r")\b",
)]

# v8: mechanical leftovers (pattern 41). One sighting fails.
MECHANICAL = re.compile(
    r"citeturn\d|oaicite|\u3010\d+\u2020|utm_source=(?:chatgpt|openai|perplexity|claude)"
    r"|\[(?:Your Name|Name|Company|Company Name|Date|Insert[^\]]*)\]|\b20\d\d-XX-XX\b",
    re.IGNORECASE)
# v8: 2026 phrase tells (patterns 44, 45). Graphite "AI Tells": "matters
# because" 357x (GPT-6) and 132x (Claude Opus 5), "less like a _ and more like"
# 105x. Wikipedia logs corrective framing from mid 2026. Tradeoff phrases
# ("without losing") are left to human judgment: too often concrete facts.
# Also chatbot openers and closers (pattern 18) and soft contrast forms that the
# no skill control eval slipped past ("a movement more than a class").
PHRASE_TELLS = [re.compile(p, re.IGNORECASE) for p in (
    r"\bmatters (?:because|more than)\b",
    r"\b(?:distinction|difference|nuance) matters\b",
    r"\bshould be (?:treated|understood|read|seen|viewed|distinguished)\b[^.?!]{0,120}?(?:\brather than\b|\bfrom\b|,\s*not\b)",
    r"\bthink of (?:it|this|them) as\b",
    r"\b(?:a|an) \w+ more than (?:a|an) \w+",
    r"\bless (?:a|an) \w+ than (?:a|an)\b",
    r"\bmore than (?:a|an|just a|just an) (?:typical|simple|mere|ordinary)\b",
    r"\bI hope (?:this|you're|you are)\b[^.?!]{0,30}\bwell\b",
    r"\bI (?:just )?wanted to (?:reach out|touch base|follow up)\b",
    r"\blet me know if you(?:'d| would) like\b",
    r"\bless like (?:a|an)\b[^.?!]{1,60}?\band more like\b",
    r"\bin today's (?:rapidly |ever[- ])?(?:evolving|changing|fast-paced)\b",
)]
PHRASE_TELLS_ALLOWED = 1  # one slip per piece, matching the contrast cap

DASH_AS_PUNCT = re.compile(r"—|–|(?<=\w)\s+-\s+(?=\w)")

STOPWORDS = set("""
a an the and or but if then else for nor so yet of in on at to from by
with about as into through during before after above below up down out
off over under again further once here there all any both each few more
most other some such no not only own same than too very can will just
should now is are was were be been being have has had do does did this
that these those it its i you he she we they them his her their what
which who whom it's that's there's what's here's let's i'm you're we're
they're don't doesn't didn't isn't aren't wasn't can't won't
""".split())


def detect_mode(raw_text):
    """Auto-detect format mode from raw text content."""
    if re.search(r"^##\s+KEY TERMS", raw_text, re.MULTILINE | re.IGNORECASE):
        return "igi"
    lines = raw_text.splitlines()
    total_lines = len([l for l in lines if l.strip()])
    bullet_lines = len([l for l in lines if re.match(r"^\s*[-*+]\s+", l)])
    word_count = len(re.findall(r"[A-Za-z0-9']+", raw_text))
    bullet_ratio = bullet_lines / total_lines if total_lines > 0 else 0
    if word_count < 400 and bullet_ratio > 0.15:
        return "email"
    return "article"


def strip_igi_excluded_sections(text):
    """For IGI mode: remove abstract, KEY TERMS, and REFERENCES from measurement."""
    # Remove content between ## ABSTRACT and next heading
    text = re.sub(r"^##\s+ABSTRACT.*?(?=^##|\Z)", "", text,
                  flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    # Remove KEY TERMS section to end of doc or next heading
    text = re.sub(r"^##\s+KEY TERMS.*?(?=^##|\Z)", "", text,
                  flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    # Remove REFERENCES section
    text = re.sub(r"^##\s+REFERENCES.*?\Z", "", text,
                  flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    return text


def strip_markdown(text):
    """Remove markdown structure so only prose is measured."""
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.DOTALL)  # frontmatter
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)          # code blocks
    text = re.sub(r"`[^`]*`", "", text)                             # inline code
    text = re.sub(r"^#{1,6}\s.*$", "", text, flags=re.MULTILINE)    # headings
    text = re.sub(r"^\s*\|.*\|\s*$", "", text, flags=re.MULTILINE)  # tables
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)                # images
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)            # links
    text = re.sub(r"^\s*[-*+]\s+", "", text, flags=re.MULTILINE)    # bullets
    text = re.sub(r"^\s*\d+\.\s+", "", text, flags=re.MULTILINE)    # numbered
    text = re.sub(r"[*_]{1,3}([^*_]+)[*_]{1,3}", r"\1", text)       # bold/italic
    # Strip HTML tags (for email bodies passed as raw HTML)
    text = re.sub(r"<[^>]+>", " ", text)
    return text


def split_paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def split_sentences(paragraph):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"'])", paragraph.replace("\n", " "))
    return [s.strip() for s in parts if s.strip() and len(s.split()) > 0]


def words_of(sentence):
    return re.findall(r"[A-Za-z0-9']+", sentence)


def head_noun(sentence):
    for w in words_of(sentence):
        lw = w.lower()
        if lw not in STOPWORDS and len(lw) > 3:
            return lw
    return None


def opening_pattern(sentence):
    ws = [w.lower() for w in words_of(sentence)]
    return " ".join(ws[:2]) if len(ws) >= 2 else (ws[0] if ws else "")


def mtld(tokens, threshold=MTLD_TTR_THRESHOLD):
    """Measure of Textual Lexical Diversity (McCarthy & Jarvis 2010)."""
    def _pass(seq):
        factors, types, count = 0.0, set(), 0
        for tok in seq:
            count += 1
            types.add(tok)
            if len(types) / count <= threshold:
                factors += 1.0
                types, count = set(), 0
        if count > 0:
            ttr = len(types) / count
            if ttr < 1.0:
                factors += (1.0 - ttr) / (1.0 - threshold)
        return len(seq) / factors if factors > 0 else float(len(seq))

    if len(tokens) < 50:
        return None
    return (_pass(tokens) + _pass(list(reversed(tokens)))) / 2.0


def measure(text, mode="auto", van=False, author_text=None):
    raw_text = text

    if mode == "auto":
        mode = detect_mode(raw_text)

    if mode == "igi":
        text = strip_igi_excluded_sections(text)

    # Pick targets by mode
    if mode == "email":
        mean_range = EMAIL_SENTENCE_MEAN_RANGE
        short_max = EMAIL_SHORT_MAX
        long_min = EMAIL_LONG_MIN
    else:
        mean_range = ARTICLE_SENTENCE_MEAN_RANGE
        short_max = ARTICLE_SHORT_MAX
        long_min = ARTICLE_LONG_MIN
    if van:
        mean_range = VAN_SENTENCE_MEAN_RANGE

    prose = strip_markdown(text)
    paragraphs = split_paragraphs(prose)
    all_sentences = []
    para_sentences = []
    for p in paragraphs:
        ss = split_sentences(p)
        para_sentences.append(ss)
        all_sentences.extend(ss)

    tokens = [w.lower() for s in all_sentences for w in words_of(s)]
    total_words = len(tokens)
    lengths = [len(words_of(s)) for s in all_sentences]

    report = {
        "mode": mode,
        "van": van,
        "total_words": total_words,
        "total_sentences": len(all_sentences),
        "total_paragraphs": len(paragraphs),
        "metrics": {},
    }

    if not all_sentences:
        report["error"] = "no prose found after markdown stripping"
        return report, False

    # 1. Sentence length mean
    mean_len = statistics.mean(lengths)
    report["metrics"]["sentence_mean"] = {
        "value": round(mean_len, 1),
        "target": list(mean_range),
        "pass": mean_range[0] <= mean_len <= mean_range[1],
    }
    # v8: a mean over a handful of sentences says nothing ("Done. Sent it to
    # Mike." is Van's real voice). Under SHORT_TEXT_WORDS, report only.
    if total_words < SHORT_TEXT_WORDS:
        report["metrics"]["sentence_mean"]["report_only"] = "short text"
        report["metrics"]["sentence_mean"]["pass"] = True

    # 2. Burstiness
    # Email mode: bullet-heavy emails structurally cannot have 26+ word sentences
    # without fabricating content. Make burstiness report-only in email mode.
    # Van mode: short clipped rhythm IS the voice, so burstiness is report-only.
    burstiness_hard = (mode != "email" and not van)
    failing_paras = []
    eligible = 0
    for i, ss in enumerate(para_sentences):
        if len(ss) < BURSTINESS_MIN_PARA_SENTENCES:
            continue
        eligible += 1
        ls = [len(words_of(s)) for s in ss]
        has_short = any(l < short_max for l in ls)
        has_long = any(l > long_min for l in ls)
        if not (has_short and has_long):
            failing_paras.append({
                "paragraph": i + 1,
                "sentence_lengths": ls,
                "needs_short": not has_short,
                "needs_long": not has_long,
            })
    stdev = round(statistics.stdev(lengths), 1) if len(lengths) > 1 else 0.0
    report["metrics"]["burstiness"] = {
        "sentence_length_stdev": stdev,
        "eligible_paragraphs": eligible,
        "failing_paragraphs": failing_paras,
        "report_only": not burstiness_hard,
        "pass": True if not burstiness_hard else len(failing_paras) == 0,
    }

    # 3. Transition density
    lower_prose = " ".join(s.lower() for s in all_sentences)
    found = []
    for marker in DISCOURSE_MARKERS:
        for _ in re.finditer(r"\b" + re.escape(marker) + r"\b", lower_prose):
            found.append(marker)
    density = (len(found) / total_words * 1000.0) if total_words else 0.0
    allowed = max(1, int(total_words / 1000.0 * TRANSITIONS_PER_1000_WORDS))
    report["metrics"]["transition_density"] = {
        "count": len(found),
        "found": found,
        "allowed": allowed,
        "per_1000_words": round(density, 2),
        "pass": len(found) <= allowed,
    }

    # 4. "Not X but Y" contrast family (union of all regexes, one hit per span)
    spans = []
    for rx in CONTRAST:
        for m in rx.finditer(prose):
            if not any(a < m.end() and m.start() < b for a, b in spans):
                spans.append((m.start(), m.end()))
    np_hits = [prose[a:b].replace("\n", " ")[:80] for a, b in sorted(spans)]
    report["metrics"]["contrast_patterns"] = {
        "count": len(np_hits), "examples": np_hits[:5],
        "allowed": CONTRAST_ALLOWED,
        "pass": len(np_hits) <= CONTRAST_ALLOWED,
    }

    # 4b. Slop words (references/slop-words.txt). --van: zero allowed.
    # v8: a watched word the author already used in their own draft is theirs,
    # not slop. Only with --author-draft: an AI draft passed as --source exempts nothing.
    author_words = set(re.findall(r"[a-z']+", author_text.lower())) if author_text else set()
    slop_found = [t for t in tokens if t in SLOP_WORDS and t not in author_words]
    slop_allowed = 0 if van else max(1, int(total_words / 1000.0 * SLOP_WORDS_PER_1000))
    # v8: rule "keep my words wherever they already work". Report only: which
    # of the author's own watched words the rewrite dropped.
    if author_text:
        report["metrics"]["author_words_dropped"] = {
            "found": sorted({w for w in author_words if w in SLOP_WORDS} - set(tokens)),
            "report_only": True, "pass": True,
        }
    report["metrics"]["slop_words"] = {
        "count": len(slop_found), "found": sorted(set(slop_found)),
        "exempt_author_words": sorted({t for t in tokens if t in SLOP_WORDS and t in author_words}),
        "allowed": slop_allowed,
        "pass": len(slop_found) <= slop_allowed,
    }

    if van:
        too_long = [{"sentence": i + 1, "words": n} for i, n in enumerate(lengths) if n > VAN_SENTENCE_MAX]
        report["metrics"]["van_sentence_max"] = {
            "max": VAN_SENTENCE_MAX, "over": too_long[:5],
            "pass": not too_long,
        }

    # 5. Head-noun repetition within 2 sentences
    repeats = []
    heads = [head_noun(s) for s in all_sentences]
    for i in range(len(heads)):
        for j in (i + 1, i + 2):
            if j < len(heads) and heads[i] and heads[i] == heads[j]:
                repeats.append({"noun": heads[i], "sentences": [i + 1, j + 1]})
    report["metrics"]["head_noun_repeat"] = {
        "count": len(repeats), "examples": repeats[:5],
        "pass": len(repeats) == 0,
    }

    # 6. Syntactic opening repetition
    opening_fails = []
    run = 1
    for i in range(1, len(all_sentences)):
        if (opening_pattern(all_sentences[i]) == opening_pattern(all_sentences[i - 1])
                and opening_pattern(all_sentences[i])):
            run += 1
            if run > MAX_CONSECUTIVE_SAME_OPENING:
                opening_fails.append({
                    "opening": opening_pattern(all_sentences[i]),
                    "ending_at_sentence": i + 1,
                })
        else:
            run = 1
    report["metrics"]["opening_repeat"] = {
        "count": len(opening_fails), "examples": opening_fails[:5],
        "pass": len(opening_fails) == 0,
    }

    # 7. Dash count (zero tolerance, measured on raw text)
    # IGI mode: APA page ranges in REFERENCES use en dashes; skip that section only.
    dash_source = raw_text
    if mode == "igi":
        dash_source = re.sub(r"^##\s+REFERENCES.*?\Z", "", raw_text,
                             flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    dashes = DASH_AS_PUNCT.findall(dash_source)
    report["metrics"]["dash_count"] = {
        "count": len(dashes),
        "pass": len(dashes) == 0,
    }

    # 7b. Mechanical leftovers (raw text) and 2026 phrase tells (prose)
    mech = MECHANICAL.findall(raw_text)
    report["metrics"]["mechanical_leftovers"] = {
        "count": len(mech), "found": sorted(set(mech))[:5], "pass": not mech,
    }
    tells = [m.group(0) for rx in PHRASE_TELLS for m in rx.finditer(prose)]
    tells += [m.group(0) for m in re.finditer(r"(?im)^#+\s*why\b[^\n]{1,60}\bmatters?\s*$", raw_text)]
    report["metrics"]["phrase_tells"] = {
        "count": len(tells), "examples": tells[:5],
        "allowed": PHRASE_TELLS_ALLOWED, "pass": len(tells) <= PHRASE_TELLS_ALLOWED,
    }

    # 8. MTLD (report-only)
    diversity = mtld(tokens)
    report["metrics"]["mtld"] = {
        "value": round(diversity, 1) if diversity else None,
        "floor_reference": MTLD_REPORT_FLOOR,
        "report_only": True,
        "pass": True,
    }

    # 9. Paragraph length variance (report-only)
    para_counts = [len(ss) for ss in para_sentences if ss]
    uniform = (len(para_counts) >= 3
               and max(para_counts) - min(para_counts) <= 1)
    report["metrics"]["paragraph_uniformity"] = {
        "sentence_counts": para_counts,
        "flagged_uniform": uniform,
        "report_only": True,
        "pass": True,
    }

    hard_pass = all(m["pass"] for m in report["metrics"].values())
    report["all_pass"] = hard_pass
    return report, hard_pass


# Fact survival (added 2026-10-11): every URL, email, @handle, code span and
# number in the source text must still be in the rewrite. Names are not checked,
# too fuzzy to match reliably. A missing fact means restore it, never drop it.
FACT_URL = re.compile(r"https?://[^\s)\]>\"']+")
FACT_EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
FACT_HANDLE = re.compile(r"(?<![\w.])@[A-Za-z0-9_]{2,}")
FACT_CODE = re.compile(r"`([^`]+)`")
FACT_NUMBER = re.compile(r"\$?\d[\d,]*(?:\.\d+)?%?")


UTM_PARAM = re.compile(r"([?&])utm_[a-z]+=[^&\s#]*&?", re.IGNORECASE)


def clean_url(url):
    """Drop utm_* tracking params: removing them (pattern 41) is not losing a fact."""
    url = UTM_PARAM.sub(lambda m: m.group(1), url)
    return url.rstrip("?&")


def extract_facts(text):
    facts = []
    rest = text
    for rx in (FACT_URL, FACT_EMAIL):
        for m in rx.findall(rest):
            facts.append(clean_url(m.rstrip(".,;:")) if m.startswith("http") else m.rstrip(".,;:"))
        rest = rx.sub(" ", rest)
    facts += FACT_HANDLE.findall(rest)
    facts += ["`" + c + "`" for c in FACT_CODE.findall(rest)]
    rest = FACT_CODE.sub(" ", rest)
    facts += [n.replace(",", "") for n in FACT_NUMBER.findall(rest)]
    seen, out = set(), []
    for f in facts:
        if f and f not in seen:
            seen.add(f)
            out.append(f)
    return out


def fact_survival(source, output):
    flat = output.replace(",", "")
    missing = []
    for f in extract_facts(source):
        probe = f.replace(",", "") if not f.startswith(("http", "`")) else f
        hay = output if f.startswith(("http", "`")) or "@" in f else flat
        if probe not in hay:
            missing.append(f)
    return {"checked": len(extract_facts(source)), "missing": missing, "pass": not missing}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?")
    ap.add_argument("--mode", default="auto", choices=["auto", "email", "article", "igi"])
    ap.add_argument("--van", action="store_true", help="add Van voice checks")
    ap.add_argument("--json-only", action="store_true")
    ap.add_argument("--source", help="original text; checks every URL, email, handle, code span and number survives")
    ap.add_argument("--author-draft", action="store_true",
                    help="the --source text was written by the user, not an AI: slop words it already uses are exempt")
    args = ap.parse_args()

    if args.file:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()

    source_text = None
    if args.source:
        with open(args.source, encoding="utf-8") as f:
            source_text = f.read()
    if args.author_draft and not source_text:
        ap.error("--author-draft needs --source")
    report, ok = measure(text, mode=args.mode, van=args.van,
                         author_text=source_text if args.author_draft else None)
    if args.source:
        report["metrics"]["fact_survival"] = fact_survival(source_text, text)
        ok = ok and report["metrics"]["fact_survival"]["pass"]
        report["all_pass"] = ok
    print(json.dumps(report, indent=2))
    if not args.json_only:
        fails = [k for k, v in report.get("metrics", {}).items() if not v["pass"]]
        print(
            f"\nMODE: {report['mode']}{' +van' if args.van else ''} | RESULT: "
            + ("ALL PASS" if ok else "FAIL -> " + ", ".join(fails)),
            file=sys.stderr,
        )
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
