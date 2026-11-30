# Novashop Data Platform

Chaîne de données de bout en bout pour un e-commerce fictif : ingestion de CSV par lots en Python/pandas vers PostgreSQL (OLTP), entrepôt en flocon historisé avec dbt (SCD2), orchestration Airflow avec alertes Slack, gestion des accès, sauvegardes et suivi de SLA.