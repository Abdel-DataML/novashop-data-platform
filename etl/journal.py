""" Journal des traitements de la chaine NovaShop.

Module importé par les scripts ETL : chaque étape y ajoute une ligne
par fichier traité, dans logs/etl_log.csv.
"""


import csv
from datetime import datetime
from pathlib import Path

# Fichier du journal, dans le répertoire logs du projet logs/.
JOURNAL = Path(__file__).parent.parent / "logs" / "etl_log.csv"

# Colonnes du journal, dans l'ordre demandé par le client.
COLONNES = [
    "date_traitement", 
    "pipeline", 
    "etape", 
    "fichier_entree", 
    "cible",
    "heure_debut", 
    "heure_fin", 
    "duree_s",
    "lignes_traitees", 
    "lignes_rejetees", 
    "statut", 
    "message",
]

# Valeurs autorisées pour la colonne "statut" du journal.
STATUTS = ["ok", "skip", "error"]


def ecrire_journal(
        pipeline: str, 
        etape: str, 
        fichier_entree: str, 
        cible: str, 
        heure_debut: datetime, 
        heure_fin: datetime,
        lignes_traitees: int, 
        lignes_rejetees: int, 
        statut: str, 
        message: str
) -> None:
    """Ajoute une ligne au journal, en créant le fichier et son en-tête si besoin."""

    if statut not in STATUTS:
        raise ValueError(f"Le statut '{statut}' n'est pas autorisé. "
                         f"Valeurs autorisées : {STATUTS}")

    ligne = {
        "date_traitement": heure_debut.isoformat(timespec="seconds"),
        "pipeline": pipeline,
        "etape": etape,
        "fichier_entree": fichier_entree,
        "cible": cible,
        "heure_debut": heure_debut.isoformat(timespec="seconds"),
        "heure_fin": heure_fin.isoformat(timespec="seconds"),
        "duree_s": round((heure_fin - heure_debut).total_seconds(), 3),
        "lignes_traitees": lignes_traitees,
        "lignes_rejetees": lignes_rejetees,
        "statut": statut,
        "message": message,
        }

    nouveau_fichier = not JOURNAL.exists()
    JOURNAL.parent.mkdir(parents=True, exist_ok=True)

    with JOURNAL.open("a", newline="", encoding="utf-8") as fichier:
        writer = csv.DictWriter(fichier, fieldnames=COLONNES)
        if nouveau_fichier:
            writer.writeheader()
        writer.writerow(ligne)