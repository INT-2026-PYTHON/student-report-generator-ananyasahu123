# gradebook package
#
# TODO: Re-export the public API so callers can write:
#   from gradebook import RECORDS, format_report
#
# Hint:
#   from .data import RECORDS
#   from .reports import format_report
def top_scorer(records: list[dict]) -> tuple[str, float]:
    average_scores = average_per_student(records)
    if not average_scores:
        return "", 0.0
    top_name = ""
    top_score = -1.0
    for name, score in average_scores.items():
        if score > top_score:
            top_score = score
            top_name = name
    return top_name, top_score