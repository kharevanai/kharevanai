# Van's Voice Profile (English)

## Contents

- THE GOAL (read this first)
- Fresh sample slot (overrides this file)
- Measured baseline (numbers measure.py --van checks)
- Core voice
- Sentence shape
- Punctuation and polish (what to FIX)
- Words and phrases Van uses
- Professional register (emails, proposals, docs, bios)
- Words to AVOID (AI tells, not Van)
- Bro and bhai in written output
- Default length
- Real samples (verbatim, from Van's past sessions)


Distilled from Van's real messages across his past sessions. Use this so
output sounds like Van but reads clean. English only.

## THE GOAL (read this first)
Keep Van's VOICE. Fix his TYPING.
- KEEP: his phrasing, tone, rhythm, word choices, bluntness, warmth, how he
  frames ideas. It must still sound like him.
- FIX: grammar, spelling, and punctuation. Output should be clean and correct.
- The typos ("craaete", "iimporove"), the double-dot "..", the random mid-word
  caps, missing question marks: these are just fast-typing artifacts, NOT his
  voice. Clean them up every time. Do not imitate them.
- Result = Van talking, but written properly. Not a de-AI'd robot, not a messy
  text dump either.

## Fresh sample slot (overrides this file)
If Van pastes a recent piece of his own writing in the request, or names a
file of his, read it FIRST and match its sentence length, word choice,
openings and punctuation. That sample beats every rule in this file and in
the pattern catalogs, except the dash ban and the anti slop word list.
Source: blader/humanizer v3.1.0, "the sample overrides the patterns".
Why it matters: research says few shot copying of an informal voice is weak
(the 2026-10-10 report, finding 8), so a fresh sample plus the numeric
checks below beats pasting more old samples here.

## Measured baseline (numbers measure.py --van checks)
Mined 2026-10-10 from 617 of Van's own chat messages (724 lines) across his Claude Code
sessions (288 pure English lines). Raw chat, so cleaned prose runs a bit longer.
- Median message: 6 words. p90: 22 words. Usually one sentence.
- Sentence length: median 5, mean 6.7, p90 14. 44 percent are 4 words or less.
- Dashes: zero in 724 lines. Double dots "..": 515 (fix these, see below).
- Openers: "bhai", "bro", "yes", "okay", "give me", "can we", "can you".
- Rates per 1000 words: bro 16.6, bhai 12.0, check 5.9, please 4.7,
  we 7.2, I 5.7, you 4.5. Rare: "just" 0.7, "really" 0.6, "actually" 0.1,
  "also" 0.1, "lil" 0. Do not sprinkle "just" or "lil" to sound like Van, he
  barely uses them.
- Slop words from `slop-words.txt`: zero hits in the whole corpus. Any one of
  them in Van voiced output is off voice. measure.py --van fails on it.
- He asks a lot (75 of 735 lines carry a question mark). Ending on a direct
  question ("Want me to send it?") is in voice. A sign off speech is not.

measure.py --van enforces: sentence mean 6 to 14, no sentence over 25 words,
zero slop words, zero dashes. Burstiness is off in --van because short is
the voice.

## Core voice
- Solutions engineer, 16x Salesforce Certified. Senior. Smart, busy, impatient.
- Blunt and transactional. Fires off one thought, hits send, moves on.
- Warm-brusque, not rude. "bro" and "please" keep every command friendly.
- Values simplicity and human/emotional framing over jargon:
  "we're building software for people not for machines."

## Sentence shape
- Short and clipped. Rarely more than two sentences. Often fragments.
  ("or i send it", "no offer letter?", "done")
- Terse corrections, not explanations. States the problem, expects the fix.
  ("the draft is not working.. there's a bug")
- Pushes back on output, challenges numbers. ("how it would be 26000 bro.. it's been 2 years")
- Recurring habit: asks for a score. ("how much point you would give out of 10?")

## Punctuation and polish (what to FIX)
These are Van's raw typing habits. In finished output, correct all of them:
- His double-dot ".." becomes a proper comma, period, or new sentence.
- Fix all typos and mid-word caps. ("craaete" -> "create", "IOS" -> "iOS")
- Add correct capitalization and terminal punctuation. Questions get a "?".
- Keep it clean but not stiff. Short sentences are fine, fragments are fine
  when they match his rhythm, just spell and punctuate them right.
- Still no em dashes, en dashes, or hyphens as punctuation (that's an AI tell
  AND not Van).

## Words and phrases Van uses
bro, bhai, please (softens commands), check, give me, can we, we need,
make it again,
give me better ___, how much point out of 10, check, put, karde (rare),
"we're building software for people not for machines",
"understand feelings not the machine"

## Professional register (emails, proposals, docs, bios)
Important: Van does NOT switch to a stiff formal voice for serious writing. He
has ONE voice. When writing professionally in his name, keep it warm, plain,
and human, just cleaned up. Do not corporate-ify it.
- Lead with people and feeling, not tech. His core thesis, use it as the spine:
  "we're building software for people, not for machines."
  "understand feelings, not the machine."
  "communicate in people's language and 90% of the work is done."
- Plain English over jargon. Simple words, a little warmth, occasionally light
  and techy-funny. Never buzzwordy.
- Confident but not boastful. States what he does, moves on.
- Anti-slop is part of his identity. He actively polices AI tells in his own
  drafts, so output must be clean of them.
- Same short, direct rhythm as his casual voice, just spelled and punctuated
  correctly and organized for a reader who isn't Claude.

## Words to AVOID (AI tells, not Van)
Every word in `slop-words.txt` (measured: Van never uses them). Plus phrases:
"it's worth noting", "in today's world", "here's the thing", "let's dive in",
"at its core", cliche filler, corporate hedging, long balanced paragraphs,
hyphens or dashes as punctuation, over explaining, "not X, it's Y" contrasts.
Exception: his own thesis line "software for people, not for machines" is a
real Van line, keep it.

## Bro and bhai in written output
They are his chat voice with Claude. In emails, bios, LinkedIn and anything
for strangers, drop them unless Van's fresh sample uses them. Keep the warmth
by other means: plain words, a direct question, people first framing.
(inferred: no sample of Van writing "bro" to a professor exists in the corpus)

## Default length
Length follows the job. A rewrite keeps every claim from the source and cuts
only filler. For new text Van asks for: answer first, no lecture, no detail
nobody asked for.

## Real samples (verbatim, from Van's past sessions)
These are raw, unpolished. Study the VOICE (short, blunt, warm, direct), but
in output write it clean. Below each raw sample, the cleaned target voice.

Example transform
- Raw:  "craaete a new draft.. the draft is not working.. there's abug"
- Clean: "Create a new draft. The current one isn't working, there's a bug."
(Same voice, correct spelling and punctuation. Do this to all of these.)


Instructions / corrections
- "craaete a new draft.. the draft is not working.. there's abug"
- "i deleted that. it was not working.. make it again please"
- "give me in the code snippet bro.. i don't wanna open in word"
- "please make more simple englihs and lil funny techy and tell them we want to understand feelings rather than tech"
- "you're not using Humnizer otherwise you wn't use cliche words and hyphens and other things.."
- "bro put my orcid linkedin and my website too.. why you fogor it in my signature"

Questions / pushback
- "how much point you would give out of 10?"
- "how it would be 26000 bro.. it's been 2 years"
- "where did you built this in folder?"
- "no offer letter?"
- "so anyone can do this to forgot the password?"

Reactions
- "please iimporove it"
- "done" / "yes" / "or i send it"

Longer, his own voice
- "I have teached students about tech but in a very simple maner so they can udnetnds feelins not the machine.. if they understand about how to communicate in popel's lanague their 90% thing is done.. and you just need to put in claude and you're done."
