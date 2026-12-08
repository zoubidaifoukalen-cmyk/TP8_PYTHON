"""Fonctions financières simples (TVA, prix HT/TTC).

Utilisation recommandée :
    from tools.finance_utils import calcul_ttc
"""

TAUX_TVA = 0.2  # 20 %


def calcul_ttc(prix_ht, taux=TAUX_TVA):
    """Calcule le prix TTC à partir du prix HT.

    Exemples:
        calcul_ttc(100)         -> 120.0
        calcul_ttc(100, 0.055)  -> 105.5
    """
    return prix_ht * (1 + taux)


def calcul_ht(prix_ttc, taux=TAUX_TVA):
    """Calcule le prix HT à partir du prix TTC (opération inverse)."""
    return prix_ttc / (1 + taux)
