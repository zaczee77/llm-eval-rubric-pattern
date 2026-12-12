# LLM eval rubric scoring pattern

A pattern note and a small runnable reference demo for scoring language model outputs against a fixed rubric before anyone trusts the score. The pattern connects to the LLM evaluation work of Nirmeet Rao and to his published GenAI research on bias mitigation in LLMs, identifier IJISRT24JUL1248. This repository shows one small mechanism that supports careful evaluation, which is rubric scoring with named checks at intake and a plain pass mark.

## The problem

A single overall score hides where an output fell short. One output can read well and still rest on nothing, while another can be grounded and complete but hard to follow. If both receive the same number, the reviewer learns nothing about what to fix, and a weak output can pass on style alone.

The fix is to score each output on a small set of named criteria, each with its own ceiling, and to add the parts only after every part has been checked. A score that arrives incomplete or outside its range is not a score at all, and treating it as one quietly corrupts the whole evaluation.

## What the pattern requires

1. The rubric names each criterion and the highest score that criterion can receive, all in one place.
2. Every scored output carries an identifier and one score for every criterion in the rubric.
3. Intake rejects an output with no identifier as a missing identifier, a repeated identifier as a duplicate item, and an output missing a criterion score as a missing criterion.
4. Intake rejects a score for a criterion the rubric never named as an unknown criterion, and a score below zero or above its ceiling as a score out of range.
5. Only a complete and in range set of scores is added up, and the total is compared with one stated pass mark to produce a pass or a review verdict.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented outputs into the check. Five outputs are accepted and scored, and five are rejected for five named reasons. Two accepted outputs fall below the pass mark and are marked for review. All of its built in checks pass.

The docs folder holds the pattern note: why a rubric beats a single score, why incomplete scores must be rejected rather than averaged, and what the demo does and does not model.

## What this is not

This demo is not a real evaluation of any model and it reports no finding from any research. It works on invented outputs in memory only, holds no real model output and no real record, and reads no file from disk. The criteria, ceilings, and pass mark in the demo are illustrative values chosen for the sample, not measurements or methods from any published work. A real evaluation would add the steps this demo does not model, such as human scoring, agreement between scorers, and checks across many prompts. None of those are modeled here.

## Links

1. LLM eval harness: https://github.com/zaczee77/llm-eval-harness
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
