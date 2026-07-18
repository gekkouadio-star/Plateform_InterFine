import re

def clean_number(value):
    value = re.sub(r"[^\d]", "", value)

    if value:
        return int(value)

    return 0


def parse_financial_data(text):

    data = {
        "revenue": 0,
        "profit": 0,
        "cash": 0,
        "debt": 0
    }

    revenue_patterns = [
        r"chiffre d'affaires\s*:?\s*([\d\s]+)",
        r"chiffre d’affaires\s*:?\s*([\d\s]+)",
        r"ca\s*:?\s*([\d\s]+)"
    ]

    profit_patterns = [
        r"résultat net\s*:?\s*([\d\s]+)",
        r"resultat net\s*:?\s*([\d\s]+)"
    ]

    for pattern in revenue_patterns:
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            data["revenue"] = clean_number(
                match.group(1)
            )
            break

    for pattern in profit_patterns:
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            data["profit"] = clean_number(
                match.group(1)
            )
            break

    return data