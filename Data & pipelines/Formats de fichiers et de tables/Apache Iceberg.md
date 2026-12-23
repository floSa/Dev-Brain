---
role: brique
nom: Apache Iceberg
alias: [Iceberg, iceberg]
pitch: "Format de table ouvert pour le lakehouse : transactions ACID, time travel, évolution de schéma et de partitionnement au-dessus de fichiers Parquet / ORC / Avro sur stockage objet ; lu par tous les moteurs (Spark, Trino, Flink, DuckDB)."
categorie: data/format
famille: specification
licence_type: open-source
maturite: production
langage: Java
alternatives: ["[[Delta Lake]]"]
complements: ["[[dbt Core]]", "[[Airbyte]]", "[[Debezium]]", "[[Apache NiFi]]", "[[DataHub]]", "[[Trino]]"]
tags: [lakehouse, olap, schema-evolution, data-versioning]
url_docs: https://iceberg.apache.org/docs/latest/
url_repo: https://github.com/apache/iceberg
---

# Apache Iceberg

<!-- AUTO:BANDEAU:START -->
> Format de table ouvert pour le lakehouse : transactions ACID, time travel, évolution de schéma et de partitionnement au-dessus de fichiers Parquet / ORC / Avro sur stockage objet ; lu par tous les moteurs (Spark, Trino, Flink, DuckDB).

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Spécification Java | open-source | rien à exécuter | production | à jour · 2026-09-30 |
<!-- AUTO:BANDEAU:END -->

## Définition

Format de **table** ouvert, et non format de fichier : il pose une sémantique de table
au-dessus de fichiers déposés sur stockage objet. Les données vivent en Parquet, ORC ou
Avro ; à côté, une arborescence de métadonnées — snapshots, listes de manifests — décrit
l'état de la table à un instant donné. De cette indirection viennent les transactions ACID
par isolation de snapshots, le time travel, l'évolution de schéma, le partitionnement caché
et l'évolution de partitionnement. Iceberg n'exécute rien lui-même : il lui faut un moteur
pour lire ou écrire, et un catalogue pour suivre les métadonnées. Né chez Netflix ;
Databricks a racheté Tabular, fondé par ses créateurs, en 2024.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Tables analytiques sur data lake exigeant ACID, écrivains concurrents et time travel | Un simple fichier, sans besoin de sémantique de table → [[Parquet]] seul |
| Faire évoluer schéma **et** partitionnement sans réécrire ni casser l'historique | Upserts et CDC intensifs sur clés primaires en flux : Apache Hudi, hors brain, est taillé pour ça |
| Donner accès au même jeu de données à plusieurs moteurs, sans verrouillage propriétaire | Maison déjà 100 % Databricks / Spark sur [[Delta Lake]] : le format de table y est en place |
| Remplacer des tables Hive vieillissantes | Transactionnel ligne à ligne, OLTP → [[Postgres]] |
| | Le catalogue est une dépendance dure et un point de migration ; la promesse « ouvert » suppose des catalogues interopérables, et en pratique il peut lier à un fournisseur |
| | Snapshots et petits fichiers s'accumulent : compaction et expiration des snapshots sont une maintenance obligatoire, pas une option |

## Mise en œuvre

- Installation — bibliothèques par langage : cœur Java, PyIceberg, Rust, Go
- Point d'entrée — aucune API propre : un moteur ([[Spark]], Trino, [[Flink]], [[DuckDB]]) lit et écrit les tables
- Prérequis — un catalogue qui suit les métadonnées (REST catalog, AWS Glue, Hive Metastore, Nessie, Polaris) et un stockage objet (S3, [[MinIO]], HDFS ; MinIO est un projet archivé, voir sa fiche ; [[SeaweedFS]], [[Garage]] ou [[Ceph]] comme alternatives) ; vérifier quelle version de spec (v1 / v2 / v3) le moteur retenu supporte
- Exécution — rien à exécuter en propre : le calcul est celui du moteur, le stockage celui de l'objet
- Coût — gratuit, Apache-2.0 ; les catalogues managés (AWS Glue, Snowflake, Databricks) sont facturés

## Écosystème

### Alternatives

- [[Delta Lake]] — Format de table ouvert pour le lakehouse, sous la Linux Foundation : un journal de transactions `_delta_log` au-dessus de fichiers Parquet, ACID, time travel, MERGE, évolution de schéma et Change Data Feed ; implémentations Spark, Rust (delta-rs) et Delta Kernel en Apache-2.0, avec des fonctions d'optimisation propres à Databricks hors de l'open source. — le même besoin de table transactionnelle sur Parquet ; Delta naît autour de Spark et de Databricks, Iceberg se branche sur plusieurs catalogues (REST, Glue, Hive Metastore, Nessie, Polaris), et UniForm rend une table Delta lisible comme une table Iceberg. Apache Hudi, hors brain, est taillé pour les upserts et le CDC en flux.

### Compléments

- [[dbt Core]] — Transformation SQL par modèles versionnés : un SELECT par fichier, graphe déduit des ref(), tests, snapshots et matérialisations (vue, table, incrémental) exécutés dans le moteur ; v1 en Python (Apache-2.0), v2 réécrite en Rust (code Apache-2.0, distribution complète sous licence produit). — dbt-spark accepte `file_format: iceberg` ; la documentation dbt des catalogues Iceberg (`catalogs.yml`, dbt 1.10) détaille Snowflake, BigQuery, Databricks et DuckDB (ce dernier en dbt v2 seulement) et ne dit rien d'Iceberg pour Trino ni pour ClickHouse.
- [[Airbyte]] — Plateforme d'ingestion par catalogue de connecteurs : sources API, bases et fichiers vers entrepôts et lacs, synchronisations full refresh ou incrémentales (curseur ou CDC), interface, API et Connector Builder ; Elastic License 2.0 (source-available), déploiement Kubernetes. — destination « S3 Data Lake », certifiée mais en alpha.
- [[Debezium]] — Capture de changements (CDC) par le journal de transactions : événements par ligne (avant/après) depuis Postgres, MySQL, MariaDB, SQL Server, Oracle et MongoDB, via Kafka Connect, un serveur autonome sans Kafka ou un moteur Java embarqué (Apache-2.0). — cible par le puits communautaire de Debezium Server ; Apache Iceberg figure aussi parmi les intégrations de la page des utilisateurs de Debezium.
- [[Apache NiFi]] — Plateforme de flux de données à interface graphique : des centaines de processeurs (fichiers, SFTP, JDBC, MQTT, syslog, Kafka…) reliés par des files avec contre-pression, provenance de chaque donnée et livraison garantie ; Apache-2.0, JVM, sans broker. — destination par le processeur `PutIcebergRecord`.
- [[DataHub]] — Catalogue de métadonnées open source né chez LinkedIn : lignage table et colonne, glossaire, domaines, propriétaires, contrats de données et politiques d'accès, alimenté par recettes d'ingestion ou par événements ; Kafka, une base SQL et un moteur de recherche à héberger (Apache-2.0, offre commerciale DataHub Cloud). — source listée sur la page des intégrations, en bêta.
- [[Trino]] — Moteur de requête SQL distribué et fédéré, séparé du stockage : une requête interactive joint des tables Iceberg, Delta ou Hive et des bases (PostgreSQL, MySQL…) sans rien stocker lui-même ; Apache-2.0, coordinateur et workers en Java. — moteur SQL distribué qui lit et écrit les tables (MERGE compris) ; catalogue JDBC, REST, Nessie, Glue ou Hive.

## Ressources

- Documentation — https://iceberg.apache.org/docs/latest/
- Dépôt — https://github.com/apache/iceberg

## Voir aussi

- [[Partitionnement & layout de données]] — le partitionnement caché et la compaction que ce format automatise
- [[Architecture médaillon]] — le cadre où ces tables s'empilent en bronze / silver / gold
- [[Avro]] — le format des fichiers de métadonnées (manifests)
- [[Comparatif - Versionnage de données]] — le time travel d'une table face au versionnage de fichiers ou de dépôt
