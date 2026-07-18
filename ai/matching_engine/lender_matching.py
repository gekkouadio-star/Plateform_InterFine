def match_lenders(score: int):

    lenders = []

    if score >= 800:
        lenders = [
            {"name": "NSIA Banque", "compatibility": 95},
            {"name": "Ecobank", "compatibility": 92},
            {"name": "BOA", "compatibility": 90}
        ]

    elif score >= 650:
        lenders = [
            {"name": "BOA", "compatibility": 88},
            {"name": "Coris Bank", "compatibility": 85},
            {"name": "Cofina", "compatibility": 82}
        ]

    else:
        lenders = [
            {"name": "Advans", "compatibility": 85},
            {"name": "Baobab", "compatibility": 82},
            {"name": "Microcred", "compatibility": 80}
        ]

    return lenders