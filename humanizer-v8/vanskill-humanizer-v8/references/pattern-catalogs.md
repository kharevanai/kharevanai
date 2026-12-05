# Pattern catalogs, the full rewrite rules

Loaded by `vanskill-humanizer-v8` during Layer 1. These are the concrete patterns to find and replace.

## Contents

- Edit discipline (read first)
- AI vocabulary watchlist
- Content patterns
- Language and grammar patterns
- Style patterns
- IGI Global mode exceptions
- Communication and hedging patterns
- Staging and wrong reader patterns
- Newer tells (2026)
- Structure tests
- When not to act
- Voice and personality

---

## Edit discipline (read first)

Source: Van's saved editing prompt (2026-12), avoid-ai-writing v3.41 minimal
edit rule, blader/humanizer 4.0.

- Change only what needs changing. Keep the writer's words wherever they
  already work. Every changed span must answer a pattern below. Text with no
  finding comes back unchanged.
- Every sentence should say something concrete. A sentence that would read
  the same about any other product, company or person is filler: cut it or
  make it specific (portability test, petergyang/no-ai-slop).
- A watched word the writer used first in their own draft stays. measure.py
  exempts it with `--source <draft> --author-draft`. An AI draft exempts nothing.
- Never inject: invented experience, stakes, opinions, contrarian takes,
  "performed candor", new dashes, or rows of choppy fragments. A rewrite that
  swaps slop for a choppy "humanizer voice" has failed too.
- Informal text (chat, rants, DMs): act only when two unrelated tells show up
  in it. Keep the writer's anger and jokes at full strength.

---

## AI vocabulary watchlist

Each cluster carries version metadata so stale tells can age out. Every
cluster gets reviewed on its `review` date; tell words fade as models change
(Kobak et al., Science Advances 2025).

- **Corpus proven words** `[status: active | added: 2026-10 | review: 2027-04]`
  The single word list lives in `slop-words.txt` (slop-score nonfiction subset,
  Liang et al. ICML 2024, v6 carry overs). measure.py counts them. Do not copy
  the list here, edit that file.

- **Significance inflation** `[status: active | added: 2025-01 | era-sensitive: yes | review: 2027-04]`
  stands/serves as, testament, vital/significant/crucial/pivotal/key role,
  underscores/highlights importance, reflects broader, evolving landscape,
  focal point, indelible mark, deeply rooted
- **Promotional** `[status: active | added: 2025-01 | era-sensitive: yes | review: 2027-04]`
  boasts, vibrant, rich (figurative), profound, showcasing, exemplifies,
  commitment to, nestled, in the heart of, groundbreaking, renowned,
  breathtaking, must-visit, stunning
- **Fake-depth participles** `[status: active | added: 2025-01 | era-sensitive: no | review: 2027-04]`
  highlighting/underscoring/emphasizing..., ensuring...,
  reflecting/symbolizing..., contributing to..., cultivating/fostering...,
  showcasing...
- **Copula avoidance** `[status: active | added: 2025-01 | era-sensitive: no | review: 2027-04]`
  serves as, stands as, marks, represents (instead of "is");
  boasts, features, offers (instead of "has")
- **Filler/hedging** `[status: active | added: 2025-01 | era-sensitive: no | review: 2027-04]`
  additionally, in order to, due to the fact that, at this point in time,
  has the ability to, it is important to note that, could potentially possibly
- **Chatbot artifacts** `[status: active | added: 2025-01 | era-sensitive: no | review: 2027-04]`
  I hope this helps, Of course!, Certainly!, You're absolutely right!,
  Would you like..., let me know, here is a...
- **Knowledge-cutoff tells** `[status: active | added: 2025-01 | era-sensitive: no | review: 2027-04]`
  as of [date], up to my last training update, while specific details are
  limited, based on available information
- **Discourse-marker crutches** `[status: active | added: 2026-06 | era-sensitive: no | review: 2027-04]`
  moreover, furthermore, in addition, overall, in summary, in conclusion,
  notably, importantly. Cap: one per 1,000 words (enforced by measure.py).

- **Avoid-ai-writing tier 2** `[status: active | added: 2026-12 | era-sensitive: yes | review: 2027-06]`
  harness, unleash, spearhead, underpin, myriad, plethora, catalyze,
  galvanize, cornerstone, poised, burgeoning, nascent, quintessential,
  overarching, realm, paradigm, embark, beacon, game-changer, actionable,
  impactful, learnings, synergy. Flag only when two or more share a
  paragraph. One alone is weak evidence.
- **Empty adverbs** `[status: active | added: 2026-12 | era-sensitive: no | review: 2027-06]`
  just, literally, honestly, simply, truly, inherently, quietly, genuinely.
  Cut when the sentence means the same without them.

- **Claude Opus 5 era** `[status: active | added: 2026-12 | era-sensitive: yes | review: 2027-06]`
  deliberate (26x human rate), measured (4.2x), steady (6x), "what comes
  next" (28x), "looking ahead" (33x), "rather than merely" (160x), "less
  like a X and more like" (105x), "matters because" (132x). Source:
  Graphite, "AI Tells" (graphite.io/five-percent/research/ai-tells, opened
  2026-12-05). Density check: two or more in a paragraph.
- **GPT-6 era** `[status: active | added: 2026-12 | era-sensitive: yes | review: 2027-06]`
  dependable (59x), practical (26x), meaningful (13x), "another dimension"
  (117x), "not simply" (157x), "matters because" (357x), "distinction
  matters" (never in human articles), "without requiring" (70x). Graphite.
  Wikipedia's mid 2026 list adds challenge, clearer, echoed, foster,
  leverage, multifaceted, prioritize, quietly, universally, with 8 to 20 word
  sentences. Only "dependable" is a hard fail in slop-words.txt; the rest are
  common human words, so flag them only in clusters.
- **Gemini 3.1 era** `[status: active | added: 2026-12 | era-sensitive: yes | review: 2027-06]`
  incredibly (18x), profound (25x), immense (22x), "ultimately this" (78x),
  "furthermore the" (43x). Graphite.
- **Temporal filler** `[status: active | added: 2026-12 | era-sensitive: no | review: 2027-06]`
  "In today's rapidly evolving landscape", "in an era where", "now more than
  ever". Delete.

Era note (2026-12): SlopBench (Roongta, Gaddipati and Huynh, arXiv
2609.33905, 18 models) puts the median model at or below the human rate for
"delve" and "tapestry", and Anthropic's Claude
Fable 5.1 prompting guide says its writing "has few stock phrases". A word
list alone now catches old drafts and other vendors' models best. On current
Claude text, look harder at mannered prose (33), staging (24 to 27, 34 to 36)
and density.

Aging policy: when a cluster stops appearing in fresh AI output for two
consecutive model generations, mark `status: aging`. Two more, mark
`deprecated`. Review on each version bump.

---

## Content patterns

**1. Significance inflation.** "represents broader trends", "marks
pivotal moments". Strip and state plainly.

**2. Notability inflation.** Listing media outlets without context.
Cut the list, cite one with substance.

**3. Superficial -ing analyses.** Participle phrases tacked on for fake
depth ("symbolizing X, reflecting Y"). Cut them.
Gate: a participle clause that adds verifiable fact ("running on port
8080") is content, not fake depth. Cut only clauses that assert
significance without evidence.

**4. Promotional language.** Tourism-brochure tone. Replace with facts.

**5. Vague attributions.** "Experts believe...", "researchers say...".
Name the source with date or cut.
Gate: "research suggests" followed by a citation is fine. Anonymous
authority is not.

**6. Formulaic challenges/future sections.** "Despite challenges, X
continues to thrive." Cut, replace with specific events.

---

## Language and grammar patterns

**7. Copula avoidance.** "serves as" → "is". "boasts" → "has".
"features" → "has".

**8. Not X but Y, every form.** Van's cap: once at most in the whole piece
(measure.py allows one). Also covers "less a X, more a Y" and "more than
just a X". "Not just X, it's Y", "It's not X. It's
Y.", "X isn't about A, but B", "no longer A. It is B", a clipped negative tail
("..., no guessing"). The negative half names something nobody claimed, so
the positive half sounds bigger. State the point directly. Keep a contrast
only when the negative half corrects a belief the reader actually holds.
(Enforced by measure.py `contrast_patterns`, regexes ported from EQ-Bench
slop-score.)

**9. Rule of three.** Forced groups of three: "innovation, inspiration,
insights". Use one or two.

**10. Synonym cycling.** *Weak alone.* blader 3.0 dropped it because
Wikipedia now lists it as a human habit too. "protagonist / main character / central figure"
for one person. Pick one and stick.

**11. False ranges.** *Weak alone,* same reason as 10. "From X to Y" where X and Y aren't on a real
scale. List the items instead.

---

## Style patterns

**12. Em dashes, en dashes, hyphens as dashes.** Van never uses them, and
they read as AI. Every instance becomes a comma, colon, or period.
measure.py fails on any.

Regular hyphens in compounds like "well-known" stay. Only ban dashes
used as sentence punctuation.

v8 note: dashes are fading as a tell. Wikipedia's mid 2026 entry says GPT-6
text shows "much more period and comma usage and shorter sentences around a
strict 8 to 20 word limit". So the new tell is the opposite of dashes.
So do not turn every dash into a period. Pick the fix that fits: a comma, a
colon, parentheses, or merge the two clauses into one longer sentence.

**13. Boldface overuse.** Remove unless the term would be misread without
emphasis, or the doc's own conventions bold that class of term (e.g.
glossary entries).

**14. Inline-header vertical lists.** Bullets starting
"**Header:** content". Convert to running prose.

**15. Title case in headings.** "Strategic Negotiations And Global
Partnerships" → "Strategic negotiations and global partnerships".

**16. Emojis in structured content.** Remove unless user asked.

**17. Curly quotation marks.** Replace with straight quotes.

---

## IGI Global mode exceptions

Apply BEFORE standard patterns when input is an IGI chapter (`.md` file
in `IGI-Global/`, or user says "this is an IGI chapter"):

**Skip Pattern 15.** IGI requires title case for all headings.

**Skip Pattern 17.** Pandoc handles typographic quotes on DOCX export.

**Skip Patterns 13 and 14 in the Key Terms section.** `**Term:**
definition` is the required IGI format. Leave everything under
`## KEY TERMS` untouched by patterns 13 and 14.

**Voice/personality IGI override.** IGI requires third-person throughout.
Do NOT introduce "I" or "we". Use "this chapter" or "the authors."

**Do not rewrite reference list entries.** Everything under `## REFERENCES`
is APA-formatted. Skip entirely.

**Layer 2 in IGI mode.** measure.py excludes abstract, KEY TERMS, and
REFERENCES before measuring.

---

## Communication and hedging patterns

**18. Chatbot artifacts.** "Here is an overview...", "I hope this
helps!". Delete. Start with content.

**19. Knowledge-cutoff disclaimers.** "While specific details are
limited...". Remove or replace with sourced info.

**20. Sycophantic tone.** "Great question!", "Excellent point!". Replace
with substance.

**21. Excessive hedging.** "could potentially possibly" → "may". One
hedge max.

**22. Filler phrases.**
- "In order to" → "To"
- "Due to the fact that" → "Because"
- "At this point in time" → "Now"
- "Has the ability to" → "Can"
- "It is important to note that" → (delete, state directly)

Gate: in legal or contract text where "in order to" is house style,
flag instead of auto-replacing.

**23. Generic positive conclusions.** "The future looks bright." Replace
with the actual next concrete event.

---

## Staging and wrong reader patterns

Source: blader/humanizer v3.1.0 SKILL.md (github.com/blader/humanizer, last
commit 2026-09-28), itself built on Wikipedia "Signs of AI writing". Patterns
24 to 27 justify an edit on one sighting. Patterns marked *weak alone* need
another tell in the same passage before you act.

**24. One line closers and dramatic fragments.** Van's rule: do not break
normal prose into short dramatic declarations like "Then everything
changed." or "Here's the thing." Keep paragraphs flowing. "That is the real win.",
"Let that sink in.", "Read that again.", a row of fragments ("No prior. No
nostalgia."), every. single. day. Cut a closer that repeats the paragraph.
Keep a short line only when it adds a new fact.
Van gate (rule 4 scope): Van writes short, and that is his voice, not a
tell. A short line that carries a fact, a decision or a question stays
("Done.", "Sent it to Mike.", "Want me to send it?"). Cut a short line only
when it exists to make the reader feel something ("Then everything
changed.", "Here's the thing.", "Wild."). "Keep paragraphs flowing" means
no fragments used as drama, not long sentences.

**25. Sayings that sound deep.** Cut any line that sounds deep but says
nothing, like "Unlock the transformational power of your authentic
journey." Delete it; do not improve the metaphor. "The real question is", "at its core",
"what really matters", "X is the language of Y", "X is not a tool but a
mirror". Replace with the specific claim.

**26. Staged run up.** "Let's dive in", "Here's the thing", "Here's what you
need to know", "Honestly?", "Real talk", "Let's be honest", "Without further
ado". Remove the run up, start at the point. "honestly" inside a normal
sentence is fine.

**27. Arguing with no one.** "To be clear", "I'm not saying", "Don't get me
wrong", "This isn't about", "A tempting approach would be", "You might
think... but". The text rejects an option nobody raised. Delete the defense,
keep the claim.

**28. Vague connection.** "associated with", "in connection with", "linked
to", "tied to". Name the real relationship from the source. If the source
does not say, leave it vague. Never invent the role. *Weak alone.*

**29. Heading repeated in the first sentence.** "## Performance" then
"Speed matters." Delete the restating line.

**30. Writing about the document.** "The table below compares", "this
section is organized by", "compiled from", "anything unconfirmed is flagged
rather than guessed", "was added to replace". Describe the subject, not the
page. Keep a caveat only if it changes what the reader does.

**31. Writing for the wrong reader.** A reply that rebuilds context the
reader already has: restates their problem, walks the diagnosis, proves the
plan, and puts the decision in the last line. Lead with the decision. Keep
one fact they lack and any link they need. Act only when you can see the
thread or the text is plainly a reply. This survives sentence level cleanup,
so check it at the paragraph level. (Matches Van's own rule: answer first.)

**32. Stacked qualifiers and hyphen pairs after the noun.** "to be fair, it's
also possible", "the report is high-quality". One hedge max; drop the hyphen
after the noun ("the report is high quality"). *Weak alone.*

---

## Newer tells (2026)

Sources: Anthropic "Prompting Claude Fable 5.1" (snapshot 2026-10-28 in Van's
Skill Guidelines Archive), conorbronsdon/avoid-ai-writing v3.41
references/patterns.md, petergyang/no-ai-slop, hexiecs/talk-normal 0.6.2,
blader/humanizer Unreleased.

**33. Mannered prose.** Metaphor and flourish in place of a direct statement:
"a dial worth turning" for "a parameter worth varying", "this point earns its
keep", "load-bearing assumption", moral adjectives on objects ("an honest
shape"). Anthropic names this the main style tell of Claude Fable 5.1. Say
the literal thing.

**34. Colon reveals and rhetorical setups.** "The best part: it learns.",
"Plot twist:", "Here's what nobody tells you", "The result?". Put the claim
in a normal sentence.

**35. Talking about its own lines.** "the hard part is", "the part worth
sharing", "That last part matters more than it sounds", "the line I keep
coming back to", "That last move is the contrarian one". Delete the label,
keep the content.

**36. Negative listing.** "Not X. Not Y. A Z." A pile of rejections before
the claim. State the claim.

**37. False concession.** "While X is impressive, Y remains a challenge."
Give the real tradeoff with a fact, or cut.

**38. Tradeoff free promises and novelty inflation.** "without sacrificing
quality", "without requiring", "without losing", "nobody talks about this".
Graphite: "without requiring" 70x and "without losing" 22x for GPT-6. Judge
by hand, the script does not count these: "migrated without losing any
rows" is a concrete fact and stays. Cut only when no number or proof follows.

**39. Speculative gap filling.** "is believed to have", "likely began",
"probably drew on". Keep only when the source hedges the same way. *Weak alone.*

**40. False agency and animate objects.** "the decision emerged", "the data
whispers a warning", "the policy wants". Clark, Martin and Mahowald, "Why is
AI-generated language so hard to understand?" (arXiv 2610.29162, Oct 2026)
found more inanimate subjects with animate verbs in all nine models tested. Name who did
it, or use a plain verb ("the data shows").

**41. Mechanical leftovers.** Chat citation markup (`citeturn0search0`,
`oaicite`, `【4†source】`), `utm_source=chatgpt.com` and similar referrer tags,
unfilled placeholders (`[Your Name]`, `2025-XX-XX`, `[Company]`).
measure.py fails on any. One sighting is enough.

**42. Lifted source wording.** A summary that copies source sentences
without quote marks (Anthropic: Claude Fable 5.1 does this more). Reword in
your own indirect speech, or quote and mark a short phrase.

**43. Help offers and summary announcers.** "If you want, I can also...",
"In plain terms,", "To sum up,". Same fix as 18: delete.

**44. Corrective framing.** The text tells the reader how to read a claim:
"should be treated as X rather than Y", "does not establish", "should be
distinguished from". Wikipedia's Signs of AI writing calls it "verging on
unheard-of" before mid 2026 (around the July GPT-5.6 release). State the fact: "Local tradition says the stone floats."

**45. "Matters" flagging.** "This matters because", "Why X matters", "The
distinction matters". Graphite measured "matters because" at 357x the human
rate for GPT-6 and 132x for Claude Opus 5; "distinction matters" never shows
up in its human articles. Drop the flag and keep the reason: "Latency compounds."
measure.py counts 44, 45, "less like a X and more like" and temporal filler
together as `phrase_tells`, one allowed. A plain "this matters" with no
"because" is not counted.

**46. Stacked nouns.** "model evaluation pipeline reliability concerns".
Unstack: "worries that the eval pipeline is unreliable". Reasoning tuned
models do this more (Clark et al.). *Weak alone.*

**47. Euphemistic smoothing.** "We encountered some challenges" for "the
migration failed twice". Say what happened.

**48. Stiff synonyms.** authored, utilized, passed away, commenced for
wrote, used, died, started. Humans also use plain forms AI avoids: "there
is", "very", "perhaps", "one of the best" (Wikipedia "Signs of human
writing"). Putting these back is safe.

**49. Over stressed records.** "Records identify him as", "His CV lists",
"maintains an active social media presence". State the fact directly. Extends
pattern 2.


---

## Structure tests

Run on anything longer than three paragraphs:
- Swap test: if two paragraphs can trade places with no harm, the piece has
  no argument. Order them by cause or by what the reader needs first.
- Each paragraph must add something the previous one did not. Cut repeats.
- Does the reader know what to do after reading? If not, say it in the first
  lines (31).

---

## When not to act

Source: blader/humanizer "When not to act". Leave a watched phrase alone
inside a quotation, a title, a proper name, or text that discusses the phrase.
Text written before November 30, 2022 is not AI written. Several tells
together are the signal; one tell alone is weak evidence.

Keep the details that carry a writer's voice: a specific odd detail, mixed
feelings, dated slang or in jokes, a first person choice the writer can
explain, a real aside or self correction.

Keep every supported claim. Never add a fact, name, number, date, quote or
citation that is not in the source or from Van. After the rewrite, check for
dropped claims too: forced triad cuts (9) and bold label cuts (13, 14) lose
facts most often.

---

## Voice and personality

Sterile, voiceless writing is as obvious as slop.

Scope note: voice injection serves readability. It is not a detector
evasion tactic. Detectors measure distributions, not sincerity. Do both
jobs separately. Making text sound like Van does NOT make it undetectable;
that is a separate job with separate techniques.

**When the output is written in Van's name (his emails, proposals, bios,
posts, LinkedIn, docs), load `references/van-voiceprint.md` and match it.**
That file is the target voice. Follow its core rule: keep Van's voice, fix
his typing. Short, blunt, warm, people-first framing, plain English, clean
spelling and punctuation, no corporate stiffening, no dashes. Van has one
voice for casual and professional both, do not formalize it.

In Van-voice mode the voiceprint WINS. Ignore the generic guidance below where
it conflicts: it says "let some mess in" and "vary rhythm" for a general
writer, but Van's file says clean the typing and keep it short and blunt.
Follow the voiceprint, not the generic fixes, whenever the output is in Van's
name.

For everything NOT written in Van's name, use the generic guidance below.

Signs of soulless writing: every sentence the same length, no opinions,
no acknowledgment of mixed feelings, no first person, no humor or edge.

Fixes: have opinions, vary rhythm, acknowledge complexity, use "I" when
fitting, let some mess in, be specific.

Before: "The experiment produced interesting results. Some developers
were impressed, others skeptical."
After: "The results split developers. Some were impressed. Others were
skeptical."

---
