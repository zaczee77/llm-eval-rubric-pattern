"""LLM eval rubric scoring reference demo.

Plain Python, no external packages, no network calls.
Every output, score, and value below is invented for
illustration. This holds no real model output and no
finding from any published research.
"""

CRITERIA = {
    "grounded": 3,
    "complete": 2,
    "clear": 2,
}

PASS_MARK = 5

SAMPLE_OUTPUTS = [
    {"id": "out 1", "scores": {"grounded": 3, "complete": 2, "clear": 2}},
    {"id": "out 2", "scores": {"grounded": 3, "complete": 1, "clear": 1}},
    {"id": "out 3", "scores": {"grounded": 1, "complete": 2, "clear": 2}},
    {"id": "out 4", "scores": {"grounded": 2, "complete": 2, "clear": 0}},
    {"id": "out 5", "scores": {"grounded": 3, "complete": 2}},
    {"id": "out 6", "scores": {"grounded": 3, "complete": 2, "clear": 3}},
    {"id": "out 2", "scores": {"grounded": 3, "complete": 2, "clear": 2}},
    {"id": "", "scores": {"grounded": 3, "complete": 2, "clear": 2}},
    {"id": "out 7", "scores": {"grounded": 3, "complete": 2, "clear": 2, "extra": 1}},
    {"id": "out 8", "scores": {"grounded": 0, "complete": 0, "clear": 1}},
]


def score_outputs(outputs):
    accepted = []
    rejections = []
    seen_ids = set()
    verdicts = {}

    for item in outputs:
        item_id = item.get("id", "")
        if not item_id:
            rejections.append("missing identifier")
            continue
        if item_id in seen_ids:
            rejections.append("duplicate item")
            continue
        scores = item.get("scores", {})
        if any(name not in scores for name in CRITERIA):
            rejections.append("missing criterion")
            continue
        if any(name not in CRITERIA for name in scores):
            rejections.append("unknown criterion")
            continue
        if any(scores[name] < 0 or scores[name] > CRITERIA[name] for name in CRITERIA):
            rejections.append("score out of range")
            continue
        seen_ids.add(item_id)
        accepted.append(item)
        total = sum(scores[name] for name in CRITERIA)
        verdicts[item_id] = "pass" if total >= PASS_MARK else "review"

    return {
        "received": len(outputs),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "verdicts": verdicts,
    }


def main():
    result = score_outputs(SAMPLE_OUTPUTS)

    print("LLM eval rubric scoring reference demo")
    print("All sample outputs and scores are invented.")
    print(f"Outputs received: {result['received']}")
    print(f"Outputs accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    for item_id in sorted(result["verdicts"]):
        print(f"{item_id}: {result['verdicts'][item_id]}")

    assert result["received"] == 10
    assert result["accepted"] == 5
    assert result["rejections"] == [
        "duplicate item",
        "missing criterion",
        "missing identifier",
        "score out of range",
        "unknown criterion",
    ]
    assert result["verdicts"]["out 1"] == "pass"
    assert result["verdicts"]["out 2"] == "pass"
    assert result["verdicts"]["out 3"] == "pass"
    assert result["verdicts"]["out 4"] == "review"
    assert result["verdicts"]["out 8"] == "review"
    assert "out 5" not in result["verdicts"]

    print("All checks passed.")


if __name__ == "__main__":
    main()
