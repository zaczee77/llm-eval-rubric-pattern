# Demo: LLM eval rubric scoring

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every output, score, and value in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 rubric_demo.py

## What it does

1. It receives 10 invented outputs, each with an identifier and a set of criterion scores.
2. Intake rejects a duplicate item, a missing criterion, a missing identifier, a score out of range, and an unknown criterion, which leaves 5 accepted outputs.
3. Each accepted output is scored against a rubric of three criteria, where grounded can receive up to 3, and complete and clear can each receive up to 2.
4. The demo adds the criterion scores for each accepted output and compares the total with a pass mark of 5.
5. It prints the counts for the set, the full list of rejection reasons, and a pass or review verdict for each accepted output.

## Expected result

Five outputs are accepted and scored. Three receive a pass verdict and two are marked for review. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not a real evaluation of any model. The rubric values are illustrative values chosen for the sample. It holds no real model output, no real score, and no finding from any published research.
