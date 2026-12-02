""" Crée le schéma oltp et les tables associées dans la base de données OLTP.

Lit sql/oltp/01_create_tables.sql et l'envoie à PostgreSQL.
Lancement depuis la racine du projet : uv run python -m etl.create_oltp_tables
"""

from pathlib import Path

from sqlalchemy import text

from etl.db import get_engine

# Chemin du fichier SQL, à partir du chemin de ce script
SQL_FILE = Path(__file__).parent.parent / "sql" / "oltp" / "01_create_tables.sql"


def main() -> None:
    """Exécute le DDL de l'OLTP pour créer le schéma et les tables associées."""
    sql = SQL_FILE.read_text(encoding="utf-8")
    engine = get_engine("oltp")

    with engine.begin() as connexion:
        connexion.execute(text(sql))

    print("Schéma et tables OLTP créés avec succès (ou déjà existants).")


if __name__ == "__main__":
    main()