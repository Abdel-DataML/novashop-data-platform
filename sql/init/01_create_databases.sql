-- Crée les deux bases du projet : novashop_oltp et novashop_olap.
-- Exécuté automatiquement par l'image PostgreSQL au démarrage du conteneur,
-- uniquement quand le volume de données est vide (premier lancement, ou après docker compose down -v).
-- Nécessaire car l'image ne crée qu'une seule base par défaut.

-- Base de production (OLTP)
CREATE DATABASE novashop_oltp;

-- Base d'analyse (OLAP)
CREATE DATABASE novashop_olap;