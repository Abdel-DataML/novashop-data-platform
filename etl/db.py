"""Connexion aux bases PostgreSQL du projet NovaShop.

Ici c'est un module qui ne se lance pas : les autres scripts l'importent pour obtenir
un moteur SQLAlchemy pour la base OLTP ou la base OLAP.
"""

import os

from dotenv import load_dotenv
from sqlalchemy import URL, Engine, create_engine

# Lit le fichier .env et place ses variables dans os.environ
load_dotenv()

# Dictionnaire qui mappe les noms de bases de données à leurs variables d'environnement
DATABASES = {
    "oltp": "OLTP_DB",
    "olap": "OLAP_DB",
}


def get_engine(database: str) -> Engine:
    """Retourne un moteur SQLAlchemy pour à la base de données spécifiée.

    Args:
        database (str): Nom de la base de données à laquelle se connecter.
            Doit être soit "oltp" pour la base OLTP, soit "olap" pour la base OLAP.

    Returns:
        Engine: Retourne un moteur SQLAlchemy pour la base de données spécifiée.
    """
    if database not in DATABASES:
        raise ValueError("Le paramètre 'database' doit être soit 'oltp', soit 'olap'.")

    url = URL.create(
        drivername="postgresql+psycopg",
        username=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        host=os.environ["POSTGRES_HOST"],
        port=os.environ["POSTGRES_PORT"],
        database=os.environ[DATABASES[database]]
    )

    return create_engine(url)