from typing import Tuple


def calculate_priority(impact: int, urgency: int) -> Tuple[int, str]:
    score = impact * urgency
    if score <= 6:
        label = "baixa"
    elif score <= 12:
        label = "media"
    elif score <= 20:
        label = "alta"
    else:
        label = "critica"
    return score, label
