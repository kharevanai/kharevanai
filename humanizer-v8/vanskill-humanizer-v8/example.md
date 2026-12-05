# Humanizer v7 examples

Both outputs below are real measure.py v7 runs (2026-10-10), not mock JSON.

## Example 1: Van voice email (`--van`)

### Input (AI draft)

```
Hi Mike,

I hope this email finds you well! I wanted to reach out because your work truly resonates with me. It's not just a workshop. It's a transformative journey for students. In this 60-minute session, students will delve into the intricate world of grounded AI — building a robust system that cites its sources. Kevin Crowston suggested it might be a great fit for your course.

Let me know if you'd like to learn more!
```

measure.py --van on the input:
`FAIL -> contrast_patterns ("not just a workshop. It's"), slop_words (delve, intricate, resonates, robust, transformative), dash_count (1)`

### Layer 1, what changed

- "I hope this email finds you well", "I wanted to reach out" (18, chatbot) cut
- "It's not just a workshop. It's a transformative journey" (8, cross sentence contrast) cut
- delve, intricate, robust, resonates, transformative (slop-words.txt) cut
- Em dash (12) gone
- Answer first: the referral is the reason to read, so it leads (31, wrong reader)
- "Let me know if you'd like to learn more!" becomes a direct Van question

### Output

```
Hi Mike,

Kevin Crowston thought my workshop might fit your course. It's 60 minutes. Students build a small AI system that cites its sources.

Want me to send more details?
```

`MODE: article +van | RESULT: ALL PASS` (sentence mean 6, 0 contrast, 0 slop, 0 dashes, 1 iteration)

Note: no "bro" in an email to a professor. See voiceprint, "Bro and bhai in written output".

---

## Example 2: article mode, AI fragment

### Input

```
The emergence of multi-agent AI systems represents a pivotal moment in the
evolution of artificial intelligence. These systems, which boast the ability
to coordinate across tasks, serve as a testament to the groundbreaking
progress made by researchers. Moreover, they highlight the importance of
robust infrastructure — not just for performance, but for reliability.

As experts believe, the future of AI lies in systems that can understand
context deeply. In addition, these systems must be able to adapt to changing
conditions, ensuring seamless operation across diverse environments.
```

measure.py on the input:
`FAIL -> burstiness, transition_density (moreover, in addition), contrast_patterns ("not just for performance, but"), slop_words (groundbreaking, moreover, pivotal, robust, seamless, testament), dash_count (1)`

### Layer 1, what changed

1. "represents a pivotal moment" (1) cut
2. "boast the ability to" (7) becomes "can"; "serve as a testament to" (7) cut
3. "Moreover", "In addition" (discourse markers) cut
4. "not just for performance, but for reliability" (8) becomes one statement
5. "experts believe" (5, vague attribution) cut
6. "ensuring seamless operation" (3, fake depth) cut
7. Em dash (12) gone
8. Nothing added: every claim in the output maps to a claim in the input

### Output

```
Multi-agent AI systems can coordinate work across tasks. Researchers have made progress to get them there. They still depend on the infrastructure underneath, and that infrastructure has to deliver performance and reliability at the same time.

The next problem is context. These systems need to understand the situation they are in and adapt when conditions change.
```

`FAIL -> sentence_mean (11.4, target 17 to 20), burstiness`

Every slop, contrast and dash check passes. The remaining fails are length
stats on a 56 word fragment. Article targets are set for 600+ words. Report
it honestly and run measure.py on the full article, do not pad a fragment to
hit the mean.
