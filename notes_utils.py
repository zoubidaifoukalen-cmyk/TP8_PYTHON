"""Fonctions de gestion des notes.

Utilisation recommandée :
    from tools.notes_utils import moyenne, rapport
    from tools import notes_utils as nu   # puis nu.moyenne(...)

Toutes les fonctions sont "pures" : elles ne modifient jamais la liste
reçue, elles renvoient un nouveau résultat.
"""

import math  # (point 1) module standard importé en haut du fichier

# (point 2) Constantes : modifiables à un seul endroit
NOTE_MAX = 20
SEUIL_ADMISSION = 10    # note minimale pour être admis
SEUIL_VALIDATION = 12   # note à partir de laquelle on valide
SEUIL_RATTRAPAGE = 8    # en dessous : échec


def moyenne(notes):
    """Calcule la moyenne d'une liste de notes.

    Args:
        notes: liste de nombres.

    Returns:
        La moyenne, ou 0 si la liste est vide (garde).
    """
    if not notes:
        return 0
    return sum(notes) / len(notes)


def ecart_type(notes):
    """Calcule l'écart-type (population) d'une liste de notes.

    Utilise math.sqrt. Renvoie 0 si la liste est vide.
    """
    if not notes:
        return 0
    m = moyenne(notes)
    variance = sum((n - m) ** 2 for n in notes) / len(notes)
    return math.sqrt(variance)


def min_max(notes):
    """Retourne le tuple (min, max), ou (None, None) si la liste est vide."""
    if not notes:
        return (None, None)
    return (min(notes), max(notes))


def normaliser(notes, sur=NOTE_MAX, base=100):
    """Ramène des notes exprimées sur `base` vers une échelle `sur`.

    Exemples:
        normaliser([60, 45, 90])                -> [12.0, 9.0, 18.0]
        normaliser([12, 15], sur=100, base=20)  -> [60.0, 75.0]

    Raises:
        ValueError: si base <= 0.
    """
    if base <= 0:
        raise ValueError("base doit être strictement positive")
    return [note * sur / base for note in notes]


def appliquer_bonus(notes, bonus=1, maximum=NOTE_MAX):
    """Renvoie une nouvelle liste avec un bonus, plafonnée à `maximum`."""
    return [min(note + bonus, maximum) for note in notes]


def filtrer_notes(notes, seuil=SEUIL_ADMISSION):
    """Conserve uniquement les notes >= seuil (10 par défaut)."""
    return [note for note in notes if note >= seuil]


def categorie(note, seuil_validation=SEUIL_VALIDATION,
              seuil_rattrapage=SEUIL_RATTRAPAGE):
    """Classe une note : 'validation', 'rattrapage' ou 'échec'."""
    if note >= seuil_validation:
        return "validation"
    if note >= seuil_rattrapage:
        return "rattrapage"
    return "échec"


def classer_etudiants(etudiants):
    """Regroupe des étudiants {nom: note} par catégorie.

    Returns:
        dict {"validation": [...], "rattrapage": [...], "échec": [...]}
    """
    groupes = {"validation": [], "rattrapage": [], "échec": []}
    for nom, note in etudiants.items():
        groupes[categorie(note)].append(nom)
    return groupes
