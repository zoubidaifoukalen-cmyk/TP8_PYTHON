"""Utilitaires généraux : calculs sur arguments variables, rapports, fichiers.

Utilisation recommandée :
    import tools.utils            # puis tools.utils.rapport(...)
    from tools.utils import rapport
"""

from datetime import datetime  # (point 1) module standard

from tools.notes_utils import (
    SEUIL_ADMISSION,
    appliquer_bonus,
    ecart_type,
    filtrer_notes,
    min_max,
    moyenne,
    normaliser,
)


def somme(*args):
    """Additionne un nombre quelconque de valeurs."""
    total = 0
    for valeur in args:
        total += valeur
    return total


def produit(*args):
    """Multiplie un nombre quelconque de valeurs (1 s'il n'y en a aucune)."""
    resultat = 1
    for valeur in args:
        resultat *= valeur
    return resultat


def rapport(notes, bonus=1, seuil=SEUIL_ADMISSION, titre="Rapport des notes"):
    """Génère un rapport texte daté regroupant les infos principales.

    Args:
        notes: liste de notes sur 20.
        bonus: points ajoutés pour la version "bonus" (plafonnée à 20).
        seuil: note minimale pour la liste des notes admises.
        titre: titre affiché en en-tête.

    Returns:
        Une chaîne multi-lignes (à afficher ou à sauvegarder).
    """
    date = datetime.now().strftime("%d/%m/%Y %H:%M")
    entete = f"=== {titre} ({date}) ==="

    if not notes:
        return f"{entete}\nAucune note à analyser."

    notes_bonus = appliquer_bonus(notes, bonus)
    notes_admises = filtrer_notes(notes, seuil)
    note_min, note_max = min_max(notes)

    lignes = [
        entete,
        f"Notes originales : {notes}",
        f"Notes bonus (+{bonus}) : {notes_bonus}",
        f"Notes sur 100 : {normaliser(notes, sur=100, base=20)}",
        f"Moyenne initiale : {moyenne(notes):.2f}",
        f"Moyenne bonus : {moyenne(notes_bonus):.2f}",
        f"Écart-type : {ecart_type(notes):.2f}",
        f"Min / Max : {note_min} / {note_max}",
        f"Notes >= {seuil} : {notes_admises} (total {len(notes_admises)})",
    ]
    return "\n".join(lignes)


def sauvegarder_rapport(texte, nom_fichier="rapport.txt"):
    """Enregistre un texte dans un fichier (UTF-8)."""
    with open(nom_fichier, "w", encoding="utf-8") as f:
        f.write(texte)
