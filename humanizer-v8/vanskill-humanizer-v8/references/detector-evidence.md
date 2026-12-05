# Detector evidence

Load only when setting expectations for a strong grader, or when Van asks why. SKILL.md carries the one table that matters.

## What this beats and what it cannot

Evidence base refreshed 2026-08-21. Every figure below carries its source and
its conditions. Vendor self-reported figures are labeled as such.

**The honest one-line version:** no published evidence, vendor or independent,
shows any prompt-only humanization method reliably evading a trained
humanizer-augmented classifier. This skill is prompt-only. Plan accordingly.

### Cannot beat, and this is now measured directly

Pangram 4 shipped 2026-07-29 (arXiv 2607.27183), superseding Pangram 3.3.
Vendor self-reported: AUROC 0.9916, FPR 0.0041 percent, FNR 0.3396 percent,
down from Pangram 3's 1.99 percent.

A prompt-only humanizer instruction set (BLADER, a public 35-pattern rewrite
prompt, the same method class as this skill) was tested against Pangram 4 and
evaded it **0.430 percent of the time**, 44 of 10,223 samples. Per generator:
GPT-5.5 0.499 percent, Opus 4.8 0.410 percent, Sonnet 4.6 0.382 percent.
Vendor self-reported.

Read that number before promising anything. Roughly 4 in 1000.

### Beats, but take no credit for it

Statistical detectors (Binoculars, Fast-DetectGPT, ZeroGPT, GLTR-style
perplexity scorers) do fail on this skill's output. They also fail on
un-humanized 2026-generator prose, so the humanization is not what beat them.

On academic paper reviews: Fast-DetectGPT AUC 42.4 (2.7 percent recall),
Binoculars AUC 49.1 (1.8 percent recall). AUC below 50 means the detector ranks
2026 machine text as MORE human-like than genuine human text. HC3 and Radar
scored 0.0 percent recall. Source: GPTZero, arXiv 2602.13042.

Never cite "we beat Binoculars" as evidence this skill works. That detector was
already broken.

### No evidence either way

Originality Turbo 3.0.2, Copyleaks, Winston, Sapling, Turnitin: **no published
2026 evaluation of prompt-only humanization against any of them.** State "no
published evidence found" and stop there.

Also unverified: any Pangram 4 evaluation by an independent third party. Every
Pangram figure above is the vendor grading its own work.

### The one real weak spot, and it is vendor-disclosed

Pangram 4 self-reports **73.0 percent accuracy on AI-EDITED text**, meaning a
human draft polished by an LLM, versus its 0.3396 percent FNR headline on fully
generated text. The same paper discloses that substantial AI rewrites are
labeled fully Human 41 percent of the time and mixed editing prompts are
misclassified 28 percent of the time.

That hybrid regime is where an author using this skill on their own draft
actually sits. Two things follow, and both matter:

1. The headline FPR and FNR figures do not describe that case.
2. This is a disclosed limitation of a detector, not a technique. It is not
   something to aim for, engineer toward, or rely on. Report it when setting
   expectations and leave it there.

### Methods that do defeat trained classifiers, none available here

HIP reaches 100 percent Pangram human-probability after 10 rounds, but needs
LoRA fine-tuning (rank 128, lr 5e-5) and degrades semantic fidelity to 88 to 99
percent. MASH reaches 92 percent attack success but needs BART-base
initialization, style-injection SFT, Direct Preference Optimization against the
detector's own confidence score, and about 7.5 GPU-hours per domain.
Detector-guided adversarial paraphrasing (Cheng et al., arXiv 2506.07001)
reaches 87.88 percent T@1%F reduction but calls the detector inside the
per-token decoding loop, and was tested only on open-source detectors.

Every one of them needs either fine-tuning or a detector in the loop. A
prompt-only skill has neither. Do not imply otherwise.

### Prompt-only paraphrasing can make it worse

In Cheng et al.'s own baseline, plain non-adversarial paraphrasing INCREASED
true positive rate at 1 percent FPR by 8.57 percent on RADAR and 15.03 percent
on Fast-DetectGPT. In the HIP paper, the prompt-only baseline never achieved a
meaningful trade-off against GPTZero or Pangram.

Rewriting is not automatically safer. See the anti-trap guard in SKILL.md.

### False positives, and why this matters for academic work

No 2026 primary source reports a non-native-English-speaker FPR breakdown for
any current detector. GPTZero's own paper never mentions non-native or ESL
writers.

Nearest available proxies: Pangram 4's Urdu FNR is 5.3169 percent versus
English 0.3396 percent. DAMAGE's default-threshold FPR on human academic text
is 3.40 to 3.47 percent, not the sub-1 percent vendors headline, and four of its
seven academic corpora are English-language-learner writing.

For a non-native speaker submitting academic prose, the real-world false accusation
risk is materially higher than any vendor headline number suggests.

### Citation status of what this skill used to claim

| Old citation | Status |
|---|---|
| arXiv 2501.15654, Pangram 96.7 percent TPR on o1-Pro | SUPERSEDED, use Pangram 4 arXiv 2607.27183 |
| Pangram 3.3 release notes | SUPERSEDED, Pangram 4 shipped 2026-07-29 |
| Cheng et al. arXiv 2506.07001 | CURRENT, but bounds open-source detectors only, never commercial ones |
| Pangram DAMAGE arXiv 2501.03437 | CURRENT for Jan 2025 conditions, vendor-reported, note the 3.4 percent academic FPR |
| DIPPER retrieval defense | CURRENT as a concept, but now only a weak baseline in 2026 work. Citing it as a live threat overstates it |
| "beats Binoculars and Fast-DetectGPT" | TRUE but wrongly attributed, those detectors fail without humanization |
| "cannot beat Pangram with prompt-only" | CONFIRMED AND STRENGTHENED, 0.430 percent evasion |
| "cannot beat Originality Turbo 3.0.2" | UNSOURCED, no published evidence found |

### Benchmark honestly

Validate against Pangram or Originality, never ZeroGPT. Passing ZeroGPT in 2026
proves nothing, it fails on un-humanized text.

**Context that matters:** Qwoted runs Pangram with a three-strike suspension
policy. For Qwoted content: short pitches, first-hand specifics, never submit
unreviewed output.

**Academic work:** publishers including IGI Global require AI tool use to be
declared in an author disclosure statement. This skill improves prose. It does
not remove a disclosure obligation, and nothing in this file should be read as
a way to avoid one.

### Sampling changes fool detectors (RAID)

RAID (ACL 2024; 6M+ generations, 11 generators, 8 domains, 11 attacks, 12 detectors): detectors are easily fooled by sampling changes. A repetition penalty cut accuracy by up to 32 points. That is a decoding setting, not available through the Claude API, so it is not a technique for this skill. Source: Project 60 humanizer-v6-upgrade-research-2026-10-10.md.

## Reference

- Wikipedia:Signs of AI writing, WikiProject AI Cleanup (Layer 1 patterns)
- AI text detectors due-diligence research doc (Layer 2 targets, Layer 3
  method): `DEEP Research/articles/ai-text-detectors-evasion-due-diligence-2025-2026.md`
- **Why surface edits do not work** (plain-English explainer of how
  perplexity, burstiness, and classifier detection actually score text, and
  why dash removal or synonym swapping leaves the distribution flat. This is
  the core justification for Layer 2 existing at all):
  `DEEP Research/research-docs/C - AI Research and Science/2 - AI Text Detection Voice/2 - AI Text Detection Voice.md`
- **Pangram 4**, arXiv 2607.27183, 2026-07-29. Current detector generation.
  Carries the 0.430 percent prompt-only evasion result and the 73.0 percent
  AI-edited accuracy disclosure. Vendor self-reported.
- **GPTZero**, arXiv 2602.13042. Shows Binoculars and Fast-DetectGPT scoring
  below chance on 2026-generator academic prose without any humanization.
- Cheng et al., arXiv 2506.07001 (adversarial paraphrasing). Open-source
  detectors only. Do not cite as evidence about commercial detectors.
- Hans et al., ICML 2024, arXiv 2401.12070 (Binoculars)
- Pangram DAMAGE, arXiv 2501.03437. Still valid for its Jan 2025 conditions.
  Vendor-reported, 5 percent FPR threshold, 3.4 percent FPR on human academic text.
- Krishna et al., DIPPER + retrieval defense: openreview.net/forum?id=WbFhFvjjKj
  Now a weak baseline in 2026 work. Do not cite as a live threat.
- Full 2026-08-21 research report, with per-claim verdicts and the untested
  pairing map: `Project 60 - Karpathy's Repos/ai-detection-humanizer-update-2026-08-21.md`

Superseded, do not cite: arXiv 2501.15654 (Pangram 96.7 percent on o1-Pro) and
the Pangram 3.3 release notes. Both replaced by Pangram 4.

Not cited on purpose: PADBen (arXiv 2511.00416). Failed verification in the
2026-07-26 pass, and the 2026-08-21 pass confirmed it tested no commercial
detector and used sentence-level units only, so it says nothing about long-form
academic prose.

Key insight: LLMs trend toward the statistically likely choice. Surface
edits change words. Distributions stay flat. Layer 2 forces the
distribution to move. Layer 3 verifies against a real adversary.

## Independent study: detectors and humanizers on research abstracts (2026-08-20)

Karr, Khvatskii, Hua and Chawla, "Why AI Detection Fails for Academic Integrity",
University of Notre Dame, arXiv 2608.11256v2, 20 Aug 2026. Read in full on 2026-10-11.

- Corpus: 642 published English research abstracts, four domains, 2013 to 2015 vs 2023 to 2025.
- "After Undetectable AI humanization, evasion is near-total: fewer than 4% of AI-labeled rewrites remain flagged"
- Lightly AI refined human abstracts, Pangram flag rate: 64.4 percent for 2013 to 2015 and 80.1 percent for 2023 to 2025.
- The authors call this "an integrity catch-22": high flags on assisted writing alongside near-total misses after humanization.
- Limits: one humanizer, abstracts only, one study. Treat as contested evidence, not settled.
- What it changes for Van: his own drafts lightly polished by AI are the text most likely to be flagged.
