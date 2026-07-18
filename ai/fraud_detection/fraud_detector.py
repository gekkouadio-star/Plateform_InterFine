def detect_fraud(
    revenue,
    bank_flow
):

    if revenue > bank_flow * 5:
        return True

    return False