"""Programme principal : utilise le package `tools`."""

import tools.utils
from tools import SEUIL_ADMISSION, calcul_ttc, classer_etudiants, moyenne
from tools.notes_utils import normaliser

notes = [12, 9, 15, 8, 17, 13, 19, 10]

print(tools.utils.rapport(notes))
print(f"\nSeuil d'admission utilisé par défaut : {SEUIL_ADMISSION}")
assert abs(moyenne(notes) - sum(notes) / len(notes)) < 1e-9

print("\n--- Gardes ---")
print(tools.utils.rapport([]))

print("\n--- Normalisation ---")
print(normaliser([60, 45, 90]))

print("\n--- Catégories ---")
etudiants = {"Alice": 15, "Mohamed": 9, "Sara": 7, "Youssef": 12}
for cat, noms in classer_etudiants(etudiants).items():
    print(f"{cat} : {noms}")

print("\n--- Finance ---")
print(calcul_ttc(100), calcul_ttc(100, 0.055))

tools.utils.sauvegarder_rapport(tools.utils.rapport(notes))
print("\nRapport sauvegardé dans rapport.txt")
