---
role: brique
nom: MySQL Workbench
alias: [mysql workbench, workbench]
pitch: "Outil graphique officiel MySQL d'Oracle : modélisation, requêtes SQL et administration du serveur."
categorie: database/admin
famille: application
domaines: [data-eng]
licence_type: open-source
os: "Windows, macOS, Linux"
langage: "TypeScript, Python"
alternatives: ["[[DBeaver]]", "[[HeidiSQL]]"]
complements: ["[[MySQL]]"]
tags: [db-client, relational]
url_docs: https://dev.mysql.com/doc/workbench/en/
url_repo: https://github.com/mysql/mysql-shell-plugins
---

# MySQL Workbench

<!-- AUTO:BANDEAU:START -->
> Outil graphique officiel MySQL d'Oracle : modélisation, requêtes SQL et administration du serveur.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Application TypeScript, Python | open-source | Windows, macOS, Linux | — | à jour · 2026-11-13 |
<!-- AUTO:BANDEAU:END -->

## Définition

L'outil graphique officiel de MySQL, édité par Oracle. Il tient sur trois piliers : la
**conception** — modélisation visuelle du schéma et reverse engineering en diagrammes ER —,
le **développement** avec son éditeur SQL, et l'**administration** du serveur : configuration,
utilisateurs, sauvegarde, suivi des performances.

**Deux générations à ne pas confondre.** Workbench **8.0**, l'application native en C++, est en fin
de vie : son dépôt est archivé et ne recevra plus de version. Workbench **26**, qui la remplace, est
une réécriture sur Electron et MySQL Shell, en développement actif (26.10 lue le 2026-12-23).
Oracle prévient que toutes les fonctions de la 8.0 n'y sont pas encore : vérifier la
modélisation ER avant de migrer.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Projet MySQL : un outil aligné sur le serveur et ses fonctions d'administration | Centré MySQL : peu pertinent dès qu'un autre moteur entre en jeu |
| Modéliser un schéma visuellement en diagrammes ER, puis générer le DDL | Réputée lourde, voire instable, sur certaines plateformes selon les versions |
| Reverse engineering d'une base existante vers un diagramme | |

## Mise en œuvre

- Installation — installeur Windows, macOS ou Linux
- Point d'entrée — application de bureau : diagrammes ER, éditeur SQL, console d'administration
- Prérequis — un serveur MySQL — MariaDB dans une certaine mesure (constat fait sur la 8.0) ; prendre la version 26, pas la 8.0
- Exécution — sur le poste de travail, aucun service à héberger
- Coût — gratuit, licence GPLv2

## Écosystème

### Alternatives

- [[DBeaver]] — Client SQL universel open-source : un seul outil pour Postgres, MySQL, Oracle, Mongo et 80+ bases.
- [[HeidiSQL]] — Client SQL léger pour Windows : MySQL/MariaDB, PostgreSQL, SQL Server et SQLite, gratuit et rapide.

### Compléments

- [[MySQL]] — SGBD relationnel open-source ultra-répandu, simple et éprouvé pour le web. — le moteur que l'outil administre et modélise

## Ressources

- Documentation — https://dev.mysql.com/doc/workbench/en/
- Dépôt — https://github.com/mysql/mysql-shell-plugins
- Article — https://blogs.oracle.com/mysql/introducing-mysql-workbench-26

## Voir aussi

- [[Bases de données]] — le hub du domaine
- [[Comparatif - Clients de bases de données]] — ce qui départage les clients du dossier
