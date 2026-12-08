"""Package `tools` : utilitaires pour les notes et la finance.

Rend le dossier importable :
    import tools.utils
    from tools import notes_utils
    from tools import moyenne, calcul_ttc   # raccourcis ci-dessous
"""

from tools.finance_utils import TAUX_TVA, calcul_ht, calcul_ttc
from tools.notes_utils import (
    SEUIL_ADMISSION,
    categorie,
    classer_etudiants,
    ecart_type,
    min_max,
    moyenne,
    normaliser,
)

__all__ = [
    "TAUX_TVA", "calcul_ht", "calcul_ttc",
    "SEUIL_ADMISSION", "categorie", "classer_etudiants",
    "ecart_type", "min_max", "moyenne", "normaliser",
]
