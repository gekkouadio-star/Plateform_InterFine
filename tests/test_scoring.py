from ai.document_analysis.financial_parser import (
    parse_financial_data
)

from ai.scoring_engine.credit_score import (
    calculate_score
)

text = """
Chiffre d'affaires : 120 000 000 FCFA
Résultat net : 15 000 000 FCFA
"""

financials = parse_financial_data(text)

score = calculate_score(
    revenue=financials["revenue"],
    profit=financials["profit"],
    years_active=5,
    debt_ratio=0.25
)

print(financials)
print(score)