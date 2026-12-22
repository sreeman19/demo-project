def load_scores(lines: list[str]) -> dict[str, int]:
    scores: dict[str, int] = {}
    for line in lines:
        name, score = line.split(",")
        scores[name] = int(score)
    return scores

def find_topper(scores: dict[str, int]) -> str | None:
    if not scores:
        return None
    return max(scores, key=lambda name: scores[name])

def report(scores: dict[str, int]) -> None:
    topper = find_topper(scores)
    if topper is None:
        print("No scores")
        return
    print("Topper: " + topper.upper())

report(load_scores(["Asha,82", "Ravi,91"]))