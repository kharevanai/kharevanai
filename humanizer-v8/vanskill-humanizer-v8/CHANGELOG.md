# Changelog

## 8.1.0 (2026-12-05), audit fixes

- Rule 4 scope: in Van voice, short lines with a fact, decision or question
  stay; only drama lines go. Fixes the clash with the voiceprint.
- phrase_tells tightened: plain "this matters" and "without losing" no longer
  count ("migrated without losing any rows" is a fact). Added "think of it
  as", "a X more than a Y", "less a X than a Y", corrective framing with
  ", not", and chatbot openers and closers.
- Citations checked by hand on 2026-12-05: Graphite "AI Tells", arXiv
  2610.29162, Wikipedia Signs of AI writing (raw), SlopBench arXiv
  2609.33905. Figures corrected (steady and measured are Claude Opus 5, not
  GPT-6). Removed two claims no source backed (Claude superlatives, "adds
  another layer").
- Bug fixes in measure.py: the contrast regex from v7 never matched "It's Y"
  (it wanted "It 's"), so "It's not X. It's Y." slipped through; comma form
  added. sentence_mean is report only under 40 words. Removing utm tags no
  longer fails fact_survival.
- New `author_words_dropped` report with `--author-draft`.
- New evals/: 5 cases, 3 human texts that must pass, and a no skill control
  (plain "make this sound less like AI" edit by a fresh model). Result: all
  pass; the control still fails 3 of 5 (contrast in soft form, chatbot
  opener, unfilled placeholder, slop words) and changed Van's own "delve".


## 8.0.0 (2026-12-05)

Built on v7.0.0. Research from four places: the web, Van's Notion, Van's
skills, and GitHub.

### Van's five rules (from his saved editing prompt)
- Rules 1 to 5 now sit at the top of Layer 1 in SKILL.md and stay on in every mode.
- slop-words.txt adds genuinely, quietly, elevate, unlock (and their forms).
- "Unless I used them first": `measure.py --source <draft> --author-draft`
  exempts slop words Van's own draft already uses. An AI draft exempts nothing.
- Contrast formula: measure.py now allows one per piece (was zero).
- Pattern 24 and 25 quote the screenshot examples.

### Edit discipline (new section in pattern-catalogs.md)
- Change only what needs changing; every edit answers a finding.
- Portability test: a sentence that fits any product is filler.
- Never inject list: no invented experience, stakes, opinions, choppy fragments.
- Informal text needs two unrelated tells before any edit.
- Sources: avoid-ai-writing v3.41, blader/humanizer 4.0, petergyang/no-ai-slop.

### New patterns 33 to 49
- 33 mannered prose (Anthropic, Prompting Claude Fable 5.1)
- 34 colon reveals, 35 talking about its own lines, 36 negative listing,
  37 false concession, 38 tradeoff free promises, 39 speculative gap filling,
  40 false agency and animate objects, 41 mechanical leftovers,
  42 lifted source wording (Anthropic Fable 5.1), 43 help offers,
  44 corrective framing, 45 "matters" flagging, 46 stacked nouns,
  47 euphemistic smoothing, 48 stiff synonyms, 49 over stressed records.
- Sources: Wikipedia Signs of AI writing (fetched 2026-12), Graphite AI tells
  study (Sept 2026), Clark, Martin and Mahowald arXiv 2610.29162,
  avoid-ai-writing, no-ai-slop, talk-normal, blader Unreleased.
- New "Structure tests" section (swap test, each paragraph adds something).

### Demoted
- 10 synonym cycling and 11 false ranges are now *weak alone*. blader 3.0
  dropped both because Wikipedia lists them as human habits too.
- Word list era note: delve and tapestry are near the human rate in current
  models, so on current Claude text, mannered prose and staging matter more.

### Watchlist
- New clusters: avoid-ai-writing tier 2 (density), empty adverbs, Claude 5
  era, GPT-6 era, temporal filler.
- slop-words.txt adds underscored, showcase, bolstered, garner, orchestrate,
  dependable, unprecedented, revolutionary, invaluable.

### measure.py
- New `mechanical_leftovers` check (citeturn, oaicite, utm_source=chatgpt,
  [Your Name], 2025-XX-XX). Any hit fails.
- New `phrase_tells` check ("this matters", corrective framing, "without
  sacrificing", "in today's rapidly evolving"). One allowed.
- New `--author-draft` flag. `contrast_patterns` allows one.

### From Anthropic's own docs (Van's Skill Guidelines Archive in Notion)
- Fable 5.2 follows writing style rules closely, and hard caps make prose
  choppy. So the dash fix no longer defaults to a period: an all period
  rhythm is now the tell.
- Fable 5.1 writing has "few stock phrases"; its tell is mannered prose and
  density. Added 33 and 42 for that.
- Do not ask the model to write out its reasoning (reasoning_extraction
  refusals). The Layer 1 audit is now a short list of findings.
- Skill best practices unchanged (SKILL.md under 500 lines, description
  under 1,024 characters). v8 SKILL.md: 229 lines, description 554.

### Not changed
- Detector verdict table, hard refusals, Layer 3, IGI mode, Van voiceprint.
