def calculate_score(
    revenue: float,
    profit: float,
    years_active: int,
    debt_ratio: float
):
    score = 300

    score += revenue * 0.000001
    score += profit * 0.00001
    score += years_active * 20
    score -= debt_ratio * 100

    score = max(0, min(int(score), 1000))

    return score