from ai.document_analysis.financial_parser import parse_financial_data

text = """
Chiffre d'affaires : 120 000 000 FCFA
Résultat net : 15 000 000 FCFA
"""

print(text)
print(parse_financial_data(text))