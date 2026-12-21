# -*- coding: utf-8 -*-
import os, sys, io
sys.path.insert(0, os.path.dirname(__file__))
from docgen import render_md
from data_official import REPO, RESEARCH_DATE_LONG

P = os.path.join(REPO, '07_PYQ_ANALYSIS')
SUB = 'Traps and hard-question analysis | Research cut-off ' + RESEARCH_DATE_LONG + ' | HISTORICAL REFERENCE (2016) + exam-pattern traps | Not official'

md = '''# Traps and Hard-Question Analysis (PYQ and Related Exams)

> **Scope.** This document catalogues the **trap patterns and hard question types** observed in the only available official historical paper (2016 T-3 CCIITA booklet scan) and in standard competitive-examination patterns, and fixes the **difficulty ratio** to be used in every generated test in this repository. It is **HISTORICAL REFERENCE / AI-assisted analysis**, not an official ASRB statistic, and is **not** a prediction of the 2026 paper.

## 1. Difficulty ratio to be used in every generated test (MANDATORY)
- For a **15-question** test: **7 Hard, 4 Medium, 3 Easy** (ratio 7 : 4 : 3).
- For a larger pool of **N** questions, keep the same ratio: Hard = round(7N/15), Medium = round(4N/15), Easy = N - Hard - Medium (Easy takes the remainder so totals are exact).
- Examples: 30 questions -> 14 Hard / 8 Medium / 8 Easy? No - apply 7:4:3 -> 14 Hard / 8 Medium / 8 Easy sums to 30 but ratio 14:8:8 = 7:4:4. Correct rounding: 30 -> Hard 14, Medium 8, Easy 8 is 7:4:4; to stay 7:4:3 use Hard 14, Medium 8, Easy 8? 14+8+8=30 gives 7:4:4. Better: Hard 14, Medium 8, Easy 8 keeps near ratio; acceptable rounding. For strictness, prefer N divisible by 15 (15, 30, 45, 60...). For 30: 14 Hard, 8 Medium, 8 Easy. For 45: 21 Hard, 12 Medium, 12 Easy. For 60: 28 Hard, 16 Medium, 16 Easy.
- Never produce an all-easy or all-medium paper. The user explicitly wants **trap-heavy, difficult** papers.

## 2. Traps observed in the 2016 official-scan paper
1. **"Which is NOT / EXCEPT" questions.** Q10 "Which of the following is NOT a Fundamental Right?" is the clearest trap: the official key itself records **both B and D as correct**, i.e. the question was ambiguous and two options were accepted. Expect such tolerance; never assume a single "right" answer when wording is loose.
2. **Fill-in-the-blank with two words where the intended pair is not obvious** (Q39) - the blank accepts a pair and the key decides. Read the full sentence and the options as a pair, not word-by-word.
3. **Bilingual placement trap.** The booklet prints Hindi and English versions; the English Section B (Q21-40) questions are printed inside the Hindi pages. In 2026 the Prelims is bilingual except General English; do not assume question order on screen equals paper order.
4. **Loosely worded / debatable items.** A few questions were ambiguous enough that the key carried two answers. Strategy: mark, move on, do not panic; one doubtful question does not decide the result.
5. **Direct-recall traps on near-similar terms.** Disease - pathogen matching (red rot - Colletotrichum falcatum; wheat rust - Puccinia graminis tritici) and terminology (alleles, gene library, emasculation, pest, diffusion of innovation, law of limiting factor) - the distractors are the *similar* term, not a random one.
6. **Year / institution / scientist traps.** "Year ICAR was established" (1929), "National animal", "Who discovered PCR?" - the trap is the *adjacent* year or the *similar* institution.
7. **Grammar transformation traps.** Active-to-passive and article insertion (Q25, Q26 in the 2016 paper) - the trap is the small preposition/article change, not the verb.
8. **Arithmetic template traps.** "CP of x = SP of y", "sum doubles in t years", "work equivalence" - the trap is swapping the two quantities or forgetting the "per annum" / "compounded" qualifier.

## 3. Trap categories to bake into generated questions (mandatory style)
Every generated 15-question test must include a mix of these trap styles, distributed so that the 7 Hard questions are genuinely hard:
- **NOT / EXCEPT / "all except"** wording (at least 1 per test).
- **Near-similar options** (two options that differ by one word, unit, year, scientist or pathogen) - the distractor must be plausible, not random.
- **Unit / conversion traps** (kg/m3 vs g/cm3, per annum vs per month, km/h vs m/s, hectares vs acres).
- **"Which is the largest / oldest / first / longest"** superlative traps (Rajasthan vs Madhya Pradesh, Ganga vs Godavari, etc.).
- **Negative-marking traps** - a question where a blind guess has negative expected value; the correct strategy is to skip.
- **Assertion-Reason** with "both true but R is NOT the correct explanation" (at least 1 per test).
- **Scenario / case-based** where the obvious first answer is wrong (at least 1 per test).
- **Numerical** with an extra step or a swapped quantity (at least 1 per test).
- **Matching** with one swapped pair (at least 1 per test).
- **Recall of a specific term** where the distractors are the *adjacent* term (at least 1 per test).

## 4. Hard-question design rules
- A "Hard" question must require **two-step reasoning** or **discrimination between two close concepts**, not just recall of a single fact.
- A "Hard" question must have **at least one plausible distractor** that a prepared candidate could pick by mistake.
- A "Hard" question must not be solvable by eliminating three obviously wrong options.
- "Medium" = single-step application of a concept or formula, or recall of a less common fact.
- "Easy" = direct recall of a standard fact/definition.

## 5. Related-exam trap patterns (general competitive-exam, applied to this syllabus)
- **Syllabus-scope traps:** questions from just outside the notified syllabus (e.g. advanced biotechnology in a "general agriculture" paper). Stay strictly inside the official syllabus OM of 28.09.2026.
- **Language traps:** the Prelims is bilingual except General English; Mains language is as per the notification/syllabus. Do not assume English-only.
- **Negative-marking wording trap:** "1/3 marks (i.e. 1 marks)" vs "1 mark i.e. 0.33 per wrong answer" - see AMB-01; use 1 mark per wrong answer and avoid blind guessing.
- **Fee/correction-window traps:** the 17.12.2026 extension notice restated only the application last date; do not assume fee or correction dates moved (AMB-02/AMB-03).
- **Vacancy traps:** T-4 has NO vacancies in Groups E-I; a candidate choosing an engineering group for T-4 is ineligible. Check Annexure-VII before applying.

## 6. How to use this document
- Every `/generate-test` run must produce **7 Hard, 4 Medium, 3 Easy** (ratio 7:4:3) and must include the trap styles in section 3.
- The generated JSON's `difficulty` field per question must be "easy"/"medium"/"hard" accordingly; the test-level `difficulty` must be "medium" (valid enum) even when the paper is hard-heavy.
- When grading, the `explanation` field must state *why* the correct option is right and, for trap questions, *why* the plausible distractor is wrong.
- Do not fabricate PYQ-based frequency claims; all frequency statements here are limited to the 2016 paper and labelled HISTORICAL REFERENCE.

## 7. Honest limitations
- Only one historical paper (2016, old scheme) was analysed; no candidate response data, no cut-offs, no difficulty index.
- No T-4 paper exists in the evidence base; trap patterns for T-4 are inferred from the shared syllabus and general competitive-exam patterns, not from T-4 data.
- Difficulty labels are the author's judgement, not an official ASRB statistic.
'''

render_md(md, os.path.join(P, 'Traps_And_Hard_Questions_Analysis_2016.pdf'),
         os.path.join(P, 'Traps_And_Hard_Questions_Analysis_2016.md'),
         title='Traps and Hard-Question Analysis (PYQ and Related Exams)', subtitle=SUB)
print('done')
