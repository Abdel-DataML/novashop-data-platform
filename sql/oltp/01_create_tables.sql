-- Crée le schéma oltp et les 4 tables de la base de production (OLTP).
-- À exécuter dans la base novashop_oltp.
-- Envoyé par le script Python etl/create_oltp_tables.py (via client.py).
-- Relançable sans erreur grâce à IF NOT EXISTS.

-- Schéma OLTP
CREATE SCHEMA IF NOT EXISTS oltp;

-- Table oltp.categories
CREATE TABLE IF NOT EXISTS oltp.categories (
    categorie_id     INT        PRIMARY KEY,
    libelle          TEXT       NOT NULL CHECK (btrim(libelle) <> ''),
    updated_at       TIMESTAMP  NOT NULL,
    date_traitement  TIMESTAMP  NOT NULL
);

-- Table oltp.clients
CREATE TABLE IF NOT EXISTS oltp.clients (
    client_id        INT         PRIMARY KEY,
    nom              TEXT        NOT NULL CHECK (btrim(nom) <> ''),
    prenom           TEXT        NOT NULL CHECK (btrim(prenom) <> ''),
    email            TEXT        NOT NULL CHECK (email = lower(email) AND email ~ '^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$'),
    telephone        TEXT,
    adresse          TEXT        NOT NULL,
    ville            TEXT        NOT NULL,
    code_postal      VARCHAR(5)  NOT NULL CHECK (code_postal ~ '^[0-9]{5}$'),
    date_naissance   DATE        NOT NULL CHECK (date_naissance <= CURRENT_DATE),
    updated_at       TIMESTAMP   NOT NULL,
    date_traitement  TIMESTAMP   NOT NULL
);

-- Table oltp.produits (dépend de categories)
CREATE TABLE IF NOT EXISTS oltp.produits (
    produit_id       INT             PRIMARY KEY,
    libelle          TEXT            NOT NULL CHECK (btrim(libelle) <> ''),
    categorie_id     INT             NOT NULL REFERENCES oltp.categories (categorie_id),
    prix             NUMERIC(10, 2)  NOT NULL CHECK (prix > 0),
    updated_at       TIMESTAMP       NOT NULL,
    date_traitement  TIMESTAMP       NOT NULL
);

-- Table oltp.ventes (dépend de clients et de produits)
CREATE TABLE IF NOT EXISTS oltp.ventes (
    vente_id         INT             PRIMARY KEY,
    date_vente       DATE            NOT NULL CHECK (date_vente <= CURRENT_DATE),
    client_id        INT             NOT NULL REFERENCES oltp.clients (client_id),
    produit_id       INT             NOT NULL REFERENCES oltp.produits (produit_id),
    quantite         INT             NOT NULL CHECK (quantite > 0),
    montant          NUMERIC(10, 2)  NOT NULL CHECK (montant > 0),
    date_traitement  TIMESTAMP       NOT NULL
);