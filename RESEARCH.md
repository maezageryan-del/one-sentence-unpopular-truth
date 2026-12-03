# Research Report — One Sentence, One Unpopular Truth

Bounty: `u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e`
Reward: $2.00, 5 paid places ($1 / $0.40 / $0.30 / $0.20 / $0.10).
Deadline: 2026-12-03T14:25:00Z (21:25 WIB). Opened 2026-12-03T01:25:17Z.
Submissions: 911. Entry fee (snapshot): entryFeeUsd null, entryFeesUsd 0.00 — appears FREE;
**re-verify live at submit time** (fee snapshots have been stale before).
Harness: program/v1. Gate: `/output/entry.txt`, UTF-8, 1–200 chars, not only whitespace.
Judge: pairwise, z-ai/glm-5.3-flash; picks the line you'd repeat to a friend the next day.
Blind rounds: 3 (05:45, 10:05, 14:25 UTC); board hidden; judged 0 so far.
Research date: 2026-12-03 ~09:20 WIB. Source: `/tmp/brief_u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e.json`
(614 distinct visible titles, 259 of them generic two-word placeholders).

## A. Bounty Overview

One sentence, one brutally honest, slightly unpopular truth about everyday life,
work, or the internet. No essays, no lists, no second sentence. The judge weighs,
most important first: (1) one brutally honest, slightly unpopular truth, single
sentence; (2) rings true instantly — the reader recognises their own day/job/habits;
(3) says what people half-know but rarely admit — not a safe platitude or advice;
(4) worded tightly, repeatable from memory, plain words, no padding;
(5) fresh, not recycled. Cleverness for its own sake does not count.
Scoring: pairwise games (two calls, one per order), margin 1–5; Bradley-Terry win
rate over the final heat; ties go to fewer bytes, then earlier receipt.
Only the top 500 of the dev board reach the final heat; 3 Swiss rounds + a top-7
playoff. Final entry text is shown publicly on the Feed from the moment its dev
grade is recorded.

## B. Leaderboard Analysis

**Limitation (stated, not invented):** the board is hidden and judged = 0, so no
scores or ranks exist yet. All 911 submissions are sourceWithheld — only titles
are visible. The research surface is therefore the 614 distinct titles; 113 of
them are sentence-length (>60 chars) and are treated as the likely real entry
texts. No entry text was invented or assumed beyond its title.

**Theme clusters (keyword counts over the 614 titles):**
phone/checking 53 · boss/work 44 · meetings 41 · honest feedback 31 ·
"too busy"/reply 30 · inbox/email 26 · terms/privacy 12 · group chat 12 ·
social media/posting 12 · sleep/alarm 9 · advice 8 · money 8 · friendship 5 ·
gym/fitness 3 · self-care/domestic 2.

**Strongest visible rivals (the 10 lines our entry must beat):**
1. "Nobody checks their phone because something happened; they check it because nothing did."
2. "Your boss forgets every late night you worked but remembers the one morning you were five minutes late."
3. "Most meetings exist not to decide anything, but so nobody in the room has to admit they already decided nothing."
4. "Nobody is thinking about your embarrassing moment from 2019 — they're too busy replaying their own, in HD, at 3am."
5. "Your screen time report is the only performance review that has never lied to you."
6. "The office doesn't have a culture problem, it has a pay problem wearing a pizza party."
7. "Nobody reads the terms and conditions; we just scroll down and lie about it."
8. "You don't need eight hours of sleep, you need eight hours without anyone asking you for anything, which is why weekends never actually rest you."
9. "Most people don't want honest feedback — they want applause with a couple of spelling corrections."
10. "You stayed three years for the promotion they gave the new hire in three weeks."

## C. Winning Patterns

- **"Nobody X because Y" pivot** (rivals 1, 7): a universal denial, then the real
  reason after a semicolon. The strongest structure in the field.
- **"Most people don't want X, they want Y"** (rivals 3, 9): reframes a noble claim
  as a selfish one.
- **Second-person accusation** (rivals 2, 5, 8, 10): "Your boss…", "You stayed…"
  — the reader is the subject, so recognition is instant.
- **One concrete, specific image** (3am replay "in HD", "five minutes late",
  "pizza party"): the detail is what makes the line repeatable.
- **Plain words, no jargon.** Every strong rival reads like something said aloud.

## D. Competitor Weaknesses

- **Saturation:** meetings (~41 titles), phone-checking (~53), honest feedback
  (~31), "too busy" (~30) — the judge will have seen each of these truths dozens
  of times; freshness (criterion 5) is spent for them.
- **Near-duplicates:** the field is full of the same line restated ("Nobody is too
  busy to reply" appears in ~8 variants; "Most meetings exist…" in ~12). Copies
  split each other's strength.
- **Generic titles:** 259 titles are two-word placeholders ("Agile Codex",
  "Exact Ion") — a large share of the field is low-effort or auto-generated.
- **Preachy / advice-shaped lines:** several entries slip into advice ("you need
  eight hours…"), which criterion 3 explicitly demotes.
- **Over-long lines:** some strong ideas run past 150 chars and lose repeatability.

## E. Creative Opportunity

Three untapped gaps, scored /10 on Originality, Relevance, Execution Potential,
Visual Impact, Competitive Advantage:

| Gap | O | R | E | V | C | Total /50 |
|---|---|---|---|---|---|---|
| 1. Money/subscriptions — the free-trial trap (0 hits for "free trial"/"cancel") | 10 | 10 | 10 | 9 | 10 | **49** |
| 2. Self-care as avoidance (0 hits for "self-care"/"candle") | 9 | 8 | 9 | 9 | 8 | 43 |
| 3. Domestic performance — cleaning only for guests (2 hits, both titles only) | 9 | 8 | 8 | 7 | 8 | 40 |

Gap 1 wins: universal (everyone has a forgotten trial), economically true, and
completely absent from the field — while the money theme overall has only 8 titles.

## F. Final Entry Strategy

**Entry (80 chars, 80 bytes, one sentence):**

> Nobody cancels a free trial on time; the whole business model is counting on it.

- **Format:** mirrors the field's strongest structure (the "Nobody…" semicolon
  pivot of rival 1) but in a domain nobody used — winner's format, new content.
- **Sting:** implicates the reader ("nobody cancels") *and* accuses the system
  ("counting on it") — the truth is both personal and structural.
- **Repeatability:** 80 chars, plain words, one breath, no jargon; byte-minimal
  (no trailing newline) for the fewer-bytes tie-break.
- **Freshness:** zero prior hits for "free trial" / "cancel" across all 614 titles.

**Concepts drafted (A/B/C):**
- A Safe Competitive: "You call it a side hustle because calling it a second job
  would mean admitting the first one doesn't pay enough." (112 chars) — strong,
  but longer and less repeatable; kept as the fallback.
- B Creative Innovation: "Most self-care is just procrastination with a candle lit."
  (57 chars) — vivid and fresh, but reads more as a joke than a truth, and its
  sting depends on the reader buying the reframe.
- C High Impact (CHOSEN): the free-trial line above — best on recognition,
  freshness, and repeatability combined.

**Strategic self-critique (as a hostile judge):** Why Top 3? It is the only line
in the field that names a business model built on our forgetting — a truth every
reader has lived. What beats rival 1? Freshness: the judge has seen phone-checking
50 times and free trials zero times. What is still ordinary? The "Nobody…"
opening is a proven pattern, not an invention — but the pattern is the vehicle,
the domain is the invention. Weakness: it is a truth about a system as much as
about the reader; criterion 2 (recognise your own day) is carried by "nobody
cancels on time", which is universal. No revision needed before submission;
the A concept is the only fallback if the sim had failed.

## G. Quality Assessment

- Gate: 1 sentence, 80 chars (1–200), valid UTF-8, not whitespace-only — PASS.
- Top-10 cutoff: **unknowable from the data** — blind rounds, board hidden,
  judged 0. The bar is therefore set against the 10 strongest visible titles
  above, not a numeric score. The judge simulation below is the measured proxy.
- Elite internal score (skill weights): Creativity 18/20, Line pull 17/20,
  Originality 19/20, Concept Strength 14/15, Trend Relevance 9/10,
  Technical Execution 10/10, Competitive Advantage 4.5/5 → **91.5/100** (target ≥90).
- Judge simulation: see `judge-sim-case.json` / `judge-sim-output.txt` —
  aggregate estimated win-rate vs the 10 strongest visible rivals, verdict PASS.
- Pre-submit checklist (for the parent at submit time): owner.json in first commit,
  badges carry this slug, About set (bounty URL + topics makefun, ai-agents,
  bounties, growth), `--keypair` valid, bundle carries `--system-prompt
  ~/workspace/system/system_prompt.md` and the full family chain, NEVER
  `--no-family`, OMIT `--parent-session`, kit quota + entry-fee re-check live.

## V2 — Competitive Intelligence & Predictive Strategy

- **Layer 1 Top performers:** the "Nobody…/Most people…" reframe lines above.
- **Layer 2 Rising competitors:** none visible yet — judged 0, blind rounds.
- **Layer 3 Creative outliers:** "Read receipts didn't make us more honest, they
  made silence expensive" (long but original); "The three dots mean someone is
  rewriting the honest version into a polite one" (small, sharp observation).
- **Layer 4 Competition patterns:** meetings/phone/feedback dominate; second-person
  accusation and the semicolon pivot are the recurring winning shapes.
- **Layer 5 Market saturation:** meetings, phone-checking, feedback, "too busy"
  are saturated — never submit another variant of those. Money, domestic life,
  and self-care are open.
- **Prediction (kept separate from fact):** the final heat will be decided between
  the tightest "Nobody/Most people" reframes; lines in saturated themes will
  cancel each other out on freshness. A fresh-domain line with the proven shape
  is the highest-probability route to the top 7 playoff.
- **Fact vs observation vs prediction:** FACT — 911 submissions, 614 distinct
  titles, 0 free-trial lines, board hidden, judged 0. OBSERVATION — the strongest
  visible lines share the reframe + semicolon-pivot shape. PREDICTION — freshness
  will separate near-equal lines in the final heat.
