# Index — DevBrain

> Document généré par `AI/scripts/build_index.py`. Ne pas éditer à la main.
> 1293 pages actives. Réservoir v1 (0 pages Wiki) : référence, non indexé.

## Briques — ce qu'on déploie ou importe

### automation/no-code
- **Activepieces** — Automatisation de workflows open source (cœur MIT, éditeur Activepieces) — éditeur visuel TypeScript, 200+ pièces, agents IA et serveurs MCP ; self-host Docker ou Activepieces Cloud, alternative à Zapier.
- **gumloop** — Plateforme SaaS d'automatisation no-code pilotée par l'IA (propriétaire, YC W24) — canvas drag-and-drop où chaque nœud peut porter de la logique IA pour bâtir agents et workflows ; entièrement managé, sans self-host.
- **n8n** — Plateforme d'automatisation de workflows fair-code (source-available, Sustainable Use License) — éditeur visuel de nœuds avec code custom et nœuds IA natifs, 400+ intégrations ; self-host ou n8n Cloud.
- **Windmill** — Plateforme développeur open source (AGPLv3, Windmill Labs) — transforme des scripts (Python, TS, Go, Bash…) en workflows, UIs et apps internes ; moteur d'exécution distribué très rapide, self-host ou Windmill Cloud, alternative à Temporal/Retool.
- **Zapier** — Plateforme SaaS d'automatisation no-code / iPaaS (propriétaire) — connecte 8000+ applications via des « Zaps » (déclencheur → actions), plus Tables, Interfaces et agents IA ; entièrement managé, sans self-host.

### compute/a-la-demande
- **Daytona** — Bacs à sable managés pour code généré par IA — kernel dédié, snapshots d'état et démarrage annoncé sous 90 ms ; passé closed-source en juin 2026, le dépôt public restant figé à la v0.190.0 et non maintenu.
- **E2B** — Bacs à sable pour code généré par IA (Apache-2.0) — microVM Firecracker démarrant en moins de 200 ms, pilotée par SDK Python et TypeScript ; cloud managé ou infrastructure auto-hébergée déployée par Terraform.
- **Modal** — Plateforme de calcul serverless Python-first (propriétaire) — décorateurs à la place des Dockerfiles, démarrage à froid sous la seconde et facturation à la seconde ; ses Sandboxes isolent le code d'agent par gVisor, avec GPU disponible à l'intérieur.
- **OpenSandbox** — Plateforme de bacs à sable pour agents d'IA (Apache-2.0, projet de l'Agentic AI Foundation) — une API unique pour créer des environnements isolés qui exécutent code, commandes, fichiers, navigateurs ou bureaux, sous Docker en local puis Kubernetes, avec runtimes à machine virtuelle, filtrage du réseau sortant et coffre d'identifiants.

### compute/distribue
- **Dask** — Calcul parallèle et distribué Python natif : collections imitant numpy et pandas (dask.array / dask.dataframe), exécutées en graphes de tâches paresseux, du portable au cluster.
- **Ray** — Moteur de calcul distribué Python (« AI compute engine ») : un runtime de tâches et d'acteurs scalant du laptop au cluster, surmonté de bibliothèques ML (Train, Tune, Serve, Data, RLlib).
- **Spark** — Moteur unifié de traitement de données à grande échelle (JVM) : SQL, DataFrames, streaming structuré et MLlib sur cluster, exécution en mémoire et API PySpark.

### compute/gpu
- **CuPy** — NumPy/SciPy sur GPU : tableau ndarray compatible drop-in exécuté sur CUDA/ROCm, pour accélérer le calcul numérique existant sans réécrire le code.

### data/bi
- **Apache Superset** — BI auto-hébergée Apache-2.0 tournée vers l'exploration : SQL Lab, constructeur de graphiques, tableaux de bord, droits par ligne, alertes et embedding sans édition payante ; exploitation plus lourde (base de métadonnées, Redis, Celery).
- **Metabase** — BI auto-hébergée orientée utilisateurs métier : questions sans code et SQL natif, tableaux de bord, alertes, en un seul conteneur Java ; AGPL-3.0 avec SSO avancé, droits par ligne et embedding complet réservés aux éditions payantes.

### data/catalogue
- **DataHub** — Catalogue de métadonnées open source né chez LinkedIn : lignage table et colonne, glossaire, domaines, propriétaires, contrats de données et politiques d'accès, alimenté par recettes d'ingestion ou par événements ; Kafka, une base SQL et un moteur de recherche à héberger (Apache-2.0, offre commerciale DataHub Cloud).
- **OpenLineage** — Spécification ouverte d'événements de lignage — jobs, runs, jeux de données et facettes, dont le lignage colonne — avec des clients Python, Java et Go et des intégrations Spark, Flink, dbt et Airflow ; un standard qu'un catalogue consomme, pas un catalogue (Apache-2.0, LF AI & Data).
- **OpenMetadata** — Catalogue de métadonnées open source : découverte, lignage table et colonne, glossaire, propriétaires, RBAC, tests de qualité et contrats de données sur plus de 130 connecteurs ; un serveur, une base SQL et un moteur de recherche à héberger (Apache-2.0, éditeur commercial Collate).

### data/eda
- **missingno** — Boîte à outils de visualisation des valeurs manquantes — matrice, barres, heatmap et dendrogramme de nullité pour repérer la structure des trous d'un jeu pandas.
- **sweetviz** — EDA visuelle en une ligne — rapport HTML auto-porté centré sur l'analyse d'une cible et la comparaison de deux jeux (train vs test, sous-groupes).
- **ydata-profiling** — Profiling EDA en une ligne — génère un rapport HTML exhaustif (types, distributions, manquants, corrélations, alertes) sur DataFrames pandas et Spark.

### data/fiabilite
- **DVC** — Versionnage de données et de modèles en ligne de commande, posé sur Git : des pointeurs `.dvc` dans le dépôt, le contenu dans un cache adressé par le hash et des remotes (S3 compatible, SSH, NAS), plus des pipelines reproductibles par `dvc repro` ; Apache-2.0, projet racheté par lakeFS en novembre 2025.
- **Great Expectations** — Cadre de validation de données en Python : des Expectations groupées en suites, exécutées par des Checkpoints sur des tables SQL, pandas ou Spark, avec rapports HTML Data Docs (GX Core, Apache-2.0) ; dépôt repris par Fivetran en 2026.
- **lakeFS** — Versionnage d'un dépôt d'objets à la manière de Git — branches, commits, merges atomiques, retour en arrière, hooks — au-dessus d'un stockage S3-compatible, sans copier les données ; serveur Go avec PostgreSQL, sous licence BSL 1.1 depuis la v1.87.0 (usage interne non modifié), édition libre limitée à un utilisateur.
- **pandera** — Validation de DataFrames en Python par schémas déclaratifs ou modèles typés (pandas, Polars, PySpark, Ibis) : checks vectorisés, validation paresseuse qui remonte toutes les erreurs, sans rapport ni historique (MIT).
- **Soda Core** — Vérification de la qualité des données par contrats YAML, exécutée en ligne de commande ou en Python sur PostgreSQL, Trino, DuckDB et une quinzaine d'autres sources ; licence Elastic 2.0 depuis la v4 (source-available), historique et alertes réservés à Soda Cloud.

### data/format
- **Apache Arrow** — Format colonnaire en mémoire et bibliothèques multi-langages pour échanger des données entre moteurs sans copie ni conversion : spécification, IPC, Flight, C++ et pyarrow (Apache-2.0).
- **Apache Iceberg** — Format de table ouvert pour le lakehouse : transactions ACID, time travel, évolution de schéma et de partitionnement au-dessus de fichiers Parquet / ORC / Avro sur stockage objet ; lu par tous les moteurs (Spark, Trino, Flink, DuckDB).
- **Avro** — Format de sérialisation orienté ligne avec schéma JSON embarqué : encodage binaire compact et évolution de schéma (compatibilité ascendante / descendante) ; pivot de l'échange de données et des messages Kafka.
- **Delta Lake** — Format de table ouvert pour le lakehouse, sous la Linux Foundation : un journal de transactions `_delta_log` au-dessus de fichiers Parquet, ACID, time travel, MERGE, évolution de schéma et Change Data Feed ; implémentations Spark, Rust (delta-rs) et Delta Kernel en Apache-2.0, avec des fonctions d'optimisation propres à Databricks hors de l'open source.
- **Parquet** — Format de fichier colonnaire sur disque : stockage par colonnes, encodage et compression par colonne, statistiques par row group pour le predicate / projection pushdown ; la lingua franca de l'analytique sur stockage objet.

### data/industrie
- **asyncua** — Bibliothèque Python asynchrone, client et serveur OPC UA : lecture, écriture, abonnements, méthodes, historique, chiffrement X.509 et import de NodeSet XML ; LGPL-3.0, noyau de mainteneurs réduit, alarmes serveur non implémentées et pub/sub minimal.
- **EMQX** — Broker MQTT 3.x et 5.0 en Erlang : cluster natif, règles et intégrations de données (Kafka, bases), authentification LDAP, JWT ou X.509, Prometheus natif ; BSL 1.1 depuis la 5.9 (source-available : un seul nœud gratuit en production, le cluster exige une licence commerciale).
- **Mosquitto** — Broker MQTT 3.1, 3.1.1 et 5.0 léger, écrit en C, sans clustering natif : bridges, TLS avec certificats clients, ACL et plugin Dynamic Security, plugin Sparkplug-aware non validé par le TCK ; EPL-2.0 ou EDL-1.0 sous la fondation Eclipse.
- **Node-RED** — Éditeur visuel de flux dans le navigateur, sur un runtime Node.js : nœuds MQTT, HTTP, TCP, WebSocket et Function livrés, des milliers de nœuds communautaires (OPC UA, Modbus, S7) sans revue de sécurité ; Apache-2.0 sous l'OpenJS Foundation, éditeur non protégé par défaut.
- **open62541** — Pile OPC UA client et serveur en C, cœur sans dépendance hors bibliothèque standard, de Linux à FreeRTOS et Zephyr : sécurité X.509 (mbedTLS ou OpenSSL), PubSub UADP et MQTT encore annoncé expérimental, serveur d'exemple certifié (profil Standard 2017, v1.4) ; MPL-2.0, support commercial chez o6 Automation.
- **Telegraf** — Agent de collecte en Go, binaire statique configuré en TOML : entrées OPC UA (interrogation et abonnements), Modbus, S7 et MQTT, sorties vers InfluxDB, PostgreSQL/TimescaleDB, Prometheus et Kafka ; MIT sous InfluxData, tampon disque encore expérimental.

### data/ingestion
- **Airbyte** — Plateforme d'ingestion par catalogue de connecteurs : sources API, bases et fichiers vers entrepôts et lacs, synchronisations full refresh ou incrémentales (curseur ou CDC), interface, API et Connector Builder ; Elastic License 2.0 (source-available), déploiement Kubernetes.
- **Apache NiFi** — Plateforme de flux de données à interface graphique : des centaines de processeurs (fichiers, SFTP, JDBC, MQTT, syslog, Kafka…) reliés par des files avec contre-pression, provenance de chaque donnée et livraison garantie ; Apache-2.0, JVM, sans broker.
- **Beats** — Agents de collecte légers en Go (Apache-2.0, x-pack sous Elastic License) — Filebeat, Metricbeat, Auditbeat… expédient logs et métriques vers Elasticsearch ou Logstash.
- **connectorx** — Charge des données d'une base SQL vers un DataFrame (pandas, Polars, Arrow) à vitesse maximale — moteur Rust zero-copy, copie unique source→destination.
- **Debezium** — Capture de changements (CDC) par le journal de transactions : événements par ligne (avant/après) depuis Postgres, MySQL, MariaDB, SQL Server, Oracle et MongoDB, via Kafka Connect, un serveur autonome sans Kafka ou un moteur Java embarqué (Apache-2.0).
- **dlt** — Bibliothèque Python d'ingestion : des générateurs Python deviennent des tables typées chargées dans DuckDB, Postgres, ClickHouse ou des fichiers, avec schéma inféré, état et curseurs incrémentaux stockés dans la destination, sans serveur (Apache-2.0).
- **Logstash** — Pipeline de collecte et de transformation de données côté serveur (Apache-2.0, x-pack sous Elastic License) — plugins d'entrée, de filtre et de sortie ; alimente Elasticsearch ou tout autre destinataire.

### data/messagerie
- **Celery** — File de tâches distribuée pour Python : des workers exécutent des fonctions asynchrones postées sur un broker (RabbitMQ, Redis, SQS), avec relances, planification (Beat) et enchaînements (canvas) ; au moins une fois, BSD-3-Clause.
- **Kafka** — Journal d'événements distribué, partitionné et répliqué : messages conservés et rejouables par offset, groupes de consommateurs, exactly-once de Kafka vers Kafka, Kafka Connect et Kafka Streams livrés ; KRaft sans ZooKeeper depuis la 4.0 (Apache-2.0).
- **NATS** — Serveur de messagerie en un seul binaire Go : pub/sub et requête/réponse en mémoire (Core NATS), persistance avec rejeu, key-value et object store (JetStream), MQTT 3.1.1 natif ; serveur Apache-2.0 sous la CNCF.
- **RabbitMQ** — Broker de messages à routage riche (exchanges, files, quorum queues Raft, streams en journal), AMQP 0-9-1 et 1.0 natifs, MQTT et STOMP par plugins ; MPL-2.0, copyright Broadcom, support communautaire limité à la dernière série.
- **Redpanda** — Broker compatible avec le protocole Kafka, en un seul binaire C++ sans JVM ni ZooKeeper ; dépôt public archivé en novembre 2026, versions suivantes sous licence propriétaire : gratuit jusqu'à 50 cœurs par organisation, interdit de l'offrir comme service de streaming ou de file, fonctions Enterprise (audit, RBAC, tiered storage, rééquilibrage continu) payantes.

### data/orchestration
- **Airflow** — Ordonnanceur de DAGs de référence : tâches définies en Python, planification cron et vaste écosystème de connecteurs ; le standard historique de l'orchestration data.
- **Dagster** — Orchestrateur orienté assets : on déclare les données à produire (software-defined assets) et non que les tâches ; lignage, typage et tests de données intégrés.
- **Kestra** — Orchestrateur déclaratif : workflows en YAML, moteur JVM event-driven ; la logique d'orchestration est découplée du langage des tâches.
- **Mage** — Orchestrateur ELT hybride low-code : pipelines assemblés par blocs dans une UI type notebook, de l'ingestion à la transformation.
- **Prefect** — Orchestrateur Python natif : des décorateurs transforment fonctions en flows et tasks ; workflows dynamiques et résilients, sans DAG statique à déclarer.
- **Temporal** — Moteur de workflows durables : le code applicatif (Go, Java, Python, TypeScript…) s'exécute de façon résiliente, l'état est persisté à chaque étape et reprend automatiquement après panne, retry ou redémarrage.

### data/parsing
- **Docling** — Bibliothèque de conversion de documents d'IBM Research : compréhension fine de la mise en page et des tableaux (PDF, DOCX, PPTX…), export Markdown / HTML / JSON et intégrations gen AI ; modèles légers exécutables en local.
- **docTR** — Bibliothèque OCR de bout en bout de Mindee, sur PyTorch — pipeline détection de texte (DBNet, LinkNet) puis reconnaissance (CRNN, SAR) avec modèles pré-entraînés, et depuis la 1.1.0 analyse de mise en page, structure de tableaux et exports Markdown ; l'OCR open-source clé en main pour documents.
- **EasyOCR** — Bibliothèque OCR Python de Jaided AI, sous Apache 2.0 : détection CRAFT puis reconnaissance CRNN sur plus de 80 langues, en quelques lignes et sur PyTorch ; texte et boîtes seulement, sans mise en page ni tableaux, dernière release en septembre 2024.
- **Indra OCR** — OCR de Datalab pour processeur seul : un paquet de petits réseaux ONNX (reconnaisseur latin d'environ 1,25 million de paramètres, 76 Mo au total) qui lit PDF et images en Markdown ou JSON avec boîtes, étiquettes de blocs et ordre de lecture ; code Apache-2.0, poids OpenRAIL-M modifiée (gratuit sous 20 M$ de revenu ou de financement), sans PyTorch ni GPU.
- **LiteParse** — Parseur de documents local de LlamaIndex (Apache-2.0, cœur Rust) : texte positionné, Markdown et JSON à boîtes englobantes depuis PDF, Office et images, OCR sélectif sur CPU ; liaisons Python, Node et WASM.
- **LlamaParse** — Service managé de parsing de documents (LlamaCloud) : extraction agentique par LLM des PDF complexes, tableaux et schémas vers du Markdown propre prêt pour le RAG ; API à crédits, non open-source.
- **Marker** — Convertisseur PDF (et Office, images) → Markdown / JSON / HTML rapide et précis, bâti sur les modèles OCR Surya ; pipeline vision multi-étapes orienté RAG, code GPL et poids de modèles à licence restreinte.
- **MinerU** — Extracteur de documents d'OpenDataLab vers Markdown, HTML, LaTeX et JSON : quatre niveaux de qualité, du traitement natif sur CPU jusqu'à un modèle vision-langage de 1,2 milliard de paramètres ; licence propre (Apache 2.0 plus conditions, seuils à 100 M d'utilisateurs ou 20 M$ de revenu mensuel), version 4.0 incompatible avec la 3.x.
- **olmOCR** — Toolkit d'Ai2 qui convertit PDF et images en Markdown avec un modèle vision-langage de 7 milliards de paramètres affiné pour l'OCR : tableaux, équations et ordre de lecture, traitement en lot sur GPU via vLLM ; code et poids Apache 2.0, GPU obligatoire.
- **OpenDataLoader PDF** — Parseur PDF Java sous Apache 2.0 orienté données AI-ready : sortie déterministe en JSON à bounding boxes, Markdown et HTML avec ordre de lecture XY-Cut++, plus l'auto-tagging d'un PDF non balisé en Tagged PDF ; mode hybride optionnel qui route les pages complexes vers un backend IA.
- **PaddleOCR** — Boîte à outils OCR et parsing de documents de Baidu (PaddlePaddle) : pipeline détection-reconnaissance PP-OCRv6 sur des dizaines de langues, PP-StructureV3 pour tableaux, formules et mise en page, et modèle vision-langage PaddleOCR-VL de 0,9 milliard de paramètres ; Apache 2.0, CPU ou GPU.
- **pdf-inspector** — Bibliothèque et CLI Rust qui classent un PDF (texte natif, scanné, mixte) en quelques dizaines de millisecondes et en extraient le texte positionné vers du Markdown, pour ne router vers l'OCR que les pages qui en ont besoin ; bindings Python, Node et WASM.
- **pdfminer.six** — Bibliothèque Python pure sous MIT qui analyse la mise en page d'un PDF (caractères, mots, lignes, boîtes via LAParams) et en extrait texte et positions ; base de pdfplumber, lecture seule, sans OCR, lente et à maintenance ralentie.
- **pdfplumber** — Extraction de texte et de tableaux PDF avec accès détaillé à chaque objet (caractères, lignes, rectangles), bâtie sur pdfminer.six ; extraction de tableaux configurable et débogage visuel, licence MIT.
- **PyMuPDF** — Binding Python de MuPDF (moteur C) : extraction et manipulation de PDF très rapides — texte, images, tableaux, annotations, rendu — avec accès bas niveau au modèle objet PDF ; licence AGPL ou commerciale.
- **pypdf** — Bibliothèque Python pure sous BSD-3 pour lire, fusionner, découper, chiffrer, annoter et remplir des PDF, avec extraction de texte (modes plain et layout) ; aucune dépendance obligatoire, ni OCR ni rendu d'image.
- **pypdfium2** — Binding Python de PDFium, le moteur PDF de Chromium : rendu de pages en image, extraction de texte, objets de page et CLI, en roues précompilées et sous licence permissive (Apache 2.0 ou BSD-3) ; rapide, mais PDFium n'est pas thread-safe et aucune analyse de mise en page.
- **Surya** — Boîte à outils OCR de Datalab à base d'un modèle vision-langage de 650 millions de paramètres : texte, mise en page avec ordre de lecture et tableaux d'une page en plus de 90 langues ; code Apache-2.0, poids sous OpenRAIL-M modifiée (gratuit sous 5 M$ de revenu ou de financement), servi par vLLM ou llama.cpp.
- **Tesseract** — Moteur OCR historique en C++ sous Apache 2.0 : reconnaissance par réseau LSTM sur plus de 100 langues, sorties texte, hOCR, TSV, ALTO et PDF cherchable ; CPU seul, sans framework de deep learning, mais sensible à la qualité de l'image et sans analyse de tableaux.
- **Unstructured** — Boîte à outils ETL open-source pour documents : partitionne plus de 60 formats (PDF, Office, HTML, e-mails, images) en éléments structurés et typés (titres, paragraphes, tableaux, listes) prêts à chunker et embarquer pour le RAG.

### data/scraping
- **changedetection.io** — Surveillance auto-hébergée des changements de pages web (Apache-2.0, Python) : sélecteurs CSS, XPath ou JSONPath, navigateur headless en option, diff et notifications ; signale qu'un contenu a changé, ne crawle pas un site.
- **cloudscraper** — Module Python qui contourne la page anti-bot « I'm Under Attack » de Cloudflare en résolvant ses défis JavaScript, par-dessus l'API de requests.
- **Crawlee** — Framework de crawling d'Apify (Node.js et Python) à API unifiée HTTP + navigateur (Playwright/Puppeteer) : rotation de proxys, anti-fingerprint, autoscaling et file d'URLs persistante.
- **curl_cffi** — Client HTTP Python (binding curl-impersonate) qui imite l'empreinte TLS/JA3 et HTTP/2 d'un vrai navigateur — passe les anti-bots qui filtrent sur le fingerprint, avec une API façon requests.
- **Firecrawl** — API de scraping qui transforme un site entier en Markdown prêt pour LLM (scrape, crawl, extraction structurée) — open source AGPL, self-host ou cloud managé.
- **Maxun** — Plateforme no-code open source d'extraction web : on enregistre ses actions dans le navigateur pour créer des robots réutilisables qui transforment un site en API ou tableur, self-host.
- **minim** — Bibliothèque Python d'interfaces vers les API musicales (Discogs, iTunes, Qobuz, Spotify, TIDAL, Deezer, Musixmatch) : récupération de métadonnées et tagging audio semi-automatisé.
- **Obscura** — Navigateur headless écrit en Rust (Apache-2.0) pour agents et extraction web — exécute le JavaScript avec V8, sans processus Chromium, et se pilote par Puppeteer, Playwright (CDP), en ligne de commande ou en serveur MCP.
- **Playwright** — Automatisation de navigateur headless (Chromium, Firefox, WebKit) via une API unique : exécute le JavaScript des pages, persiste l'état de session (cookies, storage) et attend le rendu automatiquement.
- **Scrapling** — Framework de scraping Python adaptatif et furtif : les sélecteurs se re-localisent seuls quand la page change, fetchers anti-bot intégrés (Cloudflare) et API façon BeautifulSoup.
- **Scrapy** — Framework Python mature de crawling à grande échelle : spiders, pipelines, middlewares et requêtes asynchrones — la référence historique du scraping structuré en production.
- **selectolax** — Parseur HTML5 ultra-rapide en Python (binding C Lexbor/Modest) avec sélecteurs CSS — un ordre de grandeur plus rapide que BeautifulSoup pour extraire des données de gros volumes de pages.

### data/streaming
- **Flink** — Moteur de traitement de flux stateful et distribué : exactly-once par checkpointing, sémantique d'event-time avec watermarks, API DataStream / Table / SQL et PyFlink ; traitement unifié flux et batch.

### data/synthetique
- **Faker** — Génère des données factices réalistes en Python — noms, adresses, emails, textes, dates — via un système de providers et des dizaines de locales ; le standard pour peupler tests, fixtures et démos.
- **Mimesis** — Générateur de données factices Python rapide et entièrement typé — providers et schémas déclaratifs, dizaines de locales ; nettement plus rapide que Faker, pensé pour de gros volumes de données de test.
- **SDV** — Génère des données tabulaires synthétiques en apprenant la distribution du réel — synthétiseurs statistiques (GaussianCopula) et profonds (CTGAN, TVAE) pour table unique, multi-tables relationnelles ou séquentielles, avec rapports de qualité ; licence source-available (BSL).

### data/tableau
- **Modin** — Accélère pandas sans réécriture : `import modin.pandas as pd` parallélise les opérations sur tous les cœurs, avec backends Ray, Dask ou unidist/MPI.
- **numpy** — Socle du calcul numérique Python : tableau N-dimensionnel (ndarray) contigu et opérations vectorisées en C ; la fondation de pandas, scikit-learn et tout l'écosystème scientifique.
- **pandas** — DataFrames Python de référence : Series/DataFrame en mémoire, indexation riche, group-by, jointures et séries temporelles ; le pivot de l'écosystème data Python.
- **Polars** — DataFrames haute performance écrits en Rust sur Apache Arrow : API lazy avec optimiseur de requêtes, exécution multi-thread et moteur streaming out-of-core.
- **xarray** — Tableaux N-dimensionnels étiquetés : ajoute dimensions, coordonnées et attributs au-dessus de numpy — le pandas des données multidimensionnelles (NetCDF, climat, géospatial).

### data/transformation
- **dbt Core** — Transformation SQL par modèles versionnés : un SELECT par fichier, graphe déduit des ref(), tests, snapshots et matérialisations (vue, table, incrémental) exécutés dans le moteur ; v1 en Python (Apache-2.0), v2 réécrite en Rust (code Apache-2.0, distribution complète sous licence produit).
- **SQLMesh** — Framework de transformation SQL à environnements virtuels : plan/apply sur des modèles versionnés, lignage au niveau colonne, exécution incrémentale par intervalles suivis et audits (Apache-2.0, Python) ; sous gouvernance Linux Foundation depuis mars 2026 après le rachat de Tobiko par Fivetran.

### data/viz
- **altair** — Visualisation déclarative fondée sur Vega-Lite : on décrit la correspondance données → encodages, le rendu interactif est généré.
- **bokeh** — Visualisation interactive pour le navigateur, du graphique au dashboard, avec un serveur Bokeh pour le streaming et les grands volumes.
- **matplotlib** — Socle de la visualisation Python : API impérative bas niveau pour des graphiques statiques entièrement contrôlables (PNG/SVG/PDF), base de presque tout l'écosystème viz.
- **plotly** — Visualisation interactive pour le web (zoom, survol, 3D) via plotly.js ; API haut niveau Plotly Express et socle des apps Dash.
- **seaborn** — Surcouche statistique de matplotlib : graphiques soignés en une ligne (distributions, relations, catégories) directement depuis un DataFrame pandas.

### database/admin
- **DataGrip** — IDE bases de données de JetBrains : complétion SQL intelligente, refactoring et navigation multi-moteurs.
- **DBeaver** — Client SQL universel open-source : un seul outil pour Postgres, MySQL, Oracle, Mongo et 80+ bases.
- **HeidiSQL** — Client SQL léger pour Windows : MySQL/MariaDB, PostgreSQL, SQL Server et SQLite, gratuit et rapide.
- **MongoDB Compass** — Client graphique officiel de MongoDB : exploration de documents, requêtes visuelles et analyse de schéma.
- **MySQL Workbench** — Outil graphique officiel MySQL d'Oracle : modélisation, requêtes SQL et administration du serveur.
- **pgAdmin** — Console d'administration web officielle de PostgreSQL : gestion, requêtes et supervision du serveur.
- **Redis Insight** — Client graphique officiel de Redis : exploration des clés, profiling et workbench pour modules (JSON, Search).

### database/analytique
- **ClickHouse** — SGBD colonnes distribué pour l'analytique temps réel : agrégations massives à très faible latence.
- **DuckDB** — Base analytique colonnes embarquée — le « SQLite de l'OLAP », SQL local sans serveur.
- **Trino** — Moteur de requête SQL distribué et fédéré, séparé du stockage : une requête interactive joint des tables Iceberg, Delta ou Hive et des bases (PostgreSQL, MySQL…) sans rien stocker lui-même ; Apache-2.0, coordinateur et workers en Java.

### database/cle-valeur
- **Apache Cassandra** — Base NoSQL wide-column distribuée, sans maître : écritures massives et haute dispo multi-datacenter.
- **Redis** — Store clé-valeur en mémoire ultra-rapide : cache, sessions, files et broker pub/sub.

### database/document
- **MongoDB** — Base NoSQL orientée documents (BSON/JSON) : schéma souple et scale horizontal natif par sharding.

### database/driver
- **ADBC** — Standard d'accès aux bases nativement Arrow (Arrow Database Connectivity) — l'équivalent colonnaire d'ODBC/JDBC : un jeu de drivers qui renvoient directement des données Arrow.
- **psycopg2** — Adaptateur PostgreSQL de référence pour Python (LGPL) — implémentation DB-API 2.0 en C au-dessus de libpq, sûre et performante ; figé en fonctionnalités, successeur psycopg 3.

### database/graphe
- **Apache AGE** — Extension PostgreSQL qui ajoute un graphe de propriétés interrogé en openCypher depuis SQL (Apache-2.0, projet de premier niveau de l'ASF) — aucune base de plus à opérer, mais pas de bibliothèque d'algorithmes ni de scale-out propre.
- **ArangoDB** — Base multi-modèle (documents, graphes, clé-valeur, recherche) interrogée en AQL (C++, BSL 1.1) — cluster complet, mais binaires Community limités à un usage interne sous 100 Go de données, licence commerciale au-delà.
- **Dgraph** — Base de graphes distribuée en Go (Apache-2.0) — sharding par prédicat, Raft, DQL et GraphQL natif ; reprise par Istari Digital en 2025, sans offre managée ni Cypher, et à la gouvernance encore fragile.
- **JanusGraph** — Couche de graphe Java au-dessus de Cassandra, ScyllaDB ou HBase et d'un index Elasticsearch ou Solr (Apache-2.0, Linux Foundation) — Gremlin, milliards de sommets ; trois composants à opérer, et aucune version stable depuis novembre 2024.
- **Memgraph** — Base de graphes en mémoire, compatible Cypher et Bolt (C++, BSL 1.1) — temps réel et flux Kafka, mono-nœud ; haute disponibilité automatique, RBAC et SSO réservés à l'édition Enterprise.
- **Nebula Graph** — Base de graphes distribuée nativement (Apache-2.0, C++, Raft) pour jeux de données massifs — l'édition Community est figée sur la 3.8.0 de mai 2024, l'évolution passe par l'édition Enterprise, fermée.
- **Neo4j** — SGBD de graphes natif, référence du modèle propriété-graphe et de Cypher — Community en GPLv3 et mono-instance, cluster et sauvegarde en ligne réservés à Enterprise (licence commerciale).

### database/migration
- **Alembic** — Outil de migrations de schéma pour SQLAlchemy : scripts versionnés, autogénération du diff et exécution séquentielle.
- **Flyway** — Migrations de base de données SQL-first par Redgate : versionnées, simples, intégrées au build.
- **Liquibase** — Outil de migration de schéma piloté par changelog (XML/YAML/JSON/SQL), multi-SGBD et orienté CI/CD.

### database/orm
- **Prisma** — ORM TypeScript nouvelle génération : schéma déclaratif, client typé et migrations générées.
- **SQLAlchemy** — Toolkit SQL et ORM Python de référence : couche Core d'expression SQL + ORM Data Mapper, entièrement typé depuis la 2.0.
- **SQLModel** — Une couche fine au-dessus de Pydantic et SQLAlchemy : une seule classe typée sert à la fois de modèle de validation et de table ORM, taillée pour FastAPI.

### database/rdf
- **Apache Jena** — Framework Java pour le web sémantique et serveur SPARQL Fuseki (Apache-2.0) — base RDF transactionnelle TDB2 sur une machine, raisonneurs RDFS et OWL partiels, validation SHACL ; pas de cluster décrit.
- **Fluree** — Base de graphes RDF en Rust, sous licence BUSL-1.1 — SPARQL, JSON-LD et openCypher, historique interrogeable, SHACL, raisonnement jusqu'à OWL 2 RL ; version 4 récente, et interdit d'en faire un service de base de données.
- **LinkML** — Langage de modélisation en YAML et sa boîte à outils Python (Apache-2.0) — un schéma unique génère JSON Schema, SHACL, OWL, ShEx, Pydantic ou SQL, et valide des données JSON, RDF ou TSV.
- **neosemantics** — Plugin Neo4j (Apache-2.0, projet Neo4j Labs expérimental) qui importe et exporte du RDF depuis un graphe de propriétés — validation SHACL, import d'ontologies et de taxonomies, inférence de base ; Community et Enterprise auto-hébergés, pas Aura.
- **Ontop** — Plateforme Java qui expose des bases relationnelles comme un graphe RDF virtuel (Apache-2.0) — requêtes SPARQL traduites en SQL, mappings R2RML, ontologie OWL 2 QL ; les données restent dans la base d'origine.
- **Owlready2** — Module Python de programmation orientée ontologie (LGPL-3.0) — charge une ontologie OWL 2 comme des objets Python, raisonne avec HermiT ou Pellet (Java requis), stocke dans un quadstore SQLite ; dépôt hébergé sur Bitbucket.
- **Oxigraph** — Base RDF et SPARQL en Rust sur RocksDB (Apache-2.0 ou MIT) — serveur en un binaire, bibliothèque Rust et paquet Python ; mono-nœud, sans SHACL ni raisonnement annoncés.
- **Protégé** — Éditeur d'ontologies OWL 2 à interface graphique, en Java (BSD-2-Clause) — classes, propriétés, requêtes DL, raisonneur HermiT intégré, plugins ; WebProtégé est sa version collaborative en ligne.
- **pySHACL** — Validateur SHACL en Python pur (Apache-2.0), construit sur rdflib — vérifie un graphe RDF contre ses formes, en ligne de commande, en API ou en service HTTP ; peut développer le graphe par RDFS ou OWL-RL avant de valider.
- **QLever** — Moteur SPARQL en C++ conçu pour de très grands graphes sur une seule machine (Apache-2.0) — SPARQL 1.1 complet, recherche textuelle, requêtes spatiales ; indexation préalable, sans SHACL ni raisonnement annoncés.
- **RDF4J** — Framework Java pour RDF et SPARQL (BSD-3-Clause, Eclipse) — magasins mémoire et natif, serveur et Workbench à déployer dans Tomcat ou Jetty, validation SHACL à chaque transaction ; mono-nœud.
- **rdflib** — Bibliothèque Python pour manipuler du RDF (BSD-3-Clause) — lit et écrit Turtle, JSON-LD et RDF/XML, interroge en SPARQL 1.1 (requêtes et mises à jour), graphe en mémoire ou persistant ; ce n'est pas un serveur.
- **Virtuoso Open Source** — Base multi-modèle (relationnel, graphe RDF, documents) et serveur HTTP en C (GPLv2) — SPARQL et Linked Data, inférence de base (sous-classes, owl:sameAs) ; cluster et réplication réservés à l'édition commerciale.

### database/recherche
- **Apache Solr** — Plateforme de recherche Apache (Apache-2.0) bâtie sur Lucene — full-text, vectoriel et géospatial, distribuée par SolrCloud (réplication, bascule automatique).
- **bm25s** — Implémentation BM25 ultra-rapide en Python (matrices creuses SciPy) — scores pré-calculés à l'indexation, requêtes en millisecondes, des ordres de grandeur plus vite que rank-bm25, avec index sauvegardable et rechargeable en mémoire-mappée.
- **Elasticsearch** — Moteur de recherche et d'analytique distribué : indexation full-text et logs à grande échelle.
- **Lucene** — Bibliothèque Java de recherche plein texte (Apache-2.0) — le moteur d'indexation sous Elasticsearch et Solr ; index inversé et HNSW natifs, à embarquer dans une application JVM.
- **Marqo** — Moteur de recherche vectorielle end-to-end (Apache-2.0) qui gère lui-même l'inférence des embeddings texte et image via une seule API — projet open-source déprécié, pivoté vers une plateforme commerciale de recherche e-commerce.
- **Meilisearch** — Moteur de recherche instantané en Rust — full-text tolérant aux fautes de frappe, sémantique et hybride derrière une API REST ; édition communautaire MIT, sharding réservé à l'édition Enterprise.
- **OpenSearch** — Moteur de recherche et d'analytique distribué (Apache-2.0) — fork d'Elasticsearch 7.10.2 : full-text, k-NN et recherche hybride, visualisé dans OpenSearch Dashboards.
- **rank-bm25** — Implémentation Python pure des algorithmes BM25 (Okapi, BM25L, BM25+) pour le classement lexical de documents — minimale, sans index ni dépendance, idéale pour prototyper un retrieval sparse.
- **txtai** — Base d'embeddings tout-en-un en Python (Apache-2.0, NeuML) — recherche sémantique, SQL et graphe sur un même index, plus orchestration de workflows LLM ; du notebook embarqué à l'API FastAPI.
- **Typesense** — Moteur de recherche tolérant aux fautes de frappe (GPL-3.0, C++) — index en mémoire pour du search-as-you-type sous 50 ms, avec recherche vectorielle HNSW et hybride ; alternative ouverte à Algolia.
- **Vespa** — Plateforme de recherche et de serving IA (Apache-2.0) — combine full-text, recherche vectorielle et ranking par modèles ML dans un même moteur distribué, à l'échelle du milliard de documents et sous 100 ms.

### database/relationnel
- **CockroachDB** — Relationnel distribué (NewSQL) compatible Postgres : scale horizontal et forte cohérence multi-région.
- **MariaDB** — Fork communautaire de MySQL, 100 % open-source, gouvernance indépendante d'Oracle.
- **Microsoft SQL Server** — SGBD d'entreprise Microsoft, intégré à l'écosystème .NET/Azure, T-SQL et outillage riche.
- **MySQL** — SGBD relationnel open-source ultra-répandu, simple et éprouvé pour le web.
- **Postgres** — SGBD relationnel-objet open-source avancé : très extensible, standard de fait du backend moderne.
- **SQLite** — Moteur relationnel embarqué, sans serveur — une base = un fichier, zéro administration.

### database/series-temporelles
- **InfluxDB** — SGBD de séries temporelles pensé métriques et IoT : ingestion haut débit, rétention et requêtes par fenêtres temporelles.
- **TimescaleDB** — Extension Postgres qui transforme une table en hypertable temporelle — du temporel en restant en SQL/Postgres.

### database/vecteur
- **Annoy** — Bibliothèque ANN de Spotify, index sur disque mmap — simple et stable, désormais en mode maintenance.
- **Chroma** — Base vectorielle légère et embarquée, du notebook au serveur — l'option la plus simple pour prototyper un RAG.
- **Faiss** — Bibliothèque ANN de référence (Meta), index en mémoire CPU/GPU — le moteur derrière beaucoup de vector stores.
- **hnswlib** — Implémentation HNSW C++/Python header-only — rapide, minimale, faite pour embarquer l'ANN dans une app.
- **LanceDB** — Base vectorielle embarquée et multimodale écrite en Rust sur le format colonnaire Lance — du notebook au lakehouse sur stockage objet, sans serveur à gérer.
- **LEANN** — Index vectoriel en bibliothèque Python qui ne stocke pas les embeddings mais les recalcule à la recherche sur un graphe élagué : un index bien plus petit pour du RAG sur poste personnel ; MIT.
- **Milvus** — Base vectorielle distribuée costaude, pour gros volumes (multi-index HNSW/IVF/DiskANN).
- **pgvector** — Extension Postgres qui ajoute le type vector — idéale quand du Postgres est déjà en place.
- **Pinecone** — Base vectorielle 100 % managée et serverless — zéro infra à gérer, scaling automatique, propriétaire.
- **Qdrant** — Base vectorielle en Rust, ultra-rapide, filtrage payload puissant, self-host simple.
- **ScaNN** — Bibliothèque ANN de Google à quantification anisotrope — débit/rappel à l'état de l'art sur gros volumes.
- **Weaviate** — Base vectorielle orientée production, recherche hybride dense+BM25, self-host ou managé.

### design/diagramme
- **Archify** — Skill d'agent IA (MIT, JavaScript) pour diagrammes d'architecture : l'agent produit une IR JSON typée, compilée de façon déterministe en HTML autonome validé, avec exports SVG/PNG/WebM.
- **D2** — Outil en ligne de commande (MPL-2.0, Go) qui transforme un langage de description de diagrammes en SVG, PNG, PDF, GIF ou PPTX, avec thèmes, plusieurs moteurs de placement, rendu au trait de crayon et animations — mais le langage lui est propre, aucune forge ne le rend nativement, et le moteur TALA est un module à part.
- **draw.io** — Éditeur de diagrammes GUI open-source (Apache-2.0, JavaScript) : flowcharts, UML, réseaux, org-charts, BPMN… ; app web ou desktop, stockage sur ton drive, export multi-format, embarquable.
- **Excalidraw** — Whiteboard open-source (MIT) au style croquis à main levée : esquisser vite une architecture ou un schéma, collaboration temps réel, export PNG/SVG, s'intègre à Obsidian.
- **FossFLOW** — Application web open-source (Unlicense, bâtie sur Isoflow) pour des diagrammes d'infrastructure isométriques 3D : PWA locale dans le navigateur, icônes AWS/Azure/GCP/K8s, export JSON.
- **GitDiagram** — Service web open-source (MIT, TypeScript) qui génère par LLM un diagramme d'architecture interactif d'un dépôt GitHub depuis son URL : composants liés au code, export PNG/Mermaid, serveur MCP pour les agents.
- **Kroki** — Serveur HTTP (MIT, Java) à héberger qui donne une seule API pour rendre une vingtaine de langages de diagrammes — PlantUML, Mermaid, D2, GraphViz, BPMN, Excalidraw, DBML, Vega — en SVG ou PNG, par une URL ou une requête POST — mais les langages tournent dans des conteneurs compagnons, et l'instance publique kroki.io reçoit vos sources si on la préfère à la sienne.
- **LikeC4** — Outil en ligne de commande (MIT, TypeScript) : décrire une architecture logicielle dans un langage de modélisation inspiré du modèle C4, puis en tirer des vues interactives, un site statique et des exports PNG, Mermaid, D2 ou draw.io.
- **Mermaid** — Diagram-as-code open-source (MIT, JavaScript) : décrire flowcharts, séquence, ERD, Gantt… en texte type markdown, versionnable et rendu nativement par GitHub et Obsidian.
- **PlantUML** — Outil Java (licences au choix : GPL, LGPL, Apache, EPL ou MIT) qui dessine des diagrammes UML et plus de vingt types — séquence, classes, activité, états, Gantt, carte mentale, JSON, YAML — à partir d'une description textuelle, en ligne de commande, en bibliothèque ou compilé pour le navigateur — mais GitHub ne les rend pas nativement, il faut une extension de navigateur ou un rendu en amont.

### design/ui
- **Figma** — Plateforme de design d'interface et de prototypage collaboratif (propriétaire, freemium) : design temps réel multi-utilisateurs, prototypes interactifs, dev mode ; l'outil de référence du design produit.
- **Penpot** — Alternative open-source (MPL-2.0) et self-hostable à Figma : design d'interface et prototypage collaboratifs basés sur des standards web (SVG), déployable on-prem — pertinent quand la souveraineté des données compte.

### devops/ci
- **Argo CD** — Contrôleur GitOps pour Kubernetes : compare en continu un dépôt Git à l'état du cluster et le réconcilie (Apache-2.0, Go, CNCF diplômé).
- **Forgejo** — Forge Git légère issue du fork de Gitea (GPL-3.0-or-later depuis la v9, Go, gouvernance liée à l'association Codeberg e.V.) : dépôts, revues, registres de paquets et Forgejo Actions, dont la syntaxe s'inspire de celle de GitHub Actions sans en être une copie.
- **GitHub Actions** — CI/CD intégrée à GitHub : workflows YAML déclenchés sur événements du dépôt, runners hébergés ou auto-hébergés, large marketplace d'actions.
- **GitLab CE** — Forge Git complète en édition Community (cœur MIT, dossier ee/ propriétaire) : dépôts, revues, CI/CD, registre de conteneurs et de paquets — lourde à exploiter (PostgreSQL, Redis, Gitaly, 8 vCPU et 16 Go conseillés) ; approbations obligatoires et SAST avancé réservés aux éditions payantes.
- **Jenkins** — Serveur d'automatisation historique (MIT, Java) : pipelines en Jenkinsfile Groovy, agents permanents ou éphémères, plus de 2 000 plugins — mais chaque plugin est du code tiers à patcher, avec un avis de sécurité sur les plugins presque chaque mois.
- **Woodpecker CI** — CI légère pilotée par une forge (Apache-2.0, Go, fork de Drone 0.8) : chaque étape tourne dans un conteneur, environ 100 Mo de RAM pour le serveur, Forgejo, Gitea, GitLab, GitHub et Bitbucket comme forges — pas d'authentification propre, les comptes viennent de la forge.

### devops/conteneur
- **Docker** — Conteneurisation standard : packaging d'applications en images OCI reproductibles, isolées et portables d'un environnement à l'autre.
- **Docker Compose** — Décrit une pile multi-conteneurs dans un fichier compose.yaml et la lance d'une commande (Apache-2.0, Go) — sur un seul hôte : ni multi-nœuds, ni autoscaling.
- **Harbor** — Registre d'images OCI complet (Apache-2.0, Go, CNCF gradué) : projets avec droits et quotas, SSO LDAP et OIDC, réplication et proxy cache vers d'autres registres, scan Trivy, signatures Cosign et Notation — lourd à exploiter (PostgreSQL, un cache Redis ou Valkey, 4 Go de RAM au minimum, installateur hors ligne de 700 Mo).
- **Helm** — Gestionnaire de paquets de Kubernetes : un chart décrit, versionne et installe un ensemble de ressources (Apache-2.0, Go, CNCF diplômé).
- **k3s** — Distribution Kubernetes certifiée en un binaire de moins de 100 Mo (Apache-2.0, Go, SUSE) — Traefik, CoreDNS et stockage local livrés, SQLite ou etcd embarqué, air-gap pris en charge ; le chemin le plus court vers Kubernetes on-prem.
- **Kubernetes** — Orchestrateur de conteneurs de référence (Apache-2.0, Go, CNCF) — déploie, replace, met à l'échelle et met à jour des applications sur un parc de machines ; réseau, stockage et ingress restent à choisir et à exploiter.
- **Podman** — Moteur de conteneurs sans démon et rootless par défaut (Apache-2.0, Go), compatible OCI et API Docker — `podman compose` exécute un `compose.yaml`.
- **Zot** — Registre OCI léger en un seul binaire (Apache-2.0, Go, CNCF sandbox) : stockage sur disque ou S3 compatible, sans base de données externe, synchronisation et miroir à la demande, scan Trivy embarqué ; interface et recherche en extensions, contrôle d'accès par dépôt et non par projet.

### devops/infrastructure
- **Ansible** — Gestion de configuration sans agent (ansible-core en GPL-3.0-or-later, Python, Red Hat/IBM) : des playbooks YAML exécutés depuis un nœud de contrôle par SSH sur des machines qui n'ont besoin que de Python — idempotent module par module, sans état ni détection de dérive ; l'offre payante est Ansible Automation Platform, pas l'outil.
- **OpenTofu** — Provisionnement d'infrastructure déclaratif avec un état (MPL-2.0, Go, fork de Terraform 1.5 sous la Linux Foundation, CNCF sandbox) : des fichiers HCL, un plan avant chaque changement, des fournisseurs pour VMware, Proxmox, libvirt, Kubernetes ; chiffrement d'état natif, miroir de fournisseurs pour le réseau fermé — Terraform, lui, est sous BUSL depuis 2023.
- **Proxmox VE** — Hyperviseur libre prêt à installer (AGPL-3.0, sur base Debian) : machines virtuelles KVM et conteneurs LXC pilotés depuis le navigateur, avec instantanés, sauvegardes, cluster, haute disponibilité, ZFS et Ceph intégrés — l'abonnement, facultatif, paie le dépôt de paquets stable et le support ; de trop pour une seule petite machine où Docker suffit.

### devtools/annuaire-standard
- **Agent Skills - la spécification** — Spécification ouverte du format SKILL.md (dépôt Apache-2.0, documentation CC-BY-4.0, née chez Anthropic) : un dossier avec un frontmatter name et description, chargé en trois temps, que 46 produits listés sur le site prennent en charge — une spécification, pas un outil, rien à installer.
- **AGENTS.md - le format** — Format ouvert (MIT) d'un fichier Markdown AGENTS.md à la racine d'un dépôt, qui donne aux agents de code les commandes et les conventions du projet : aucun champ obligatoire, le fichier le plus proche du code l'emporte — une spécification, pas un outil, rien à installer.
- **awesome-claude-code** — Annuaire GitHub d'environ deux cents ressources pour Claude Code, rangées par thème — skills, agents, serveurs, lignes d'état, suivi de coûts, orchestration, configuration — avec un compteur de projets en vogue, publié sous licence CC BY-NC-ND 4.0 : usage non commercial, sans modification — une liste à lire, pas un outil, et chaque ressource garde sa propre licence.
- **Skills d'Anthropic** — Dépôt GitHub d'Anthropic de 19 skills d'exemple, sans licence à la racine : 14 sous Apache-2.0, 4 de documents source-available, 1 sans licence — un annuaire à lire, dont on ne reprend que les skills libres, pas un outil à installer en bloc.

### devtools/cli
- **Rich** — Rendu riche dans le terminal : texte couleur et stylé, tables, barres de progression, Markdown, coloration syntaxique et tracebacks lisibles — en quelques lignes.
- **Typer** — Construction de CLI en Python à partir des annotations de type : une fonction typée devient une commande, avec aide, complétion shell et validation générées automatiquement. Bâti sur Click.

### devtools/client-api
- **Bruno** — Client d'API git-native et open-source : collections en fichiers texte .bru versionnables, 100 % local, sans compte ni cloud.
- **Postman** — Plateforme d'API tout-en-un : collections, environnements, tests, mocks et doc — la référence du marché, cloud et collaborative.

### devtools/config
- **dynaconf** — Gestion de configuration Python multi-format et multi-environnement : couches par environnement (default/dev/prod), surcharge par variables d'environnement et secrets.
- **hydra** — Framework de configuration hiérarchique composable (organisation communautaire Hydra Ecosystem, ex-Meta), bâti sur OmegaConf : compositions de configs, surcharge en ligne de commande et balayages multirun — pensé pour les expériences ML.
- **Pydantic Settings** — Configuration typée chargée depuis l'environnement, les fichiers .env et les secrets, bâtie sur Pydantic.
- **python-dotenv** — Charge les paires clé-valeur d'un fichier `.env` dans les variables d'environnement, pour des applications suivant les 12 facteurs.

### devtools/documentation
- **Docusaurus** — Outil en ligne de commande (MIT, TypeScript) : génère un site de documentation sous forme d'application React monopage, avec blog, versions de documentation, traductions et composants MDX — il demande Node et son écosystème.
- **MkDocs** — Outil en ligne de commande (BSD-2-Clause, Python) : génère un site statique de documentation depuis des fichiers Markdown et un seul mkdocs.yml — mais sans version stable depuis 2024-08 ni commit depuis 2025-10.
- **mkdocstrings** — Plugin MkDocs (ISC, Python) : génère la documentation d'API depuis les docstrings et le code source par une simple balise ::: dans le Markdown, avec renvois entre pages et entre projets — un gestionnaire par langage, celui de Python étant le plus employé.
- **Sphinx** — Outil en ligne de commande (BSD-2-Clause, Python) : générateur de documentation écrit en reStructuredText, qui sort HTML, PDF, EPUB et pages de manuel avec renvois sémantiques et index automatiques — le Markdown passe par l'extension MyST-Parser.
- **Zensical** — Outil en ligne de commande (MIT, Rust et Python) : générateur de sites statiques de documentation par l'équipe de Material for MkDocs, qui lit les mkdocs.yml existants — encore en versions 0.0.x, avec des remplaçants de plugins MkDocs en cours d'écriture.

### devtools/notebook
- **jupysql** — SQL natif dans Jupyter via les magics `%sql` / `%%sql` — requêter une base ou DuckDB depuis un notebook, paramétrer, composer en CTE et tracer les résultats.
- **jupytext** — Apparie chaque notebook Jupyter à un fichier texte (`.py` ou `.md`) synchronisé — diff propre, revue en PR et versionnage git du code sans les sorties JSON.
- **Marimo** — Notebook Python réactif stocké en `.py` pur — réexécution automatique des cellules dépendantes, pas d'état caché, déployable en app ou exécutable en script.
- **papermill** — Paramètre et exécute des notebooks Jupyter par API ou CLI — injecte des paramètres dans une cellule taguée et produit un notebook exécuté, pour rejouer/planifier en CI.
- **Quarto** — Système de publication scientifique multi-format (HTML, PDF, Word, sites, slides) à partir de Markdown et de notebooks, bâti sur Pandoc, polyglotte (Python/R/Julia).

### devtools/paquet
- **mise** — Outil en ligne de commande (MIT, Rust) qui installe les outils de développement d'un projet (Node.js, Python, Go et des centaines d'autres), fixe ses variables d'environnement et lance ses tâches depuis un seul `mise.toml` — mais une version demandée comme « 24 » suit la série : il faut une épingle exacte ou un fichier de verrou pour que toute l'équipe ait la même.
- **pip** — Installeur de paquets historique de Python, recommandé par la PyPA : simple, universel, présent partout.
- **uv** — Gestionnaire de paquets et de projets Python écrit en Rust, extrêmement rapide : un seul outil pour remplacer pip, pip-tools, pipx, poetry, pyenv, virtualenv et twine.

### devtools/projet
- **ActivityWatch** — Application à installer sur le poste (MPL-2.0) qui enregistre en local l'application, la fenêtre, l'onglet de navigateur ou le fichier édité, pour savoir où passe le temps ; les données restent sur la machine.
- **Agent OS** — Jeu de commandes et de scripts shell (MIT) qui extrait les règles de code d'un projet — nommage, structure, tests, formats — dans des fichiers Markdown, puis les injecte dans le contexte de l'agent à chaque tâche pour qu'il code comme son auteur — mais il faut un agent hôte (Claude Code, Cursor…), et depuis la v3 la rédaction des spécifications est laissée au mode plan de l'agent.
- **Apache DevLake** — Plateforme à héberger (Apache-2.0, Go) qui collecte les données dispersées des outils de développement — GitHub, GitLab, Jenkins, Jira, SonarQube — et les rend en tableaux de bord Grafana prêts à l'emploi, dont les mesures DORA, extensibles en SQL — mais elle n'a que des versions bêta, et se déploie avec Docker Compose ou Helm avec ses bases et son Grafana.
- **Backlog.md - l'outil** — Outil en ligne de commande (MIT, TypeScript) qui range les tâches d'un projet en fichiers Markdown dans le dépôt, avec critères d'acceptation, jalons et dépendances, un Kanban dans le terminal ou le navigateur et un accès pour les agents par instructions ou MCP — mais il n'y a ni serveur ni compte, donc rien ne se partage hors de git.
- **Beads** — Outil en ligne de commande (MIT, Go) qui tient les tâches d'un projet comme un graphe de dépendances dans une base Dolt, pour que des agents trouvent le travail prêt, le réclament de façon atomique et gardent la mémoire d'un long chantier — mais ce n'est pas un fichier lisible dans le dépôt : la base se synchronise par `bd dolt push` et `pull`, et le fichier JSONL n'est qu'un export.
- **ccusage** — Outil en ligne de commande (MIT) qui lit les journaux locaux de 18 agents de code (Claude Code, Codex, OpenCode, Goose…) et en tire jetons et coût estimé par jour, semaine, mois ou session.
- **Claude Squad** — Application de terminal (AGPL-3.0, Go) qui gère plusieurs agents de code en parallèle, chacun dans une session tmux et un worktree git à lui, avec aperçu, diff, validation et poussée de la branche — mais tmux et gh sont requis, et l'AGPL pèse si l'outil est offert en service.
- **Claude-Code-Usage-Monitor** — Outil en ligne de commande Python (MIT) qui lit les journaux locaux de Claude Code et affiche dans le terminal, en direct, la consommation de jetons, de messages et de coût sur la fenêtre de cinq heures, avec prévision et alertes avant la limite, état exportable en JSON et entrepôt local facultatif — mais il ne suit que Claude Code, là où ccusage couvre dix-huit agents.
- **Commitizen** — Outil en ligne de commande Python (MIT) qui guide l'écriture de commits conventionnels, puis calcule la prochaine version SemVer et met à jour le changelog par `cz bump` — mais tout repose sur des messages de commit conformes, que seul le hook de validation impose.
- **DeepWiki-Open** — Application web à héberger (MIT, Python et Next.js) qui génère un wiki interactif d'un dépôt GitHub, GitLab ou Bitbucket — structure du code, documentation, diagrammes, codemap — avec le modèle au choix (Google, OpenAI, OpenRouter, Azure, Bedrock, Ollama en local) — mais aucune release publiée, et le README renvoie vers une suite « 2.0 », Grok Wiki, qui est une autre application.
- **git-cliff** — Outil en ligne de commande (Apache-2.0, Rust) qui génère un changelog depuis l'historique Git, par commits conventionnels ou analyseurs à expressions régulières, et calcule la prochaine version SemVer avec `--bump` — mais il produit le journal et le numéro, pas le tag : `--tag` ne le crée pas.
- **Gitingest** — Outil en ligne de commande et bibliothèque Python (MIT) qui transforme un dépôt Git ou un dossier en un texte unique pour un modèle de langage, avec arborescence et compte de jetons, et un site (gitingest.com) où remplacer « hub » par « ingest » dans une URL GitHub — mais le site est un service tiers, et le tri des fichiers reste à régler par motifs.
- **just** — Lanceur de commandes de projet (CC0-1.0, Rust) : des recettes écrites dans un fichier `justfile`, de syntaxe inspirée de make, avec paramètres, dépendances entre recettes et chargement de `.env` — mais un lanceur seulement, pas un système de build.
- **Kanboard** — Application web de tableau Kanban à héberger (MIT, PHP, en mode maintenance) : colonnes, limite de travail en cours, couloirs, sous-tâches, actions automatiques, API JSON-RPC, sans fioriture.
- **Kimai** — Application web de suivi du temps à héberger (AGPL-3.0, PHP, Symfony) : feuilles de temps, clients et projets, tarifs, budgets, factures et API JSON, multi-utilisateur avec LDAP ou SAML.
- **MADR - le modèle de fiche** — Modèle de fiche en Markdown (MIT ou CC0-1.0, quatre variantes) pour consigner une décision d'architecture : contexte, options envisagées, décision et conséquences, un fichier par décision dans `docs/decisions` — mais c'est un gabarit à copier, sans outil de génération, ni de contrôle, ni d'index.
- **Open Code Review** — Outil de revue de code en ligne de commande d'Alibaba (Apache-2.0, Go) — des étapes déterministes choisissent les fichiers, les regroupent et leur associent des règles, puis un agent LLM produit des commentaires placés à la ligne, sur un diff Git ou des fichiers entiers, avec un modèle au choix ou celui de l'agent de code hôte.
- **Orca** — Environnement de bureau et mobile (MIT, TypeScript) qui pilote une flotte d'agents de code en CLI avec ses propres abonnements — un worktree git par tâche, orchestration d'agents, revue de diff annotée, pilotage depuis le téléphone, sur la machine locale ou distante.
- **PR-Agent** — Outil de revue automatique de pull requests (MIT, Python), auto-hébergeable : commandes /describe, /review, /improve et /ask, en GitHub Action, en ligne de commande, en conteneur ou en webhook, pour GitHub, GitLab, Bitbucket, Azure DevOps et Gitea — mais le modèle est à fournir (clé d'API ou modèle local par LiteLLM), et le projet est un héritage de Qodo tenu par la communauté, distinct de l'offre commerciale de Qodo.
- **python-semantic-release** — Outil en ligne de commande Python (MIT) qui lit les commits d'un dépôt, calcule la prochaine version SemVer, met à jour les fichiers de version, génère le changelog, pose le tag et publie la release sur GitHub, GitLab, Gitea ou Bitbucket — mais l'envoi du paquet vers PyPI n'est pas son travail, la documentation le confie à une étape de la CI.
- **Redmine** — Application web de gestion de projet à héberger (GPL v2 ou ultérieure, Ruby on Rails) : plusieurs projets, tickets au workflow configurable, diagramme de Gantt, wiki, suivi du temps et dépôts de code intégrés.
- **release-please** — Outil Node.js (Apache-2.0, Google) qui tient à jour une pull request de release depuis les commits conventionnels : à sa fusion, il met à jour le changelog et les fichiers de version, pose le tag et crée la release GitHub — mais il vise l'API GitHub (jeton GitHub exigé) et ne publie pas les paquets.
- **Repomix** — Outil en ligne de commande (MIT, TypeScript) qui empaquette un dépôt en un seul fichier XML, Markdown, JSON ou texte pour le donner à une IA : jetons comptés, fichiers ressemblant à des secrets écartés, code réductible à sa structure par Tree-sitter — mais le tri de ce qui compte reste à faire par motifs d'inclusion et d'exclusion.
- **Serena** — Serveur MCP (GPL-3.0-or-later, Python) qui donne à un agent de code des outils au niveau du symbole — chercher, renommer, remplacer le corps d'une fonction — appuyés par défaut sur des serveurs de langage, plus de 40 langages — mais l'agent et son modèle restent à fournir, et le renommage par serveur de langage ne vise que les symboles.
- **Task** — Lanceur de commandes de projet (MIT, Go) qui lit un fichier `Taskfile.yml` : tâches, dépendances entre tâches, variables, vérification des fichiers sources pour ne refaire que ce qui a changé, inclusion de Taskfiles venus d'une URL ou d'un dépôt — mais la syntaxe est du YAML avec gabarits, plus lourde que celle d'un justfile.
- **Vibe Kanban** — Application locale (Apache-2.0, Rust) : un tableau Kanban où chaque carte lance un agent de code dans un espace de travail isolé — branche, terminal, serveur de développement — avec revue de diff commentée et création de pull request — mais la société bloop qui la portait a fermé le 2026-04-10 et le projet vit en maintenance communautaire.
- **Vikunja** — Application web de gestion de tâches à héberger (AGPL-3.0 ou ultérieure, Go et Vue.js), livrée en un seul binaire ou conteneur : projets et sous-projets, tâches avec rappels et répétitions, partage entre utilisateurs, vues liste, Gantt, tableau et Kanban, API documentée — mais l'administration, le journal d'audit et le suivi du temps relèvent de la version payante Vikunja Pro.
- **Wekan** — Application web de tableaux Kanban à héberger (MIT, JavaScript et Meteor), sur le modèle de Trello : couloirs, listes, cartes, vues tableau, calendrier et Gantt, modules Scrum et graphiques de flux, règles automatiques, imports depuis Trello, Jira, GitHub ou Kanboard, connexion LDAP, SAML ou OAuth2 — mais l'outil est large, sa cadence de versions est très rapide (six en cinq jours début octobre 2026), et le support officiel public se limite aux tickets GitHub.

### devtools/qualite
- **Lefthook** — Gestionnaire de crochets git (MIT, Go) distribué en binaire unique qui lit un fichier `lefthook.yml`, lance les commandes en parallèle et choisit les fichiers à leur passer — mais il ne fournit pas de bibliothèque de contrôles prête à l'emploi : chaque commande est à écrire ou à appeler depuis le projet.
- **mypy** — Vérificateur de types statique de référence pour Python (MIT, dépôt python/mypy) : le plus répandu des outils de typage, avec mode strict, daemon, cache incrémental et plugin Pydantic — mais plus lent que les nouveaux vérificateurs en Rust et sans déduction des types de retour.
- **pre-commit** — Gestionnaire de hooks Git multi-langage (MIT) : un fichier .pre-commit-config.yaml épingle des dépôts de hooks, chacun exécuté dans son environnement isolé avant chaque commit — mais sans réseau il faut miroiter à la fois les dépôts de hooks et les paquets qu'ils installent.
- **Pyright** — Vérificateur de types statique de Microsoft (MIT, écrit en TypeScript), sans plugins : inférence plus poussée que mypy, quatre modes de rigueur, sortie JSON — mais il exige Node, et le paquet PyPI `pyright` est un wrapper communautaire non affilié à Microsoft ; Pylance, son extension VS Code, est propriétaire.
- **Ruff** — Linter et formateur Python écrit en Rust, 10–100× plus rapide : remplace Flake8, Black, isort, pyupgrade et leurs plugins en un seul outil.

### devtools/test
- **Hypothesis** — Test par propriétés pour Python : on décrit les entrées valides, la bibliothèque en génère des centaines, cherche un contre-exemple et le réduit au plus petit cas qui échoue.
- **pytest** — Framework de tests Python de référence : assertions natives, fixtures composables et large écosystème de plugins.
- **testcontainers** — Dépendances jetables (bases, brokers, navigateurs…) lancées en conteneurs Docker le temps d'un test, démarrées et nettoyées automatiquement.

### devtools/validation
- **Pydantic** — Validation de données pilotée par les annotations de type Python, avec un cœur de validation en Rust : parsing, coercition et erreurs claires.

### docs/capture
- **Page to Markdown** — Extension Chrome qui convertit une page web ou une sélection en Markdown propre, entièrement dans le navigateur, avec copie au presse-papiers ou téléchargement .md.

### docs/pdf
- **Stirling PDF** — Plateforme PDF web auto-hébergeable au cœur MIT : plus de 50 opérations (fusion, découpe, rotation, conversion, OCR, signature, rédaction, compression) exécutées sur son propre serveur, avec API REST et pipelines no-code ; SSO, audit et déploiement air-gapped réservés aux modules propriétaires.

### llm/agent-de-code
- **ai-memory** — Serveur MCP de mémoire long terme pour CLI de code (MIT, Rust) : capture les sessions, les consolide en wiki markdown versionné sur SQLite/FTS5, et permet de reprendre sous Codex une tâche entamée sous Claude Code.
- **Aider** — Pair-programmeur IA dans le terminal : édite ton dépôt git en langage naturel, commit automatique, agnostique de l'éditeur.
- **BMAD** — Framework de développement piloté par agents (MIT avec clause de marque, npm `bmad-method`) : installe dans Claude Code ou Cursor un jeu d'agents nommés — analyst, PM, architect, dev, UX, scrum master, test architect — et le flux brief → PRD → architecture → implémentation story par story.
- **Cline** — Agent de code autonome pour VS Code : modes Plan/Act avec validation pas-à-pas et support MCP de première classe.
- **Continue** — Assistant IA open-source pour VS Code et JetBrains : chat, autocomplétion, édition et agent, avec le modèle de ton choix (local ou API).
- **DeepSeek Harness** — Application locale de harnais d'agent de code de DeepSeek AI (MIT, préversion développeur) — chaque brique (modèle, outils, sessions, bac à sable, boucle) est un plugin du framework Cordis ; fonctionne avec un modèle DeepSeek ou tout fournisseur compatible ; son bac à sable ne confine que les fichiers et un plugin installé tourne hors de lui.
- **freebuff** — Assistant de code multi-agents gratuit financé par la publicité (ex-Codebuff) : modèles hébergés sans clé API, sessions journalières plafonnées et prompts exploités pour le ciblage.
- **Goose** — Agent généraliste open source (Apache-2.0, Rust, Linux Foundation) : application desktop, CLI et API, plus de 15 fournisseurs et des extensions MCP, avec Ollama pour les modèles locaux.
- **Graphify** — Transforme un dépôt (code, docs, SQL, images) en knowledge graph interrogeable pour que l'assistant IA lise la structure avant de grep : god nodes, communautés, outils MCP.
- **i-have-adhd** — Skill/plugin MIT pour agents de code (Claude Code, Cursor, Codex, Gemini, Qwen, Kimi) imposant dix règles de sortie : action en premier, étapes numérotées, état rappelé à chaque tour, ni préambule ni récapitulatif.
- **Kilo Code** — Agent de code open source (MIT, TypeScript) pour VS Code, JetBrains et le terminal, bâti sur le code d'OpenCode : agents Code, Plan, Ask et Debug, plus de 30 fournisseurs par clé propre et les serveurs locaux Ollama et LM Studio.
- **Maka** — Espace de travail local-first pour agents IA, en incubation à l'ASF (Apache-2.0, Electron) — chaque message, appel d'outil et décision de permission est écrit dans un journal append-only rejouable sur la machine.
- **OpenCode** — Agent de code open source (MIT, TypeScript) pour le terminal, avec une application desktop en bêta : plus de 75 fournisseurs de modèles et les serveurs locaux Ollama, llama.cpp, LM Studio et vLLM par endpoint compatible OpenAI.
- **OpenSpec** — Outil libre (MIT, TypeScript, paquet npm `@fission-ai/openspec`) de spécification dans le dépôt : un dossier `openspec/` garde les specs de ce qui est vrai et un dossier par changement (proposition, specs en delta, design, tâches) que l'agent de code rédige, implémente puis archive.
- **pi** — Boîte à outils d'agent IA en TypeScript (API LLM unifiée, boucle d'agent, TUI, CLI de codage) avec support de première classe de llama.cpp et des endpoints OpenAI/Anthropic-compatible auto-hébergés.
- **pm-skills** — Skills MIT de gestion de produit pour Claude Code et d'autres agents (69 skills, 42 commandes, 9 plugins) : découverte, PRD, histoires, sprints, lancement.
- **Ponytail** — Skill MIT qui force l'agent de code à chercher la solution la plus simple avant d'écrire du code, avec cinq commandes de revue, d'audit et de mesure de la sur-ingénierie.
- **Qwen Code** — Agent de code open source (Apache-2.0, TypeScript) pour le terminal, avec plugins d'éditeur : issu de Gemini CLI, il parle aux API OpenAI, Anthropic, Gemini et Qwen et aux modèles locaux Ollama et vLLM.
- **skills CLI** — CLI open-source de Vercel (MIT, TypeScript) : `npx skills` cherche, installe, verrouille et met à jour des skills d'agents depuis un dépôt Git, une URL ou un dossier local, pour Claude Code, Codex, Cursor, OpenCode et des dizaines d'autres.
- **Skills d'Addy Osmani** — Jeu de 25 skills MIT pour agents de code qui couvre tout le cycle (définir, planifier, construire, vérifier, relire, livrer) avec 9 commandes et des listes de contrôle.
- **Skills de Matt Pocock** — Skills MIT petits et composables pour de l'ingénierie réelle, pas du vibe coding : interrogatoire d'abord, spécification, tickets, TDD, revue.
- **Spec Kit** — CLI de GitHub pour le spec-driven development : une spécification exécutable pilote un agent de codage IA du cahier des charges à l'implémentation (constitution → specify → plan → tasks → implement).
- **Superpowers** — Jeu de 15 skills MIT pour agents de code (Claude Code, Codex, Cursor, Gemini CLI…) qui impose un cycle complet : brainstorming, plan, sous-agents, TDD, revue et vérification avant d'annoncer « terminé ».
- **swarm-forge** — Orchestrateur tmux d'agents de code (Robert C. Martin, Clojure/Babashka) : chaque agent travaille dans son propre git worktree et passe le relais par handoffs asynchrones validés par une porte d'audit ; aucune licence déclarée.
- **t3code** — Plan de contrôle open source au-dessus des agents de code installés sur la machine (Claude Code, Codex, OpenCode, Pi, GitHub Copilot, tout agent ACP) : desktop, web et mobile ; le code est écrit par l'agent piloté, avec son modèle.
- **Zoo Code** — Extension VS Code open source (Apache-2.0, TypeScript), suite communautaire de Roo Code : modes Code, Architect, Ask, Debug et personnalisés, serveurs MCP, et le fournisseur de modèles de son choix dont Ollama et LM Studio.

### llm/agents
- **Agno** — Framework d'agents Python haute performance (ex-phidata, Apache-2.0) — instanciation d'agent ultra-légère, mémoire/connaissance/raisonnement intégrés ; livré avec AgentOS, runtime self-host pour exécuter des systèmes multi-agents en production.
- **AutoGen** — Framework multi-agents de Microsoft Research — agents conversationnels qui collaborent et appellent des outils ; en maintenance depuis fin 2025 (successeur : Microsoft Agent Framework ; fork communautaire : AG2).
- **Browser Use** — Agent de navigation open-source (MIT, Python) : on donne une tâche, un LLM la réalise dans un vrai navigateur en écrivant du Python contre le Chrome DevTools Protocol ; bibliothèque, CLI et serveur MCP, navigateur local ou cloud payant.
- **Claude Agent SDK** — SDK d'Anthropic qui expose la boucle d'agent de Claude Code comme bibliothèque (Python, TypeScript) — outils intégrés (fichiers, shell, web), sous-agents, hooks, permissions, sessions, MCP, skills ; réservé aux modèles Claude, sous conditions commerciales d'Anthropic.
- **CrewAI** — Framework multi-agents Python autonome (indépendant de LangChain) — orchestre des agents en rôles via des Crews et des Flows ; open-source avec une plateforme Enterprise managée pour la production.
- **Deep Agents** — Harnais d'agent « batteries incluses » de l'équipe LangChain (MIT), construit sur LangGraph — système de fichiers à backends interchangeables, sous-agents à contexte isolé (outil `task`), résumé et déport du contexte sur disque, planification en option (`write_todos`) ; agnostique du modèle, Python et TypeScript.
- **LangGraph** — Bibliothèque d'orchestration d'agents stateful de l'équipe LangChain — graphes cycliques avec état persistant, reprise, human-in-the-loop et streaming ; la couche bas niveau pour agents fiables, utilisable sans LangChain.
- **open_deep_research** — Agent de recherche approfondie open source de LangChain (MIT) — clarifie la demande, rédige un brief, délègue à des chercheurs parallèles pilotés par un superviseur LangGraph, puis produit le rapport ; modèles, moteurs de recherche et MCP configurables ; dépôt archivé (dernier commit 2026-08-10).
- **OpenAI Agents SDK** — SDK d'agents léger d'OpenAI (MIT), successeur de Swarm passé en production — primitives minimales (agents, handoffs, guardrails, sessions, tracing intégré) ; Python et TypeScript, agnostique du fournisseur.
- **PraisonAI** — Framework multi-agents low-code Python (MIT) — un fichier YAML déclare agents, tâches et processus sans écrire de code ; auto-réflexion des agents, mémoire et RAG intégrés, ~100 outils fournis et clients MCP (stdio, HTTP, SSE, WebSocket).
- **PydanticAI** — Framework d'agents typés de l'équipe Pydantic — agents model-agnostic à sorties structurées validées, injection de dépendances et type-safety Python ; pensé pour des apps LLM de production (Logfire, MCP, durable execution).
- **Semantic Kernel** — SDK d'orchestration LLM de Microsoft (C#, Python, Java) — plugins, function calling et planificateurs pour intégrer des agents dans des applications d'entreprise ; désormais convergé dans Microsoft Agent Framework, son successeur.
- **smolagents** — Bibliothèque d'agents minimaliste de Hugging Face (Apache-2.0) — l'agent écrit ses actions en code Python plutôt qu'en JSON (CodeAgent) ; cœur en ~1000 lignes, agnostique du LLM (LiteLLM) et compatible MCP, mais l'exécution de code est à isoler en sandbox.

### llm/assistant
- **AnythingLLM** — Application de chat et de RAG par espaces de travail (MIT, Mintplex Labs) — bureau en un clic ou Docker multi-utilisateur, LanceDB embarqué, nombreux fournisseurs de modèles locaux, agents et MCP ; le SSO standard n'existe que dans l'offre Enterprise.
- **Hermes Agent** — Agent IA auto-hébergé de Nous Research (MIT) doté d'une boucle d'apprentissage fermée — mémoire persistante entre sessions et création autonome de skills réutilisables ; 40+ outils, serveurs MCP et une vingtaine de canaux de discussion, du VPS à 5 $ au cluster GPU.
- **LibreChat** — Interface de chat auto-hébergée multi-fournisseurs (MIT, rachetée par ClickHouse en novembre 2025) — agents avec MCP et interpréteur de code, artefacts, RAG par service dédié, SSO OIDC, SAML et LDAP, panneau d'administration ; exige MongoDB.
- **LM Studio Bionic** — Agent de bureau pour modèles ouverts (LM Studio, juillet 2026, propriétaire mais gratuit en local) — projets Work et Code, transcription vocale hors ligne, serveurs MCP ; inférence locale par défaut, bascule optionnelle vers un cloud à rétention zéro pour les tâches lourdes.
- **Open WebUI** — Interface web de chat auto-hébergée pour modèles locaux (Ollama) et API OpenAI-compatibles, licence propre à clause de marque (BSD-3 + interdiction de retirer le nom et le logo au-delà de 50 utilisateurs, non OSI) — RAG, rôles et groupes, LDAP et OIDC, extensible par outils et fonctions Python.
- **OpenClaw** — Assistant personnel IA auto-hébergé (MIT, ex-Warelay/Moltbot, gouverné par une fondation à but non lucratif) — agent joignable depuis WhatsApp, Telegram, Discord ou Signal, qui exécute des tâches via outils, skills et serveurs MCP sur la machine de l'utilisateur.
- **OpenHands** — Agent de développement autonome open-source (ex-OpenDevin, All Hands AI, MIT) — écrit du code, exécute des commandes shell et navigue le web pour réaliser des tâches d'ingénierie de bout en bout ; self-host ou OpenHands Cloud managé.
- **OpenMAIC** — Application de classe virtuelle multi-agents (MIT, THU-MAIC / Tsinghua) — transforme un sujet ou un document en cours interactif : slides narrées, quiz, simulations HTML, professeur et camarades IA qui parlent et dessinent au tableau ; export PPTX/HTML, hébergé ou auto-déployé.

### llm/eval
- **ARES** — Framework d'évaluation de RAG (Apache-2.0, Stanford) — génère des données synthétiques, affine de petits juges LM pour la pertinence du contexte, la fidélité et la pertinence de la réponse, puis corrige leurs scores par prediction-powered inference avec quelques centaines d'annotations humaines ; NAACL 2024.
- **DeepEval** — Framework d'évaluation LLM « pytest pour les LLM » (Apache-2.0, Confident AI) — 50+ métriques prêtes à l'emploi (G-Eval, hallucination, RAG, agents, sécurité) en assertions de test exécutables en CI ; plateforme managée Confident AI en option.
- **EvalScope** — Framework d'évaluation et de test de charge de modèles (Apache-2.0, ModelScope / Alibaba) — bancs publics, questions maison notées par règle ou par un modèle juge, duels de modèles (arène), et montée en charge jusqu'à la limite de latence fixée ; rapports dans une interface web.
- **Giskard** — Bibliothèque Python de test d'agents et d'applications LLM (Apache-2.0, Giskard AI) — des scénarios à plusieurs tours vérifiés par règles ou par un modèle juge, un scan de vulnérabilités qui fabrique ses attaques depuis la description de l'agent, et un contrôle de qualité RAG depuis une base de connaissances ; v3 réécrite en 2026.
- **Inspect AI** — Framework d'évaluation de LLM et d'agents (MIT, UK AI Security Institute et Meridian Labs) — des tâches composées d'un dataset, d'un solver et d'un scorer (texte ou noté par un modèle), 200+ évaluations prêtes à lancer, sandbox pour le code non fiable, visualiseur web et extension VS Code.
- **lm-evaluation-harness** — Banc d'essai académique de modèles de langage (MIT, EleutherAI) — plus de 60 examens publics et leurs centaines de variantes, lancés à l'identique sur des poids locaux, vLLM, SGLang, llama.cpp ou une API ; le moteur de l'Open LLM Leaderboard de Hugging Face.
- **promptfoo** — Outil open-source de test et d'éval de prompts/agents/RAG en CLI et CI (MIT, racheté par OpenAI en 2026) — configs YAML déclaratives, comparaison de modèles et red-teaming/scan de vulnérabilités ; utilisé par OpenAI et Anthropic.
- **Ragas** — Framework d'évaluation de pipelines RAG et d'apps LLM (Apache-2.0, explodinggradients) — métriques sans référence calculées par LLM-as-judge (faithfulness, context precision/recall, answer relevancy) et génération de jeux de tests synthétiques ; la référence open-source de l'éval RAG.
- **RAGChecker** — Framework de diagnostic de RAG (Apache-2.0, Amazon Science) — extrait des claims de la réponse et les vérifie par entailment pour séparer les fautes du retriever (claim recall, context precision) de celles du générateur (fidélité, hallucination, sensibilité au bruit) ; juges via LiteLLM.
- **TruLens** — Bibliothèque d'évaluation et de traçage d'apps LLM (MIT, TruEra/Snowflake) — instrumente n'importe quel stack et note la qualité via des feedback functions (groundedness, context/answer relevance) ; socle de Snowflake AI Observability.

### llm/finetuning
- **Axolotl** — Fine-tuning de LLM piloté par un unique fichier YAML — préprocessing, SFT/DPO/RLHF, multi-GPU (DeepSpeed/FSDP) et quantization couverts par la config, sans écrire de code d'entraînement.
- **LLaMA-Factory** — Plateforme unifiée de fine-tuning de 100+ LLM/VLM — SFT, DPO, PPO, KTO en LoRA/QLoRA, pilotable en CLI, YAML ou interface web (LLaMA Board), zéro code requis.
- **TRL** — Bibliothèque de post-training de Hugging Face — trainers prêts à l'emploi (SFT, reward modeling, DPO, GRPO, PPO) au-dessus de Transformers ; la brique de référence pour fine-tuner et aligner un LLM par code.
- **Tunix** — Bibliothèque Google de post-training de LLM en JAX (Flax NNX) — SFT, préférences (DPO/ORPO), RL (GRPO, PPO, RL agentique) et distillation, pensée TPU et passage à l'échelle ; le pendant JAX/TPU de TRL.
- **Unsloth** — Fine-tuning de LLM ~2× plus rapide avec 70-80 % de VRAM en moins via des kernels Triton sur mesure — LoRA/QLoRA et GRPO sur un seul GPU grand public, sans perte de précision.

### llm/low-code
- **Dify** — Plateforme LLMOps low-code (source-available, LangGenius) — interface visuelle qui combine workflows agentiques, pipelines RAG, gestion de modèles et observabilité, du prototype à la production ; self-host Docker ou Dify Cloud.
- **Flowise** — Constructeur visuel d'agents et de chaînes LLM (Apache-2.0 hors dossier enterprise, FlowiseAI, bâti sur LangChain.js) — drag-and-drop de nœuds sur un canvas pour assembler chatbots, RAG et agents, exposés en API ; dépôt archivé depuis le 2026-08-13, sans correctifs à attendre.
- **Langflow** — Constructeur visuel low-code d'applications agentiques et RAG (MIT, Langflow/IBM-DataStax) — canvas drag-and-drop de composants connectés, exposable en API ou exportable en code Python ; self-host ou Langflow Desktop/cloud.

### llm/memoire
- **Cognee** — Moteur de mémoire pour agents (Topoteretes, Apache-2.0) — ingère documents et conversations, en tire un graphe de connaissances et un index vectoriel, puis les interroge ; pile locale SQLite, LanceDB et Kuzu par défaut, accès par jeu de données avec rôles ; version 1.x classée beta.
- **Graphiti** — Framework de graphe de connaissances temporel pour agents (Zep, Apache-2.0) — extrait par LLM entités et faits d'épisodes, chaque fait portant sa fenêtre de validité ; recherche hybride vecteur, BM25 et graphe sur Neo4j, FalkorDB ou Neptune. La plateforme Zep n'existe plus que dans le cloud.
- **Headroom** — Couche de compression de contexte locale et réversible (Apache-2.0) — comprime sorties d'outils, logs, fichiers et chunks RAG avant le modèle, en bibliothèque, en proxy, en enrobage d'agent ou en serveur MCP ; l'outil `headroom_retrieve` rend l'original récupérable à la demande.
- **Letta** — Harnais d'agents à état (ex-MemGPT, Apache-2.0) — agents à mémoire persistante qui réécrivent eux-mêmes leur contexte et leurs skills, pilotés par CLI, application de bureau ou serveur d'application ; l'ancien serveur d'API V1 est retiré, Letta Cloud est le mode par défaut mais le mode local se passe de compte.
- **Mem0** — Couche de mémoire pour agents LLM (Apache-2.0, open-core) — un LLM extrait les faits d'une conversation, rangés par utilisateur, agent ou session dans un vector store, puis retrouvés par recherche ; la mémoire graphe, les webhooks et l'export sont réservés à la plateforme hébergée.
- **OpenViking** — Base de contexte auto-évolutive pour agents (Volcengine/ByteDance, AGPL-3.0) — mémoires, documents et skills exposés en système de fichiers `viking://` parcourable, avec chargement en trois niveaux de détail pour maîtriser le budget de tokens.

### llm/observabilite
- **Helicone** — Plateforme open-source d'observabilité LLM en mode proxy / AI gateway (Apache-2.0) — trace requêtes, coûts, latence et tokens en une ligne, avec cache et rate-limiting ; self-host ou cloud. Rachetée par Mintlify (mars 2026), en maintenance mode.
- **Langfuse** — Plateforme open-core d'ingénierie LLM (cœur MIT + dossiers ee/) — traçage, gestion de prompts, évals (LLM-as-judge) et datasets dans un workflow unifié ; auto-hébergeable ou Langfuse Cloud, intègre OpenTelemetry.
- **LangSmith** — Plateforme propriétaire d'observabilité et d'éval LLM de LangChain — traçage, dashboards, évaluations et déploiement d'agents, framework-agnostique au-delà de LangChain ; cloud managé, self-host réservé à l'offre entreprise.
- **Opik** — Plateforme d'observabilité et d'évaluation d'applications LLM (Apache-2.0, Comet) — traces d'agents, jeux de questions, comparaison d'expériences, juges, registre de prompts et optimisation automatique, serveur compris ; auto-hébergée sans gestion des utilisateurs, celle-ci restant au cloud et à l'offre entreprise.
- **Phoenix Arize** — Plateforme source-available d'observabilité et d'éval LLM d'Arize (Elastic License 2.0) — traçage bâti sur OpenTelemetry/OpenInference, évals par LLM, datasets et expérimentations ; auto-hébergeable (un conteneur) ou cloud, version gratuite de la plateforme Arize AX.

### llm/outillage
- **gguf-parser** — CLI et bibliothèque Go (MIT, GPUStack) qui lit l'en-tête d'un fichier GGUF distant sans le télécharger et estime la RAM et la VRAM nécessaires selon le contexte, les séquences parallèles et la répartition des couches ; écart annoncé d'environ 100 Mio.
- **llmfit** — CLI Rust (MIT) qui détecte le matériel — RAM, CPU, GPU, VRAM, backend d'accélération — puis classe des centaines de modèles locaux sur quatre axes : tenue en mémoire, vitesse estimée, qualité et contexte ; TUI interactive, mode script et benchmarks communautaires.
- **whichllm** — CLI Python (MIT) qui lit GPU, RAM et bande passante mémoire, puis classe les modèles ouverts qui tournent sur la machine selon des bancs publics récents, avec la commande de lancement exacte ; simule une autre carte et compare des achats de GPU.

### llm/passerelle
- **LiteLLM** — Passerelle LLM unifiée (SDK + proxy) de BerriAI — appelle 100+ fournisseurs (OpenAI, Anthropic, Bedrock, Azure…) au format OpenAI, avec routage, suivi des coûts, load-balancing et garde-fous.
- **OmniRoute** — Passerelle LLM auto-hébergée (TypeScript/Next.js, MIT) — agrège des centaines de fournisseurs derrière une API unique, avec combos ordonnés, fallback conscient des quotas et compression destructive des prompts ; mono-nœud sur SQLite, projet jeune sans recul de production.
- **OpenRouter** — Passerelle LLM managée (SaaS propriétaire) — une seule API OpenAI-compatible et une seule facture vers 300+ modèles de 60+ fournisseurs, avec routage et fallbacks automatiques ; ~5,5 % de frais sur les crédits, tarifs fournisseurs en pass-through.

### llm/protocole
- **fastmcp** — La façon rapide et pythonique de construire des serveurs (et clients) MCP : on décore une fonction, FastMCP gère le protocole, le transport et la génération de schéma.
- **mcpjam** — « Postman pour MCP » : inspecteur open-source pour tester, déboguer et évaluer un serveur MCP — exécution manuelle des outils, observabilité JSON-RPC et playground LLM.

### llm/rag
- **Cohere Rerank** — API de reranking managée de Cohere (propriétaire) — reclasse un top-k de documents par pertinence à la requête ; rerank-v4.0 pro et fast, v3.5 multilingue à 4096 tokens de contexte ; déploiement privé (VPC ou on-prem) proposé sur devis.
- **ColPali** — Recherche de pages de documents par leur image (ILLUIN, code MIT) — un modèle vision-langage encode chaque page en environ 1 030 vecteurs comparés à la requête par MaxSim, sans OCR ; colpali-engine est déprécié au profit de Sentence Transformers v6, et la licence des poids varie selon le modèle de base.
- **FlashRank** — Bibliothèque Python (Apache-2.0) de reranking léger sur CPU — modèles ONNX de 4 Mo (TinyBERT) à 150 Mo, sans Torch ni Transformers ; conçue pour le serverless et les démarrages à froid ; dernière release PyPI 0.2.10 en janvier 2025.
- **Haystack** — Framework d'orchestration LLM de deepset (Apache-2.0) — pipelines modulaires et explicites pour RAG, recherche sémantique et agents, pensés pour la production ; contrôle fin du retrieval à la génération.
- **LightRAG** — Framework RAG sur graphe (HKUDS, MIT) — extraction d'entités et de relations par LLM, récupération à deux niveaux (détails et concepts) sur graphe et vecteurs, ajout et suppression incrémentaux de documents ; serveur avec interface web et API, v1.5.7 en septembre 2026.
- **LlamaIndex** — Framework orienté données pour le RAG et les agents — ingestion, indexation et récupération sur tes documents, puis interrogation par LLM ; le plus direct pour brancher un LLM sur une base de connaissances.
- **Microsoft GraphRAG** — Bibliothèque Python de recherche (Microsoft, MIT) qui extrait un graphe d'un corpus par LLM, le découpe en communautés avec un rapport par communauté, puis répond en recherche locale, globale ou DRIFT ; projet en mode maintenance (corrections et mises à jour de dépendances seulement), v3.3.0 en octobre 2026.
- **RAGatouille** — Bibliothèque (AnswerDotAI) qui rend les modèles de late-interaction ColBERT simples à entraîner et à utiliser dans un pipeline RAG — indexation PLAID, recherche et reranking par-dessus colbert-ai ; maintenance ralentie (dernière release 0.0.9.post2 en mai 2025).
- **RAGFlow** — Moteur RAG clé en main (Apache-2.0, InfiniFlow) — parsing de documents par mise en page (DeepDoc, OCR, tables), chunking par modèles, recherche hybride avec reranking, GraphRAG, agents et serveur MCP ; lourd : un moteur de documents, MySQL, MinIO et un cache.

### llm/runtime
- **AIPerf** — Outil de mesure de performance de serveurs d'IA générative (Apache-2.0, NVIDIA), successeur de GenAI-Perf — trafic à débit ou concurrence fixés, traces réelles rejouées, recherche automatique de la charge maximale sous contrainte de latence, télémétrie GPU et export MLflow ou OpenTelemetry.
- **GuideLLM** — Outil de test de charge de serveurs LLM (Apache-2.0, projet vLLM) — simule des utilisateurs contre une API compatible OpenAI, monte la charge par paliers, s'arrête à la saturation et rend TTFT, délai entre tokens et débit en JSON, CSV ou HTML.
- **llama.cpp** — Moteur d'inférence LLM en C/C++ (projet ggml) sur CPU et GPU grand public — format GGUF et quantization agressive, dépendances minimales ; la brique bas niveau derrière la plupart des runtimes locaux.
- **LM Studio** — Application de bureau pour exécuter des LLM en local — GUI soignée (recherche, téléchargement, chat), moteurs llama.cpp (GGUF) et MLX (Apple Silicon) et serveur local à API OpenAI-compatible ; propriétaire mais gratuit.
- **Ollama** — Runtime local de LLM le plus simple — une commande pour récupérer et lancer un modèle open (GGUF, via llama.cpp), API REST OpenAI-compatible et Modelfiles ; pensé pour le poste de dev et le prototypage.
- **SGLang** — Moteur de serving LLM rapide articulé autour de RadixAttention (réutilisation automatique du cache KV de préfixes) — haut débit GPU, sorties structurées et programmation de pipelines LLM ; écosystème PyTorch/LMSYS.
- **TensorRT-LLM** — Moteur d'inférence LLM open-source de NVIDIA — compilation TensorRT et kernels CUDA pour le débit et la latence maximaux sur GPU NVIDIA, parallélisme multi-GPU/multi-nœuds ; API Python de haut niveau, runtimes Python et C++.
- **text-generation-webui** — UI web open-source (Gradio) pour LLM locaux — multi-backends commutables (llama.cpp, Transformers, ExLlamaV3, TensorRT-LLM), chat, vision, tool-calling et API compatible OpenAI/Anthropic ; le couteau suisse historique de l'inférence locale.
- **TGI** — Serveur d'inférence LLM de Hugging Face (Rust + Python) : continuous batching, sharding multi-GPU, streaming — dépôt archivé, plus maintenu ; Hugging Face renvoie vers vLLM et SGLang.
- **vLLM** — Moteur de serving LLM haut débit (PagedAttention, continuous batching) — référence open-source du throughput GPU en production, API OpenAI-compatible et parallélisme tensoriel multi-GPU.

### llm/socle
- **DSPy** — Framework de Stanford pour programmer — non prompter — les LLM : modules déclaratifs à signatures typées qu'un optimiseur compile en prompts (ou fine-tune) jusqu'à convergence des métriques.
- **gepa** — Bibliothèque Python d'optimisation de prompts par réflexion (MIT, UC Berkeley) — un LLM relit les traces d'exécution, diagnostique les échecs en langage naturel et réécrit le prompt, en gardant un front de Pareto de candidats ; vise 100 à 500 évaluations là où l'apprentissage par renforcement en demande des milliers, et optimise aussi du code ou des configurations ; v0.1.x, intégrée à DSPy.
- **LangChain** — Framework d'applications LLM le plus répandu — interfaces standardisées (modèles, embeddings, vector stores, outils) pour composer chaînes et agents ; large écosystème d'intégrations, socle de LangGraph et LangSmith.

### llm/sortie-structuree
- **Guidance** — Langage de contrôle de LLM (guidance-ai, ex-Microsoft Research) : entrelace génération et contrôle (conditionnels, boucles, outils) et contraint la sortie par regex/grammaire, avec token healing.
- **Instructor** — Bibliothèque de sorties structurées pour LLM (Jason Liu) — emballe le client du fournisseur pour extraire des objets Pydantic validés, avec re-tentatives automatiques sur erreur de validation ; 15+ fournisseurs, multi-langages.
- **OpenUI** — Framework de Generative UI de Thesys : un langage compact lisible en flux (OpenUI Lang) par lequel un LLM compose une interface avec les seuls composants déclarés, rendus en React, Vue, Svelte, Angular, SwiftUI ou Jetpack Compose ; MIT.
- **Outlines** — Bibliothèque de génération structurée (.txt / dottxt-ai) : garantit une sortie conforme à un schéma JSON, une regex ou une grammaire par décodage contraint — masquage des tokens invalides à chaque pas.

### llm/text-to-sql
- **DB-GPT** — Framework open-source (MIT) d'agents data IA-natifs : text-to-SQL multi-agent avec langage de workflow AWEL, RAG et fine-tuning Text2SQL intégrés ; très complet mais courbe d'apprentissage raide, self-host Python.
- **LangChain SQL agent** — Module text-to-SQL de LangChain : agent qui inspecte le schéma, écrit le SQL, l'exécute et se corrige en boucle (SQLDatabaseToolkit + create_sql_agent, aujourd'hui via LangGraph) ; brique à assembler soi-même, pas un produit clé en main, à privilégier si LangChain est déjà le socle.
- **LlamaIndex NLSQLTableQueryEngine** — Module text-to-SQL de LlamaIndex : query engine qui introspecte le schéma, fait générer le SQL, l'exécute et synthétise la réponse ; variante SQLTableRetrieverQueryEngine pour récupérer les tables pertinentes des gros schémas ; brique intégrée, à privilégier si LlamaIndex est déjà le socle.
- **Vanna** — Framework Python text-to-SQL par RAG (MIT) : s'entraîne sur le DDL, la doc et des paires question/SQL, marche avec n'importe quelle base et n'importe quel LLM (dont Ollama en local), UI web fournie ; OSS archivé en mars 2026 (pivot vers Vanna Cloud hébergé), code toujours forkable.
- **WrenAI** — Plateforme GenBI open-source (Apache-2.0) : text-to-SQL gouverné via une couche sémantique MDL qui encode le modèle métier (entités, relations, métriques, contrôle d'accès), produit tableaux de bord et graphiques, self-host Docker ou offre hébergée, 20+ sources.

### math/optimisation
- **CVXPY** — Langage de modélisation Python pour l'optimisation convexe : le problème s'écrit comme les maths, CVXPY vérifie la convexité (DCP) puis le traduit pour un solveur (Clarabel, OSQP et SCS livrés, HiGHS, SCIP et d'autres en option) ; Apache-2.0.
- **HGS-CVRP** — Implémentation C++ de référence de la recherche génétique hybride pour le problème de tournées avec capacités (CVRP) et son voisinage SWAP*, en exécutable et en interface C, pensée pour des instances jusqu'à environ 1 000 clients ; MIT.
- **HiGHS** — Solveur libre de programmation linéaire, quadratique convexe et en nombres entiers (simplexe, points intérieurs, PDLP, un solveur MIP), en C++ sans dépendance, appelé par highspy et par la plupart des modeleurs Python ; MIT, ni non linéaire ni QP en entiers.
- **OR-Tools** — Suite C++ de Google pour l'optimisation combinatoire, utilisable depuis Python : solveur CP-SAT (contraintes sur entiers, recherche parallèle), solveurs LP (Glop, PDLP), enveloppes MIP vers des solveurs tiers, bibliothèque de tournées et algorithmes de graphes ; Apache-2.0.
- **PuLP** — Modeleur de programmation linéaire et en nombres entiers (LP/MIP) en Python : on décrit le modèle en objets Python, PuLP le passe à un solveur (CBC par défaut, ou Gurobi, CPLEX, HiGHS…).
- **Pyomo** — Langage de modélisation algébrique en Python pour LP, MIP, non linéaire, disjonctif et stochastique : le modèle est un objet Python, la résolution est confiée à un solveur externe que Pyomo n'installe pas ; BSD-3-Clause, projet COIN-OR.
- **PyVRP** — Solveur de tournées de véhicules en Python à cœur C++ : capacités, fenêtres de temps, flotte hétérogène, multi-dépôts, collectes-livraisons, clients optionnels, recherche locale itérée ; MIT, avec une édition Enterprise payante vendue à part.

### math/recherche-operationnelle
- **SimPy** — Cadre de simulation à événements discrets en Python pur : les processus sont des générateurs, les ressources partagées (serveurs, files, stocks) des objets du paquet, le temps est simulé, réel ou avancé pas à pas ; MIT.

### media/ingestion
- **Claude Video** — Skill /watch qui donne à un agent la capacité de regarder une vidéo (YouTube, TikTok, Loom, fichier local) : télécharge via yt-dlp, extrait des frames JPEG horodatées via ffmpeg, récupère une transcription (captions natives ou Whisper), puis remet frames + transcript à l'assistant pour analyse.
- **Superwhisper** — Application propriétaire de dictée vocale (macOS, Windows, iOS) qui transcrit en local via whisper.cpp (modèles de 75 Mo à 3 Go) ou WhisperKit/Parakeet, avec repli sur des modèles cloud ; freemium, Pro à 8,49 $/mois ou 249,99 $ à vie.
- **Voicebox** — Studio vocal local open-source (code MIT) : clonage et synthèse par plusieurs moteurs, dictée par raccourci avec Whisper, API REST et serveur MCP pour donner une voix à un agent ; macOS, Windows, Linux, Docker.

### media/video
- **OpenCut** — Éditeur de montage vidéo open-source (MIT), alternative déclarée à CapCut : cœur Rust, frontend TypeScript/Next.js, médias traités en local. Réécriture en cours — serveur MCP, mode headless et plugins sont annoncés, pas livrés.
- **SmartTube** — Client YouTube alternatif pour Android TV et box (MIT, Java) : lecture sans publicité, SponsorBlock, sans Google Services. Distribué hors magasin par APK à installer soi-même.

### ml/annotation
- **CVAT** — Outil d'annotation pour la vision — images, vidéo, nuages de points 3D — avec boîtes, polygones, masques, squelettes, cuboïdes et suivi d'objets par interpolation, 27 formats d'export et pré-annotation par fonctions serverless (SAM, YOLOv7, Detectron2) ; MIT, mais SSO, contrôle qualité automatique, analytics et agents sont réservés à l'édition Enterprise.
- **Label Studio** — Plateforme d'annotation web multimodale — images, texte, audio, vidéo, séries temporelles — configurée par un gabarit XML, avec pré-annotation par un backend ML ; l'édition Community est sous Apache-2.0, rôles, SSO SAML, métriques d'accord et boucle d'active learning automatique sont réservés aux éditions payantes.

### ml/anomalie
- **aeon** — Boîte à outils Python compatible scikit-learn pour l'apprentissage sur séries temporelles — classification, régression, clustering, prévision, segmentation et anomalies ; son module d'anomalies est modeste (une quinzaine de détecteurs fenêtrés ou à distance, aucun réseau profond) : l'intérêt est de rester dans la même API que le reste.
- **anomalib** — Bibliothèque Python (Intel, Open Edge Platform) de détection d'anomalies visuelles — une trentaine de modèles d'images (PatchCore, PaDiM, STFPM, EfficientAD, FastFlow, CFlow, DRAEM, Dinomaly, WinCLIP…) sous PyTorch Lightning, CLI et API Python, jeux MVTec AD, VisA ou dossier maison, export ONNX et OpenVINO ; Apache-2.0.
- **AnomalyCLIP** — Code d'AnomalyCLIP (ICLR 2024) — détection d'anomalies visuelles zero-shot : CLIP ViT-L/14@336px gelé, deux prompts apprenables indépendants de l'objet (normal, anormal), entraînés sur un jeu auxiliaire puis testés sur des catégories jamais vues ; 91,5 % d'AUROC image annoncés sur MVTec AD ; code sous licence MIT.
- **DeepOD** — Bibliothèque Python de détecteurs d'anomalies profonds, tabulaires et séries temporelles (Deep SVDD, REPEN, RDP, GOAD, USAD, TimesNet, Anomaly Transformer, DCdetector…), sous une API fit / decision_function à la PyOD, avec un banc d'essai de recherche ; PyTorch, dépendances épinglées anciennes et dernière release en 2023.
- **Dinomaly** — Code de Dinomaly (CVPR 2025) — détection d'anomalies visuelles multi-classe avec un seul modèle pour toutes les catégories : encodeur DINOv2 à registres gelé, goulot bruité, décodeur à attention linéaire ; 99,6 % d'AUROC image annoncés sur MVTec AD, 98,7 % sur VisA, 89,3 % sur Real-IAD ; points de contrôle fournis, Apache-2.0.
- **Jeux de données d'anomalies** — Annuaire commenté de onze jeux de référence pour la détection d'anomalies — images industrielles (MVTec AD, MVTec AD 2, VisA, Real-IAD), séries temporelles (NAB, SMD, SMAP/MSL, SWaT, TSB-AD) et tabulaire (ADBench, ODDS) — avec, pour chacun, la licence des données et ce qu'elle permet en usage commercial. Rien à installer ; plusieurs jeux sont réservés à la recherche.
- **Kats** — Boîte à outils Python de Meta pour l'analyse de séries temporelles — détection (CUSUM, BOCPD, statistiques robustes, outliers), prévision, extraction de features — mais dernière version publiée en 2022 et paquet PyPI aux dépendances épinglées, classé alpha.
- **Merlion** — Bibliothèque Python de Salesforce « time series intelligence » — prévision, détection d'anomalies et de ruptures sous une interface commune, avec ensembles, post-traitement des scores, AutoML et benchmark — dépôt archivé, plus maintenu depuis la 2.0.4 (juin 2024).
- **Orion** — Bibliothèque Python du Data to AI Lab (MIT) de détection d'anomalies non supervisée sur séries temporelles — pipelines « vérifiés » prêts à l'emploi (AER, TadGAN, LSTM à seuil dynamique, autoencodeurs, matrix profile…), benchmark intégré, statut officiel pre-alpha.
- **patchcore-inspection** — Implémentation de référence d'Amazon Science de PatchCore (CVPR 2022) — banque de mémoire de patchs d'un WideResNet50, réduite par coreset, puis plus proche voisin (Faiss) au test ; scripts d'entraînement et d'évaluation sur MVTec AD, 99,6 % d'AUROC image annoncés pour l'ensemble ; Apache-2.0, dernier commit de la branche principale en mars 2023.
- **PyOD** — Boîte à outils Python unifiée pour la détection d'outliers multivariés — 50+ détecteurs (LOF, Isolation Forest, ECOD, COPOD, autoencodeurs…) sous une API scikit-learn, pour comparer les méthodes au lieu d'en parier une.
- **ruptures** — Bibliothèque Python de détection de ruptures hors ligne — segmente un signal en régimes avec des algorithmes de recherche (PELT, Binseg, BottomUp, Window, Dynp, KernelCPD) combinables à des fonctions de coût (L2, RBF, normale, rang…) ; elle rend des points de changement, pas des scores d'anomalie.
- **STUMPY** — Bibliothèque Python de matrix profile pour l'analyse de séries temporelles — calcul efficace (Numba, parallèle, Dask, GPU) des motifs et des discords (anomalies de forme), de la segmentation et des chaînes temporelles.
- **time-series-anomaly-detector** — Bibliothèque Python open source de Microsoft, issue des algorithmes du service Azure AI Anomaly Detector — détecteurs univariés (résidu spectral, ESD, z-score) et détecteur multivarié à attention sur graphe, exécutés en local ; dépôt archivé et retiré avec le service, plus maintenu.
- **TSB-AD** — Banc d'essai et bibliothèque Python de détection d'anomalies en séries temporelles (NeurIPS 2024) — 1 070 séries univariées et multivariées tirées de 40 jeux, une quarantaine d'algorithmes statistiques, neuronaux et modèles de fondation sous une même fonction, et VUS-PR comme métrique de référence ; sert à comparer et à évaluer, pas à déployer.

### ml/apprentissage-profond
- **accelerate** — Couche HuggingFace qui rend une boucle PyTorch distribuée sans la réécrire — même script du laptop au cluster multi-GPU/multi-nœuds, précision mixte (jusqu'à fp8), FSDP et DeepSpeed à la config.
- **DeepSpeed** — Bibliothèque Microsoft d'optimisation de l'entraînement (et de l'inférence) à grande échelle — ZeRO shardle les états entre GPU pour entraîner des modèles à des dizaines/centaines de milliards de paramètres, avec offload CPU/NVMe, 3D-parallelism et précision mixte.
- **JAX** — Calcul numérique et différentiation automatique sur accélérateurs — NumPy compilé par XLA via jit/grad/vmap/pmap (GPU/TPU) ; socle des gros entraînements de recherche.
- **Keras** — API de deep learning de haut niveau, multi-backend (Keras 3) — le même code de modèle s'exécute sur JAX, TensorFlow ou PyTorch ; construire, entraîner et exporter un réseau vite, sans s'enfermer dans un framework.
- **pykan** — Implémentation officielle de référence des Kolmogorov-Arnold Networks (sur PyTorch) — splines apprenables sur les arêtes, raffinement de grille, sparsification et extraction de formule symbolique ; orientée ML scientifique plus que performance.
- **PyTorch** — Framework de deep learning de référence — tensors GPU et autograd, API Python pythonique (define-by-run) ; torch.compile pour la perf, écosystème dominant en recherche.
- **PyTorch Lightning** — Surcouche d'organisation de PyTorch — sépare la logique du modèle de l'ingénierie d'entraînement (boucle, multi-GPU, mixed precision, checkpointing) via le Trainer ; moins de boilerplate, runs reproductibles, du laptop à 1000+ GPU sans changer le code.
- **TensorFlow** — Framework de deep learning de Google — graphe optimisé et déploiement industriel (Serving, Lite, TPU, JS) ; Keras 3 comme API multi-backend de haut niveau.

### ml/embeddings
- **FastEmbed** — Bibliothèque d'embeddings en process de Qdrant (Apache-2.0) — ONNX Runtime sans PyTorch, dense, sparse, late-interaction et rerankers ; CPU par défaut.
- **Infinity** — Serveur d'embeddings, de rerankers, de CLIP et de ColPali (MIT, Michael Feil) — API REST de type OpenAI, moteurs PyTorch, ONNX et CTranslate2 ; couverture large mais une seule version en douze mois et un mainteneur unique.
- **sentence-transformers** — Framework d'embeddings de phrases (SBERT) — encode textes et images en vecteurs pour la recherche sémantique, le clustering et le re-ranking ; bi-encoders et cross-encoders prêts à l'emploi.
- **Text Embeddings Inference** — Serveur d'inférence d'embeddings, de rerankers et de classifieurs de Hugging Face (Rust, Apache-2.0) — batching par tokens, images CPU et GPU, API HTTP et gRPC, mode hors-ligne ; v1.9.4 en septembre 2026.

### ml/eval
- **evaluate** — Bibliothèque HuggingFace de métriques d'évaluation ML prêtes à l'emploi — accuracy, F1, BLEU, ROUGE, exact match… chargées depuis le Hub via une API unique load/compute, comparables d'un projet à l'autre.
- **seqeval** — Calcul des métriques d'étiquetage de séquence au niveau entité (F1, precision, recall) pour la NER et le chunking — schémas IOB1/2, IOE1/2, IOBES, BILOU, mode strict compatible conlleval ; la référence pour scorer un tagger.

### ml/feature-store
- **Feast** — Feature store open-source (Python) : définit, matérialise et sert des features ML de façon cohérente entre entraînement (offline store) et inférence temps réel (online store), au-dessus de l'infra existante (Redis, BigQuery, Snowflake, S3…).

### ml/graphe
- **PyKEEN** — Bibliothèque Python (MIT) pour entraîner et comparer des plongements de graphes de connaissances — 40 modèles dont TransE et RotatE, 37 jeux de données, optimisation d'hyperparamètres avec Optuna ; dernière release en avril 2025.
- **PyTorch Geometric** — Bibliothèque de référence de deep learning sur graphes pour PyTorch — couches de message passing (GCN, GAT, GraphSAGE…), mini-batching par voisinage et datasets de graphes prêts à l'emploi pour construire et entraîner des GNN.

### ml/hub
- **datasets** — Bibliothèque HuggingFace de chargement et traitement de datasets — backend Apache Arrow memory-mappé et mode streaming pour des jeux plus grands que la RAM, une ligne pour charger texte/image/audio depuis le Hub.
- **HuggingFace** — Hub et bibliothèques au-dessus des frameworks DL — 1M+ modèles/datasets pré-entraînés, transformers/datasets/accelerate/PEFT ; charger, fine-tuner et partager un modèle en quelques lignes.

### ml/hyperopt
- **Hyperopt** — Optimisation d'hyperparamètres distribuée historique : recherche TPE (Parzen) sur espaces conditionnels, parallélisable via MongoDB/Spark ; mature mais peu maintenu.
- **Optuna** — Optimisation d'hyperparamètres define-by-run : recherche bayésienne (TPE, GP) et élagage des essais (Hyperband, median), parallélisable.
- **Ray Tune** — Optimisation d'hyperparamètres distribuée sur Ray : schedulers à arrêt précoce (ASHA, PBT, HyperBand) et intégration des moteurs de recherche (Optuna, Hyperopt) à l'échelle du cluster.

### ml/interpretabilite
- **Captum** — Bibliothèque d'interprétabilité officielle de PyTorch (Meta) — une trentaine de méthodes d'attribution unifiées (Integrated Gradients, DeepLift, GradCAM, Shapley, TracIn) applicables à n'importe quel modèle PyTorch, entrées comme couches ou neurones.
- **interpreto** — Boîte à outils d'explicabilité post-hoc pour modèles de langage HuggingFace (BERT → LLM) — réunit attributions et méthodes à base de concepts sous une API unique, avec un pipeline concept de bout en bout (extraction d'activations → apprentissage → interprétation → scoring) rare ailleurs.
- **LIME** — Explications locales model-agnostic par surrogate linéaire — perturbe autour d'un point et ajuste un modèle simple interprétable ; rapide et générique (tabulaire, texte, image), mais explications instables et purement locales ; dépôt sans commit depuis juillet 2021, dernière release en juin 2020 — préférer SHAP.
- **nnsight** — Bibliothèque d'intervention sur les internes d'un réseau PyTorch — capture et modifie activations et gradients via un contexte à exécution différée, et sait exécuter ces interventions à distance sur des modèles trop gros pour la machine locale (infrastructure NDIF).
- **SAELens** — Écosystème dédié aux sparse autoencoders sur modèles de langage — entraînement, catalogue de SAE pré-entraînés et outillage d'analyse des features, en intégration étroite avec TransformerLens.
- **SHAP** — Bibliothèque d'explicabilité fondée sur les valeurs de Shapley — attributions locales cohérentes (qui somment à la prédiction) pour n'importe quel modèle, avec un TreeSHAP exact et rapide pour les ensembles d'arbres.
- **TransformerLens** — Bibliothèque de référence de l'interprétabilité mécaniste des Transformers — expose les activations et les poids en notation canonique (têtes séparées, flux résiduel décomposé) avec un système de hooks, pour rétro-concevoir les circuits appris.

### ml/maintenance
- **Jeux de données PHM** — Annuaire commenté de huit jeux de référence pour la maintenance prédictive — turboréacteurs simulés (C-MAPSS), roulements (CWRU, PRONOSTIA/FEMTO, IMS, XJTU-SY, Paderborn), batteries (NASA PCoE) et sons de machines (MIMII) — avec, pour chacun, la licence des données, le mode d'accès et ce qu'elle permet en usage commercial. Rien à installer ; un seul jeu interdit l'usage commercial par une licence écrite, mais la plupart n'en portent aucune.
- **PyBaMM** — Bibliothèque Python de simulation de batteries par modèles physiques (SPM, SPMe, DFN, MPM, MSMR…) : un cadre pour écrire et résoudre des équations différentielles, une bibliothèque de modèles et de jeux de paramètres, des outils d'expériences de cyclage ; les modèles de vieillissement (SEI, dépôt de lithium, perte de matière active) y sont des options, pas de l'apprentissage.

### ml/monitoring
- **Deepchecks** — Bibliothèque Python de validation continue pour le ML — suites de checks sur données et modèles tabulaires, NLP et vision, avec conditions pass/fail rejouables en CI ; cœur AGPL-3.0, monitoring auto-hébergé limité à un modèle, évaluation de LLM et fonctions premium commerciales.
- **Evidently** — Framework open-source d'évaluation et de monitoring ML/LLM en Python — 100+ métriques pour détecter la dérive de données, mesurer qualité et performance et générer rapports et tableaux de bord, de l'expérimentation à la production.
- **NannyML** — Bibliothèque Python open source d'estimation de performance sans vérité terrain (CBPE, DLE) et de détection de dérive univariée et multivariée sur données tabulaires — édition libre figée depuis juillet 2025, fonctions avancées réservées à NannyML Cloud.

### ml/nlp
- **NLTK** — Bibliothèque NLP classique et pédagogique en Python — tokenisation, stemming, POS, corpus et algorithmes de référence, riche pour l'enseignement et le prototypage linguistique.
- **pytorch-crf** — Couche CRF (champ aléatoire conditionnel) pour PyTorch — modélise les dépendances entre labels voisins et décode par Viterbi ; brique de sortie classique d'un tagger d'étiquetage de séquence.
- **sentencepiece** — Tokeniseur sous-mot de Google, indépendant de la langue — BPE et modèle Unigram entraînés directement sur du texte brut (Unicode/octets, sans pré-tokenisation), implémentation C++ et bindings Python.
- **SetFit** — Few-shot text classification sans prompt — fine-tuning contrastif d'un sentence-transformer puis tête de classification ; performant avec quelques dizaines d'exemples, sans LLM.
- **spaCy** — Bibliothèque NLP industrielle en Python — pipelines pré-entraînés multilingues (tokenisation, POS, dépendances, NER) rapides et prêts à l'emploi, intégrables avec les transformeurs.

### ml/non-supervise
- **hdbscan** — Implémentation de référence de HDBSCAN — clustering par densité hiérarchique qui découvre le nombre de clusters, gère les densités hétérogènes et isole le bruit, avec un seul paramètre intuitif (taille minimale de cluster).
- **PaCMAP** — Réduction de dimension préservant structure locale ET globale — projette en 2-3D via des paires mid-near, plus fidèle à la topologie d'ensemble que t-SNE et UMAP, et scalable.
- **umap-learn** — Réduction de dimension non linéaire par apprentissage de variété (UMAP) — projette en 2-3D pour la visualisation ou en k dimensions pour le pré-traitement, en préservant mieux la structure globale que t-SNE et bien plus vite.

### ml/orchestration
- **Flyte** — Orchestrateur de workflows ML/data Kubernetes-natif (backend Go, SDK Python flytekit) : tâches fortement typées, conteneurisées et versionnées, isolation des ressources et cache d'exécution ; projet gradué LF AI & Data, édition entreprise Union.ai.
- **Metaflow** — Framework ML human-centric de Netflix (Python) : des flows à étapes qui s'exécutent en local puis scalent sans changer le code sur AWS Batch / Step Functions / Kubernetes ; versionnage, artefacts et reprise intégrés. Édition managée via Outerbounds.
- **ZenML** — Framework MLOps open-source (Python) qui découple le code des pipelines de l'infrastructure : un même pipeline tourne en local puis sur n'importe quel backend (Kubernetes, Airflow, cloud) via des stacks composables ; orchestre les outils MLOps existants derrière une abstraction unique.

### ml/plateforme
- **Alteryx** — Préparation, enrichissement et analyse de données en flux visuels sans code, pour analystes métier : Designer sur poste Windows, Server pour publier et planifier, Analytics Cloud pour la version managée.
- **AWS SageMaker** — Écosystème ML natif d'AWS : notebooks, entraînement distribué, réglage, registre et endpoints d'inférence managés, réunis avec les services data d'AWS sous SageMaker Unified Studio ; descend sur site par Outposts.
- **Databricks** — Plateforme lakehouse bâtie sur Spark et Delta Lake, managée sur AWS, Azure ou GCP : data engineering, SQL analytique et ML dans un même espace, gouvernés par Unity Catalog ; très technique, et sans auto-hébergement.
- **Dataiku** — Plateforme data et IA de bout en bout, auto-hébergeable : un même projet se construit en interface visuelle ou en Python, R et SQL, avec préparation, entraînement, déploiement et gouvernance sous une seule console et un seul modèle de droits.
- **DataRobot** — Plateforme d'AutoML et de MLOps : elle entraîne et classe des dizaines de modèles candidats, puis déploie et surveille celui qu'on retient ; auto-hébergeable sur Kubernetes ou managée.
- **Google Cloud Vertex AI** — Écosystème ML natif de Google Cloud : entraînement, registre, pipelines et endpoints managés, plus l'accès aux modèles Gemini ; une partie seulement descend sur site, sur l'appliance air-gapped de Google Distributed Cloud.
- **Kubeflow** — Boîte à outils ML open source sur Kubernetes (CNCF, gradué en 2026) — notebooks, pipelines sur Argo Workflows, entraînement distribué, optimisation d'hyperparamètres, registre et serving derrière un tableau de bord multi-utilisateurs ; se déploie composant par composant, l'installation complète est lourde à opérer.
- **Microsoft Azure Machine Learning** — Écosystème ML natif d'Azure : espaces de travail, entraînement, registre et endpoints managés, pilotables en SDK Python ou en YAML ; seul des trois clouds à faire tourner entraînement et inférence sur un Kubernetes déjà en place, par Azure Arc.
- **Snowflake** — Entrepôt de données managé à stockage et calcul séparés, devenu plateforme : Snowpark exécute du Python dans le moteur, Cortex y ajoute des fonctions LLM en SQL, Snowflake ML l'entraînement et le registre de modèles ; aucun auto-hébergement.

### ml/rl
- **Acme** — Framework de recherche RL de Google DeepMind (JAX/TF) — composants modulaires (acteurs, learners, replay Reverb) pour prototyper puis distribuer des agents, du single-process au massivement parallèle ; maintenance très ralentie depuis 2022.
- **Gymnasium** — Standard d'API pour les environnements de RL à agent unique (successeur d'OpenAI Gym, par la Farama Foundation) — interface reset/step uniforme + environnements de référence (classic control, Box2D, MuJoCo, Atari) ; le contrat commun entre agents et environnements.
- **OpenSpiel** — Collection DeepMind d'environnements et d'algorithmes pour les jeux — 70+ jeux (information parfaite/imparfaite, coopératifs, multi-agents) et les algos de référence (CFR, MCTS, fictitious play, exploitabilité) ; cœur C++ avec bindings Python.
- **RLax** — Briques mathématiques de RL en pur JAX (DeepMind) — pertes TD, returns, policy gradients, RL distributionnel à composer dans sa propre boucle jit/vmap ; le Lego bas niveau du chercheur, à l'opposé du clé en main de Stable-Baselines3.
- **Stable-Baselines3** — Implémentations fiables et testées d'algorithmes de RL en PyTorch (PPO, A2C, DQN, SAC, TD3, DDPG) — API homogène sur environnements Gymnasium ; la boîte à outils par défaut pour entraîner un agent sans réimplémenter.
- **TF-Agents** — Bibliothèque RL officielle de l'écosystème TensorFlow — agents prêts à l'emploi (DQN, PPO, SAC, REINFORCE), drivers et replay buffers sous une API homogène ; l'équivalent TensorFlow de Stable-Baselines3, en déclin avec son écosystème.

### ml/series-temporelles
- **darts** — Bibliothèque de prévision unifiée — une même API fit/predict de l'ARIMA aux réseaux de neurones (PyTorch Lightning), avec backtesting, covariables et détection d'anomalies.
- **neuralforecast** — Prévision par réseaux de neurones (Nixtla) — 30+ architectures récentes (NHITS, NBEATS, TFT, PatchTST) sur PyTorch, GPU, prévision probabiliste et covariables.
- **pmdarima** — AutoARIMA pur Python façon auto.arima de R — sélection automatique des ordres (p,d,q)(P,D,Q) par tests de racine unitaire et critère d'information, sur une interface scikit-learn ; wrap de statsmodels.
- **Prophet** — Modèle de prévision additif (tendance + saisonnalités + effets calendaires) de Meta — robuste aux données manquantes et aux ruptures de tendance, exploitable sans expertise séries temporelles.
- **sktime** — Interface unifiée, façon scikit-learn, pour toutes les tâches d'apprentissage sur séries temporelles — prévision, classification, régression, clustering, détection — avec pipelines, réglage et réduction, et des adaptateurs vers statsmodels, tsfresh, PyOD ou Prophet ; plus de 500 estimateurs.
- **statsforecast** — Prévision statistique ultra-rapide (Nixtla) — AutoARIMA / AutoETS / Theta compilés par Numba, jusqu'à des millions de séries (Spark, Dask, Ray).
- **tsfresh** — Extraction automatique de centaines de caractéristiques d'une série temporelle (statistiques, spectre, dynamique non linéaire), suivie d'un filtrage par tests d'hypothèse à contrôle du taux de fausses découvertes — la table de features qui nourrit un modèle de classification ou de régression.

### ml/serving
- **BentoML** — Framework Python de packaging et de service de modèles — transforme n'importe quel modèle (ML, LLM, pipelines multi-modèles) en API d'inférence, du prototype au déploiement scalable (BentoCloud / Kubernetes).
- **KServe** — Plateforme d'inférence standard sur Kubernetes (CNCF) — déploiement déclaratif via la CRD InferenceService, autoscaling serverless jusqu'à zéro (Knative), multi-framework, prédictif et génératif.
- **LiteRT** — Runtime d'inférence de Google pour modèles .tflite (ex TensorFlow Lite, renommé en 2024), cœur C++ avec API Python, Kotlin, JavaScript et Swift : CPU via XNNPACK, GPU et NPU selon la plate-forme, conversion PyTorch par litert-torch encore en bêta, aucun serveur intégré ; Apache-2.0.
- **NVIDIA Triton** — Serveur d'inférence multi-framework de NVIDIA (TensorRT, PyTorch, ONNX, TensorFlow…) — batching dynamique et exécution concurrente sur GPU/CPU, optimisé débit/latence ; intégré à la plateforme Dynamo.
- **ONNX Runtime** — Moteur d'inférence cross-plateforme de Microsoft pour modèles au format ONNX — un même modèle exporté tourne sur CPU, GPU et accélérateurs variés via des Execution Providers (CUDA, TensorRT, OpenVINO, DirectML…), du serveur à l'edge.
- **OpenVINO** — Boîte à outils d'inférence d'Intel en C++, API Python, C et Node.js : lit ONNX, PyTorch, TensorFlow et TFLite, optimise pour CPU, GPU intégré et NPU Intel, avec un plug-in CPU ARM listé comme supporté mais sans support AMD ; quantification NNCF et serveur OpenVINO Model Server ; Apache-2.0.
- **Ray Serve** — Bibliothèque de serving scalable bâtie sur Ray : déploiements Python framework-agnostiques, composition multi-modèles (deployment graphs) et autoscaling, du prototype au cluster.
- **Seldon Core** — Plateforme de serving et d'orchestration d'inférence sur Kubernetes — graphes d'inférence multi-étapes, explicabilité et monitoring ; passée en licence source-available (BSL) depuis 2024.
- **TensorFlow Serving** — Serveur d'inférence haute performance pour modèles TensorFlow/Keras — API REST et gRPC, versionnage et batching de modèles, cœur C++ éprouvé ; intégré à TFX.
- **TensorRT** — SDK NVIDIA d'optimisation et d'exécution d'inférence sur GPU NVIDIA — compile un réseau en moteur optimisé (fusion de couches, quantization FP8/INT8, sélection de kernels) pour une latence et un débit maximaux ; cœur propriétaire, composants OSS Apache-2.0, décliné en TensorRT-LLM.
- **TorchServe** — Serveur de modèles PyTorch (handlers Python, frontend Java) — packaging .mar, batching et versionnage ; projet archivé et non maintenu depuis août 2025.

### ml/socle
- **River** — ML en ligne / streaming en Python — apprentissage incrémental échantillon par échantillon (learn_one/predict_one) couvrant classification, régression, clustering, détection d'anomalies et de dérive ; issu de la fusion creme + scikit-multiflow.
- **Scikit-Learn** — Boîte à outils ML généraliste en Python — une API fit/predict unifiée pour modèles supervisés, clustering, décomposition (PCA…), preprocessing et métriques.

### ml/tabulaire
- **CatBoost** — Gradient boosting Yandex avec gestion native des variables catégorielles (encodage ordonné) et arbres symétriques ; robuste avec peu de tuning.
- **category_encoders** — Encodeurs catégoriels compatibles scikit-learn — Target, Weight of Evidence, James-Stein, CatBoost, hashing — pour les variables à forte cardinalité.
- **Featuretools** — Ingénierie de features automatisée par Deep Feature Synthesis : empile des primitives d'agrégation et de transformation sur des données relationnelles/temporelles pour générer des centaines de variables — dépôt archivé, plus maintenu par Alteryx.
- **imbalanced-learn** — Rééchantillonnage pour classes déséquilibrées, API compatible scikit-learn — SMOTE et variantes, undersampling, méthodes combinées et ensembles rééquilibrés, dans un Pipeline qui cantonne le resampling au pli d'entraînement.
- **LightGBM** — Gradient boosting Microsoft optimisé vitesse et mémoire : croissance des arbres par feuille (leaf-wise) et binning histogramme, taillé pour les gros volumes.
- **scikit-survival** — Analyse de survie « machine learning » au-dessus de scikit-learn — Cox pénalisé, forêts de survie aléatoires, gradient boosting et SVM de survie, avec les métriques adaptées à la censure (indice de concordance, AUC dynamique, score de Brier) ; licence GPL-3.0.
- **XGBoost** — Implémentation de référence du gradient boosting : optimisée, régularisée et distribuée (Spark, Dask, Ray) ; cheval de bataille des compétitions sur données tabulaires.

### ml/tracking
- **Aim** — Tracker d'expériences open-source léger et auto-hébergé — UI de comparaison rapide sur des centaines de milliers de runs, sans dépendance à un SaaS.
- **ClearML** — Plateforme MLOps open-source tout-en-un — tracking automatique sans code, plus gestion de données, pipelines, orchestration d'agents et serving.
- **Comet** — Plateforme SaaS de suivi d'expériences ML couplée à l'observabilité LLM (Opik, open-source) — du tracking classique au monitoring d'applications génératives.
- **MLflow** — Plateforme open-source de cycle de vie ML et LLM (Apache-2.0, Linux Foundation) — suivi d'expériences, registre de modèles et déploiement ; pour les applications LLM, traces, registre de prompts, juges, jeux de questions et passerelle avec budgets ; agnostique au framework et au cloud.
- **TensorBoard** — Boîte à outils de visualisation d'entraînement de TensorFlow — courbes de scalaires, histogrammes, graphe du modèle, images et projecteur d'embeddings depuis des event files locaux ; branché à PyTorch via torch.utils.tensorboard.
- **Weights & Biases** — Plateforme SaaS de suivi d'expériences et de visualisation — dashboards riches, sweeps d'hyperparamètres, artefacts et registre de modèles ; référence en R&D deep learning.

### ml/vision
- **albumentations** — Bibliothèque d'augmentation d'images rapide — 70+ transformations gérant nativement boîtes, masques et keypoints (détection, segmentation), au-dessus d'OpenCV ; dépôt MIT archivé, la suite est AlbumentationsX (AGPL-3.0 ou licence commerciale).
- **Detectron2** — Plateforme de détection et segmentation de Meta AI (FAIR) sur PyTorch — implémentations de référence Faster/Mask R-CNN, RetinaNet, panoptique, modulaires et étendables via un model zoo ; la base recherche quand on veut customiser l'architecture.
- **Kornia** — Bibliothèque de vision par ordinateur différentiable pour PyTorch — opérations classiques (filtres, géométrie) et augmentations rendues différentiables sur GPU, intégrables dans le graphe d'autograd ; la CV qui se branche dans l'entraînement.
- **OpenCV** — Bibliothèque de vision par ordinateur classique de référence — traitement d'images, géométrie, calibration, détection de features et vidéo, cœur C++ optimisé exposé en Python ; le couteau suisse de la CV hors deep learning.
- **supervision** — Boîte à outils CV model-agnostic de Roboflow — API Detections unifiée, annotateurs, suivi (ByteTrack), zones et comptage qui se branchent sur n'importe quel modèle (YOLO, Detectron2, SAM, Transformers) ; la colle entre un détecteur et une application.
- **timm** — La plus grande collection de backbones vision pour PyTorch — ResNet, EfficientNet, ConvNeXt, ViT, Swin… avec poids pré-entraînés et API create_model unifiée ; la référence du transfert d'apprentissage en vision.
- **torchvision** — Bibliothèque vision officielle de PyTorch — datasets, modèles pré-entraînés (backbones CNN et ViT) et transformations d'images (transforms.v2) intégrés au tenseur ; le point de départ d'un projet vision PyTorch.

### network/acces-distant
- **frp** — Tunnel inverse (Apache-2.0) : publier un service placé derrière un NAT à travers un serveur joignable, en TCP, UDP, HTTP ou HTTPS.
- **Headscale** — Serveur de contrôle auto-hébergé, libre (BSD-3), pour les clients Tailscale : réseau maillé WireGuard sans compte chez l'éditeur.
- **NetBird** — Réseau maillé WireGuard auto-hébergeable avec console web, SSO et règles d'accès ; client BSD-3, serveurs AGPL-3.0.
- **WireGuard** — Protocole et outils VPN (GPL-2.0 dans le noyau Linux) : tunnel chiffré sur UDP, une paire de clés par machine, configuration courte, sans distribution de clés.

### network/analyse
- **Sniffnet** — Moniteur de trafic réseau en Rust avec interface graphique multiplateforme : qui parle à qui, ports, protocoles, volumes, filtres, notifications et import/export PCAP.
- **Wireshark** — Analyseur de paquets de référence (GPL-2.0, C) : capture en direct ou lecture de fichiers, dissection protocole par protocole, filtres d'affichage et statistiques, avec TShark en ligne de commande.

### network/transfert
- **croc** — Transfert de fichiers de machine à machine par phrase de passe : chiffrement de bout en bout via PAKE, relais public ou auto-hébergé, reprise sur interruption, un seul binaire.

### observability/supervision
- **Alertmanager** — Routeur d'alertes open-source (Apache-2.0, Go) du projet Prometheus — dédoublonne, regroupe, inhibe et met en silence les alertes reçues, puis les route vers le bon récepteur (courriel, PagerDuty, OpsGenie…) ; cluster haute disponibilité.
- **Beszel** — Hub de supervision de serveurs léger (Go, MIT) : CPU, mémoire, disque, réseau, température, statistiques des conteneurs Docker, historique et alertes, en architecture hub + agents.
- **Grafana** — Plateforme open-source de dashboards et d'observabilité (AGPL-3.0) — visualise métriques, logs et traces depuis 150+ sources (Prometheus, Loki, InfluxDB, Postgres…) ; alerting intégré, self-host ou Grafana Cloud.
- **Jaeger** — Plateforme de traçage distribué open-source (Apache-2.0, Go), projet gradué de la CNCF — Jaeger v2 est une distribution du Collector OpenTelemetry avec son interface web ; reçoit OTLP, Jaeger et Zipkin, stocke dans OpenSearch, Elasticsearch ou Cassandra.
- **Kibana** — Interface web de la suite Elastic (triple AGPL / SSPL / ELv2) — explore (Discover), visualise (Lens, dashboards) et alerte sur les données d'Elasticsearch ; ne fonctionne qu'avec lui.
- **Loki** — Système open-source d'agrégation de logs (AGPLv3) inspiré de Prometheus — indexe des labels plutôt que le contenu, stocke des chunks compressés sur object store ; horizontalement scalable, requêté en LogQL et visualisé dans Grafana.
- **Netdata** — Agent de supervision temps réel (GPLv3+, Go, C, Rust) — métriques à la seconde d'hôtes, conteneurs et applications sans configuration, tableau de bord local sur le port 19999, alertes locales ; interface sous licence propriétaire NCUL1, Netdata Cloud optionnel.
- **OpenTelemetry** — Cadre d'observabilité open-source (Apache-2.0, CNCF) neutre vis-à-vis des fournisseurs — spécification, protocole OTLP, SDK, instrumentation automatique et Collector qui reçoit, traite et exporte traces, métriques et logs ; n'est pas un backend.
- **Prometheus** — Système de supervision et base de séries temporelles open-source (Apache-2.0, Go) — scrape les métriques exposées en HTTP, modèle de données à labels, requêtes PromQL, règles d'alerte transmises à Alertmanager ; stockage local mono-nœud, sans cluster natif.
- **Tempo** — Backend de traces distribuées open-source (AGPL-3.0, Go) de Grafana Labs — stockage sur object store sans index, accepte OTLP, Jaeger et Zipkin, requêté en TraceQL depuis Grafana ; mode monolithique ou microservices, Grafana Cloud Traces pour le managé.
- **Uptime Kuma** — Surveillance de disponibilité auto-hébergée (MIT, Node.js) — sondes HTTP, TCP, ping, DNS, push et conteneurs Docker, notifications vers plus de 90 services, pages de statut publiques ; interface web, sonde de l'extérieur uniquement.
- **VictoriaMetrics** — Base de séries temporelles et stockage long terme compatible Prometheus (Apache-2.0, Go) — binaire unique sans dépendance ou version cluster, ingestion remote write, requêtes PromQL et MetricsQL ; édition Enterprise et VictoriaMetrics Cloud.
- **Zabbix** — Plateforme de supervision distribuée d'entreprise (AGPL-3.0 depuis la 7.0, C, PHP, Go) — serveur, agents actifs ou passifs, collecte sans agent (SNMP, IPMI), modèles, déclencheurs et tableaux de bord sur MySQL, MariaDB ou PostgreSQL ; proxies pour les sites distants.

### security/analyse
- **Dependency-Track** — Plateforme OWASP (Apache-2.0, Java) qui ingère des SBOM CycloneDX et suit dans la durée les vulnérabilités des composants d'un portefeuille de projets, avec alertes sur les nouvelles CVE, politiques et VEX — elle ne scanne rien elle-même, exige PostgreSQL, et sa documentation hors ligne est encore incomplète.
- **Gitleaks** — Détecteur de secrets dans un dépôt Git, un répertoire ou un flux (MIT, Go) : 222 règles par défaut en expressions régulières, entropie et mots-clés, hook pre-commit, aucune vérification en ligne — mais l'auteur l'a déclaré « complet », sans nouvelles fonctions, et travaille sur son successeur Betterleaks ; l'action GitHub officielle n'est pas en MIT.
- **Grype** — Scanner de vulnérabilités d'Anchore (Apache-2.0, Go) pour images, répertoires et SBOM — il lit un SBOM produit par Syft et le compare à une base quotidienne de 18 sources, importable à la main pour un site isolé ; il ne cherche ni secrets ni configurations, et refuse de scanner avec une base de plus de 5 jours.
- **Semgrep** — Analyse statique de code par motifs, en édition communautaire (moteur LGPL-2.1, Semgrep Inc.) : règles YAML, plus de 30 langages dont Python, sorties SARIF et JSON, utilisable hors ligne avec des règles locales — mais sans analyse entre fichiers ni entre fonctions, et avec des règles du registre sous une licence d'usage interne qui interdit de les redistribuer.
- **Strix** — Outil de test d'intrusion par agents LLM (Apache-2.0, Python) — attaque une application depuis son code, son URL ou son contrat d'API, dans un bac à sable Docker, et valide les failles trouvées par une preuve d'exploitation, avec un modèle au choix, dont un modèle local.
- **Trivy** — Scanner tout-en-un d'Aqua Security (Apache-2.0, Go) : vulnérabilités, secrets, configurations IaC et licences d'une image, d'un dépôt, d'un système de fichiers ou d'un SBOM, avec génération CycloneDX et SPDX et une base miroitable hors ligne — mais sa release, ses actions GitHub et ses images Docker Hub ont été compromises du 2026-03-19 au 2026-03-23 (versions sûres publiées).

### security/auth
- **Authelia** — Portail d'authentification et de SSO placé devant un reverse proxy (forward auth pour Traefik, Caddy et Nginx) : mot de passe plus MFA (TOTP, WebAuthn, Duo), utilisateurs en fichier ou LDAP, et fournisseur OIDC certifié — pas de SAML, pas de déconnexions OIDC (Apache-2.0, Go, communautaire, aucune offre payante).
- **Authentik** — Fournisseur d'identité à flux configurables : OIDC, SAML, LDAP, SCIM, RADIUS et proxy avec forward auth pour Traefik, Caddy et Nginx, sur PostgreSQL seul (MIT, Python, Authentik Security) — audit renforcé, PAM, mTLS et synchronisation Entra ou Google sont réservés à l'édition Enterprise, 5 $ par utilisateur et par mois.
- **Keycloak** — Fournisseur d'identité complet : OIDC, OAuth 2.0 et SAML 2.0, fédération LDAP et Active Directory, courtage vers d'autres fournisseurs, MFA (TOTP, WebAuthn, passkeys) et plusieurs realms (Apache-2.0, Java sur Quarkus, CNCF incubating) — aucune fonction gardée en édition payante, mais une JVM et une base SQL à exploiter.
- **OPA** — Moteur de politiques généraliste, projet CNCF gradué (Apache-2.0, Go) — les règles s'écrivent en Rego, un langage déclaratif, hors du code des services ; un service ou un agent interroge OPA avec des données JSON et reçoit une décision (autoriser, refuser, ou une valeur structurée), en serveur local, en bibliothèque Go ou en ligne de commande, pour des API, Kubernetes, la CI ou les appels d'outils d'un agent.
- **PyJWT** — Implémentation Python de référence des JSON Web Tokens (RFC 7519) — encode, décode et vérifie des tokens signés (HMAC, RSA, ECDSA, EdDSA) avec validation des claims (exp, aud, iss) ; brique d'auth stateless pour API.

### security/ia
- **bubblewrap** — Outil en ligne de commande Linux (`bwrap`, LGPL) qui lance un programme dans un espace isolé construit à la volée — racine vide dont on monte seulement ce qu'on autorise, espaces de noms séparés, sans root ; brique commune de Flatpak et de sandbox-runtime, mais pas une politique : la protection dépend entièrement des arguments qu'on lui passe.
- **Cisco MCP Scanner** — Scanner de sécurité pour serveurs MCP de Cisco (Apache-2.0) — analyse les outils, prompts et ressources d'un serveur MCP, ou son code source, avec trois moteurs combinables : règles YARA locales, analyse par un LLM au choix (via LiteLLM) et, en option, l'API cloud de Cisco AI Defense ; en ligne de commande ou en serveur REST, avec un mode hors ligne pour la CI.
- **garak** — Scanner de vulnérabilités de LLM par sondes (Apache-2.0, NVIDIA) — une quarantaine de familles de sondes (injection de prompt, jailbreaks, encodages, fuites, génération de code malveillant) lancées contre un modèle local ou distant, avec détecteurs, rapports JSONL et HTML ; la plupart des détecteurs tournent en local, les attaques multi-tours demandent un modèle juge.
- **Guardrails AI** — Bibliothèque Python de validateurs d'entrée et de sortie pour LLM (Apache-2.0) — un `Guard` auquel on branche des validateurs (formats, données personnelles, toxicité, règles métier), plus la génération de données structurées à partir d'un modèle (Pydantic) ; les validateurs sont de simples paquets PyPI depuis la fermeture du Hub le 2026-08-25, et le dépôt n'a plus reçu de fusion sur sa branche principale depuis le 2026-08-26, après le rachat de l'éditeur par Harvey.
- **gVisor** — Noyau applicatif de Google, écrit en Go et exécuté en espace utilisateur (Apache-2.0) — intercepte les appels système d'un conteneur à la place du noyau de l'hôte, via le runtime OCI `runsc` branché sur Docker, containerd ou Kubernetes ; une isolation plus forte qu'un conteneur ordinaire sans machine virtuelle, avec prise en charge des GPU NVIDIA (CUDA) par proxy.
- **NeMo Guardrails** — Framework de garde-fous programmables de NVIDIA (Apache-2.0) — cinq types de rails autour d'un LLM (entrée, dialogue, récupération, exécution, sortie) décrits en YAML et en Colang, avec des rails prêts à l'emploi (sûreté du contenu, jailbreak, thème, PII) ; chaque contrôle sémantique rappelle un LLM, d'où une latence ajoutée.
- **OpenShell** — Runtime de bac à sable pour agents d'IA de NVIDIA (Apache-2.0) — une politique déclarative en YAML appliquée hors de l'agent : Landlock et seccomp pour les fichiers et les appels système, un proxy qui filtre le réseau par hôte, programme, méthode et chemin et ajoute les identifiants à la place de l'agent ; jeune (0.1.4 le 2026-10-13), à passer en mode enforce.
- **Presidio** — Détection et anonymisation de données personnelles dans du texte, des images et des tables (MIT, projet communautaire Data Privacy Stack, ex-Microsoft) — reconnaisseurs par regex et NER (spaCy, Transformers, Stanza), opérateurs de masquage dont un chiffrement réversible, tout en local ; mais anglais seul par défaut et aucun reconnaisseur propre à la France.
- **sandbox-runtime** — Outil en ligne de commande et bibliothèque de bac à sable léger d'Anthropic (Apache-2.0, préversion bêta) — restrictions de fichiers et de réseau au niveau du système d'exploitation, sans conteneur : Seatbelt sur macOS, bubblewrap sur Linux, proxy HTTP et SOCKS5 à liste de domaines ; Windows en alpha.
- **SkillSpector** — Scanner de skills d'agent de NVIDIA (Apache-2.0, Python) — avant installation, cherche injections de prompt, exfiltration, code dangereux et risques de chaîne d'approvisionnement, par analyse statique puis, en option, par un LLM, avec un score de 0 à 100 et des rapports JSON ou SARIF.

### security/recon
- **osint4all** — Annuaire de liens OSINT (CC0, portage GitHub d'une page start.me) : de l'ordre de 78 rubriques et 1 400 liens — générateurs, récupération de hash, confidentialité, recherche de personnes, guides. Ni logiciel, ni service, et sans commit depuis juillet 2022.
- **Web-Check** — Audit d'un site depuis sa seule URL, sans accès privilégié : DNS, TLS, en-têtes de sécurité, technologies détectées, redirections, ports, traceroute, listes de blocage et archives — auto-hébergeable en Docker.

### security/secrets
- **OpenBao** — Serveur de secrets sous MPL-2.0, fork communautaire de HashiCorp Vault (LF Edge puis OpenSSF, Go) : coffre clé-valeur, secrets dynamiques de bases de données, PKI, Transit, scellement Shamir ou auto-unseal, Raft intégré — sans fonction gardée en payant, mais qui diverge volontairement de Vault et ne corrige que sa dernière version.
- **SOPS** — Chiffre les valeurs d'un fichier YAML, JSON, ENV ou INI en laissant clés et structure lisibles (MPL-2.0, Go, CNCF Sandbox) — clés age, PGP, KMS cloud ou Transit de Vault ou OpenBao ; le fichier chiffré se versionne dans Git, mais sans serveur : ni audit, ni révocation, ni rotation automatique.

### signal/audio
- **librosa** — Bibliothèque d'analyse audio et musicale en Python — chargement, STFT, mel-spectrogramme et MFCC, estimation de tempo et de hauteur, séparation harmonique/percussive ; la référence pour extraire des features audio.

### signal/traitement
- **PyWavelets** — Transformées en ondelettes en Python — DWT/IDWT, CWT, décomposition multiniveau et seuillage, avec une large famille d'ondelettes (Daubechies, Morlet, Haar…) ; le standard de l'analyse temps-échelle.
- **scipy.signal** — Module de traitement du signal de SciPy : filtres FIR/IIR (Butterworth…), analyse spectrale (périodogramme, Welch, STFT/spectrogramme), convolution, corrélation et ré-échantillonnage, au-dessus de NumPy.

### skill/knowledge
- **Obsidian** — Base de connaissances personnelle (propriétaire, gratuit en usage perso) : notes markdown locales, liens bidirectionnels et vue en graphe, extensible par plugins ; le socle de ce DevBrain.

### stats/bayesien
- **ArviZ** — Analyse exploratoire et diagnostics des modèles bayésiens, indépendant du moteur — trace plots, R̂, ESS, comparaison LOO/WAIC.
- **PyMC** — Programmation probabiliste en Python — modélisation bayésienne et échantillonnage MCMC (NUTS) sur un backend autodiff (PyTensor).
- **Stan** — Inférence bayésienne haute performance : langage de modélisation dédié compilé en C++, échantillonneur NUTS de référence, piloté depuis Python via CmdStanPy.

### stats/causal
- **CausalImpact** — Effet causal d'une intervention par séries temporelles structurelles bayésiennes — contrefactuel prédit depuis des séries de contrôle.

### stats/exploratoire
- **Fanalysis** — Analyses factorielles descriptives (PCA, CA, MCA) avec aides à l'interprétation façon FactoMineR ; dépôt sans commit depuis juin 2018, resté en v0.0.1 — préférer Prince.
- **Prince** — Analyse factorielle (PCA, CA, MCA, FAMD, MFA, GPA) en API scikit-learn — fit/transform sur DataFrames pandas.

### stats/inference
- **lifelines** — Analyse de survie en Python pur — estimateurs non paramétriques (Kaplan-Meier, Nelson-Aalen) et modèles de régression (Cox à risques proportionnels, AFT) pour modéliser le temps jusqu'à un événement avec données censurées.
- **pingouin** — Tests statistiques simples et lisibles, tailles d'effet incluses — la clarté plutôt que l'exhaustivité, sur pandas.
- **scipy.stats** — Socle bas niveau des tests statistiques et lois de probabilité en Python — p-values, distributions, corrélations, au sein de SciPy.
- **statsmodels** — Modélisation statistique façon R en Python — GLM, séries temporelles, tests de spécification avec tables de résultats détaillées.

### storage/objet
- **Apache Ozone** — Stockage objet distribué d'Apache (Apache 2.0) pour les très gros volumes analytiques sur site : espace de noms à milliards d'objets, accès S3 et système de fichiers Hadoop, erasure coding et cohérence forte par Raft, mais une douzaine de machines au minimum et un S3 sans versioning, Object Lock ni politiques de bucket.
- **AWS S3** — Stockage objet de référence d'AWS : durabilité 11 neuf, scaling quasi illimité et écosystème intégré, mais egress facturé et dépendance au cloud AWS.
- **Ceph** — Plateforme de stockage distribué unifiée (objet, bloc, fichier) : l'API S3 via RADOS Gateway sur un cluster massivement scalable et auto-réparant, au prix d'une exploitation lourde.
- **Cloudflare R2** — Stockage objet managé S3-compatible sans frais d'egress : sortie de données gratuite et intégration native avec Cloudflare Workers.
- **Garage** — Stockage objet S3-compatible léger en Rust conçu pour l'auto-hébergement géo-distribué sur matériel hétérogène : résilient, sans coordination lourde (CRDT), sous AGPLv3.
- **MinIO** — Stockage objet S3-compatible auto-hébergé en Go, sous AGPLv3 : dépôt communautaire archivé et déclaré non maintenu par l'éditeur (2026-04-25), dernière release en octobre 2025 ; la suite est AIStor (propriétaire) ou un fork communautaire.
- **OpenStack Swift** — Stockage objet d'OpenStack (Apache 2.0) : proxy, anneau de placement et réplication ou erasure coding, API native Swift plus S3 par middleware ; maintenu mais historique, pertinent dans un parc OpenStack existant, cohérence à terme et sans cycle de vie ni étiquettes S3.
- **RustFS** — Stockage objet S3-compatible en Rust sous Apache 2.0, qui vise la succession de MinIO : versioning, Object Lock, réplication et mode distribué au catalogue, mais en version stable depuis le 2026-09-16 seulement et avec des failles IAM encore publiées chaque mois.
- **S3Proxy** — Passerelle S3 en Java sous Apache 2.0 qui traduit l'API S3 vers Azure, Google Cloud, OpenStack Swift, SFTP, un autre S3 ou un dossier local, et sert aussi à tester sans AWS : sans stockage propre ni console, avec un seul mainteneur (99 % des commits sur six mois) — une passerelle, pas un moteur.
- **SeaweedFS** — Stockage objet S3-compatible distribué en Go (inspiré de Haystack) optimisé pour des milliards de petits fichiers en accès O(1), sous licence permissive Apache 2.0.
- **Silo** — Fork communautaire de MinIO publié par Pigsty sous AGPL-3.0, avec console web, binaires, paquets et images Docker (`pgsty/silo`, ex-`pgsty/minio`, renommé le 2026-08-06) : un pont de migration pour une installation MinIO existante, mais un seul mainteneur (94 % des commits sur six mois), donc pas un choix pour une nouvelle installation.
- **Versity GW** — Passerelle S3 en Go sous Apache 2.0 qui expose un système de fichiers POSIX, ScoutFS ou Azure Blob comme un serveur S3, ou relaie vers un autre serveur S3 : sans état, sans stockage propre, avec une WebGUI optionnelle et un mode S3 sur RDMA — une passerelle, pas un moteur.

### ui/data-app
- **Dash** — Apps analytiques et dashboards multi-pages : composants réactifs liés par callbacks déclaratifs, rendu Plotly.js sur socle Flask.
- **Gradio** — Démos de modèles ML en quelques lignes (Hugging Face) : composants d'entrée/sortie, file d'attente et streaming intégrés, hébergement sur HF Spaces.
- **Shiny for Python** — Apps réactives à dépendances fines (Posit) : seuls les outputs dont les entrées changent se recalculent ; déployable côté serveur ou full-navigateur (WASM).
- **Streamlit** — Apps data en Python pur : le script se ré-exécute de haut en bas à chaque interaction, widgets et cache intégrés, zéro HTML/JS.

### web/api
- **public-apis** — Annuaire communautaire d'APIs publiques et gratuites (MIT, maintenu depuis 2016) : de l'ordre de 1 700 entrées classées en 52 catégories, dans un seul README — pas un client d'API, pas de service, rien à installer.

### web/backend
- **FastAPI** — Framework web Python asynchrone : API typées sur Starlette + Pydantic, doc OpenAPI générée automatiquement.
- **Flask** — Micro-framework web Python (WSGI) minimaliste et extensible : noyau réduit (routage Werkzeug + templates Jinja2), tout le reste ajouté à la carte par extensions.
- **Uvicorn** — Serveur ASGI Python performant (uvloop/httptools) qui exécute les applications async comme FastAPI.

### web/frontend
- **HTMX** — Bibliothèque hypermedia : des attributs HTML déclenchent des requêtes AJAX et remplacent des fragments de page renvoyés en HTML, pour de l'interactivité riche sans JavaScript lourd.
- **Jinja2** — Moteur de templates Python rapide et expressif : gabarits HTML avec héritage, échappement automatique et expressions proches de Python ; le moteur de templates de Flask.

### web/proxy
- **Caddy** — Serveur web et reverse proxy à HTTPS automatique : un Caddyfile de quelques lignes obtient et renouvelle ses certificats, publics par ACME ou internes par sa propre autorité (Apache-2.0, Go, ZeroSSL) — pas de découverte Docker native, et tout module tiers impose de recompiler le binaire.
- **HAProxy** — Répartiteur de charge TCP et HTTP à haute performance, configuré dans un seul haproxy.cfg (GPL-2.0, C, HAProxy Technologies) — health checks actifs, stick-tables et rechargement sans coupure ; ne sert pas de fichiers statiques, ACME natif encore expérimental, WAF et synchronisation multi-nœuds réservés à l'édition Enterprise.
- **Nginx** — Serveur web et reverse proxy de référence, configuré à la main dans nginx.conf (BSD-2-Clause, C, F5) — le plus déployé, HTTP/3 et ACME en module ; health checks actifs, API dynamique et JWT réservés à NGINX Plus, l'offre payante ; le contrôleur communautaire ingress-nginx pour Kubernetes est archivé depuis le 2026-03-24.
- **Traefik** — Reverse proxy à configuration dynamique : il découvre ses routes dans les labels Docker, dans Kubernetes (Ingress, IngressRoute, Gateway API) ou dans des fichiers (MIT, Go, Traefik Labs) — ACME, tableau de bord et métriques intégrés ; OIDC, JWT, WAF et Let's Encrypt multi-instance sont réservés à l'offre commerciale Traefik Hub.

## Notions — ce qu'il faut comprendre

### data/bi
- **Couche sémantique** — domaines : data-eng, data-sci, ai-eng · alias : couche sémantique, semantic layer, couche de métriques, metrics layer, headless BI

### data/catalogue
- **Catalogue de données et lignage** — domaines : data-eng · alias : catalogue de données, data catalog, metadata catalog, catalogue de métadonnées, lignage de données, lignage colonne, column-level lineage, glossaire métier, gestion des métadonnées

### data/eda
- **EDA automatisée & profiling** — domaines : data-sci, data-eng · alias : EDA, analyse exploratoire, exploratory data analysis, data profiling, profiling de données

### data/fiabilite
- **Architecture médaillon** — domaines : data-eng · alias : medallion, médaillon, architecture médaillon, bronze silver gold, bronze/silver/gold, multi-hop architecture
- **Contrats de données & qualité** — domaines : data-eng · alias : data contract, contrat de données, data quality, qualité des données, freshness, fraîcheur, validation de données
- **ELT vs ETL & idempotence** — domaines : data-eng · alias : ELT, ETL, idempotence, rejouabilité, backfill, rerun
- **Modélisation dimensionnelle** — domaines : data-eng · alias : dimensional modeling, modélisation de Kimball, schéma en étoile, star schema, faits et dimensions, SCD, slowly changing dimensions
- **Versionnage de données** — domaines : data-eng, mlops · alias : data versioning, versionnage de données, DVC, lakeFS, time travel, data lineage

### data/format
- **Partitionnement & layout de données** — domaines : data-eng · alias : partitionnement, partitioning, data layout, layout de données, bucketing, partition pruning, taille de fichiers, small files problem

### data/industrie
- **Indicateurs de fiabilité (MTBF, MTTR, disponibilité)** — domaines : data-sci, mlops · alias : MTBF, MTTR, MTTF, Disponibilité, Taux de panne, Taux de défaillance, Disponibilité inhérente, Mean time between failures
- **OEE et rendement global** — domaines : data-eng, infra-ops · alias : OEE, TRS, TRG, TRE, TEEP, Rendement global, Overall Equipment Effectiveness, Taux de rendement synthétique, Six grandes pertes
- **Protocoles de l'atelier - MQTT, OPC UA et Modbus** — domaines : data-eng, infra-ops · alias : Protocoles de l'atelier : MQTT, OPC UA et Modbus, protocoles industriels, MQTT, OPC UA, Modbus, Sparkplug B, ISA-95, modèle de Purdue, Unified Namespace

### data/ingestion
- **Change Data Capture (CDC)** — domaines : data-eng · alias : CDC, change data capture, capture de changements, log-based replication
- **Ingestion incrémentale et curseurs** — domaines : data-eng · alias : ingestion incrémentale, incremental load, curseur, cursor, watermark, high-water mark, full refresh, attribution window, backfill incrémental

### data/messagerie
- **Architecture pilotée par les événements** — domaines : data-eng · alias : event-driven architecture, EDA, architecture événementielle, pub/sub, at-least-once, exactly-once, dead letter queue, outbox pattern, idempotent consumer, contre-pression

### data/parsing
- **Cascade OCR et contrôle arithmétique des factures** — domaines : data-eng, ai-eng · alias : cascade OCR, OCR en cascade, petit OCR puis gros modèle, OCR first pass, contrôle arithmétique de facture, validation par recalcul, total qui ne se recalcule pas, tri des pages difficiles
- **Couche de texte d'un PDF contre OCR** — domaines : data-eng, ai-eng · alias : text layer, couche de texte, PDF numérique ou scanné, PDF natif contre scan, lire la couche de texte, born-digital, mode auto OCR, PDF cherchable
- **OCR classique vs modèles vision-langage pour documents** — domaines : data-eng, ai-eng · alias : OCR vs VLM, OCR classique ou VLM, pipeline OCR vs VLM, OCR end-to-end, VLM pour l'OCR
- **OCR vision-langage en une passe avec grounding** — domaines : data-eng, ai-eng · alias : grounding OCR, OCR en une passe, single-pass OCR, OCR avec boîtes englobantes, lecture et mise en page en une génération, document grounding, ancrage de blocs
- **Évaluer un OCR** — domaines : data-eng, ai-eng · alias : évaluation d'un OCR, banc de test OCR, CER, taux d'erreur de caractères, F1 de boîtes, IoU 0, 5, vérité terrain OCR, mesurer un OCR, tester un OCR

### data/scraping
- **Web scraping** — domaines : data-eng · alias : scraping, web scraping, crawling, extraction de données web, headless browsing

### data/streaming
- **Stream processing** — domaines : data-eng · alias : stream processing, traitement de flux, windowing, fenêtrage, watermarks, exactly-once, event-time

### database/analytique
- **OLTP, OLAP et lakehouse** — domaines : data-eng, data-sci · alias : OLTP, OLAP, lakehouse, entrepôt de données, data warehouse, data lake, moteur de requête fédéré

### database/graphe
- **Bases graphe — modèles et langages de requête** — domaines : data-eng, ai-eng · alias : {'Bases graphe': 'modèles et langages de requête'}, property graph vs RDF, Cypher GQL Gremlin, langages de requête de graphe, graphe ou relationnel

### database/migration
- **Migrations de schéma** — domaines : data-eng · alias : migration, migrations, schema migration, db migration

### database/orm
- **ORM** — domaines : data-eng · alias : orm, object-relational mapping, mapping objet-relationnel

### database/rdf
- **Données liées et vocabulaires partagés** — domaines : data-eng, ai-eng · alias : Linked Data, Linked Open Data, LOD, données liées, vocabulaires partagés, schema.org, SKOS, Wikidata, PROV-O, réutiliser un vocabulaire, web sémantique
- **Graphe de connaissances** — domaines : data-eng, ai-eng · alias : knowledge graph, KG, graphe de connaissance, base de connaissances en graphe, graphes de connaissances
- **Ontologie** — domaines : data-eng, ai-eng · alias : ontology, ontologies, ontologie formelle, ontologie de domaine, TBox, ABox
- **Ontologies industrielles** — domaines : data-eng, ai-eng · alias : ontologies pour l'industrie, SOSA, SSN, SOSA/SSN, ISA-95, IEC 62264, Asset Administration Shell, AAS, coque d'administration d'actif, IOF, Industrial Ontologies Foundry, jumeau numérique sémantique, Industrie 4.0 sémantique
- **OWL et raisonnement** — domaines : data-eng, ai-eng · alias : OWL, OWL 2, Web Ontology Language, raisonnement, raisonneur, reasoner, inférence, monde ouvert, open world assumption, OWL 2 EL, OWL 2 QL, OWL 2 RL, logique de description
- **RDF et triplets** — domaines : data-eng, ai-eng · alias : RDF, Resource Description Framework, triplet RDF, triplets, triple RDF, Turtle, N-Triples, JSON-LD, graphe nommé, named graph, IRI
- **SHACL** — domaines : data-eng, ai-eng · alias : Shapes Constraint Language, shapes RDF, validation de graphe RDF, validation RDF, node shape, property shape, SHACL-SPARQL
- **SPARQL** — domaines : data-eng, ai-eng · alias : SPARQL 1.1, langage de requête RDF, SPARQL endpoint, point d'accès SPARQL, chemins de propriétés, property paths, SPARQL Update

### database/recherche
- **Index inversé** — domaines : data-eng, ai-eng · alias : inverted index, index inverse, postings list, liste de postings
- **Recherche sémantique** — domaines : data-eng, ai-eng · alias : semantic search, recherche par le sens, recherche dense
- **Recherche vectorielle approximative** — domaines : data-eng, ai-eng · alias : approximate kNN, kNN approximatif, recherche kNN approximative, recherche des plus proches voisins approximative

### database/vecteur
- **Bases de données vectorielles** — domaines : data-eng, ai-eng · alias : vector db, vector store, base vectorielle
- **Index ANN — internes** — domaines : data-eng, ai-eng · alias : ANN, index ANN, HNSW, IVF, PQ, product quantization, approximate nearest neighbor, recherche ANN
- **TurboQuant** — domaines : data-eng, ai-eng · alias : turboquant, turbo quantization, quantification TurboQuant

### devops/ci
- **Pipelines CI-CD on-prem — runners, secrets et artefacts** — domaines : infra-ops, mlops · alias : {'Pipelines CI/CD on-prem': 'runners'}, secrets et artefacts, ci on-prem, runner ci, runners auto-hébergés, pipeline ci-cd on-prem

### devops/conteneur
- **Du Compose à Kubernetes — quand changer d'échelle** — domaines : mlops, infra-ops · alias : compose vers kubernetes, quand passer à kubernetes, migrer de compose à k8s, gitops

### devops/infrastructure
- **Infrastructure as code — configuration, provisionnement et idempotence** — domaines : infra-ops, mlops · alias : {'Infrastructure as code': 'configuration'}, provisionnement et idempotence, infrastructure as code, iac, idempotence, dérive de configuration, provisionnement et configuration

### devops/sauvegarde
- **Sauvegarde 3-2-1** — domaines : infra-ops · alias : règle 3-2-1, sauvegarde, sauvegardes, backup, 3-2-1-1-0, copie hors ligne, test de restauration

### devtools/documentation
- **Diátaxis et docs-as-code** — domaines : ai-eng, mlops, data-eng · alias : Diátaxis, Diataxis, docs as code, documentation as code, docs-as-code, documentation dans le dépôt, quatre types de documentation

### devtools/notebook
- **Notebooks-as-code** — domaines : data-sci, mlops · alias : notebooks as code, jupytext, pairing de notebooks, notebook pairing, notebooks reproductibles, nbstripout

### devtools/paquet
- **Packaging Python et environnements reproductibles** — domaines : data-sci, data-eng, ml-eng, ai-eng, mlops · alias : packaging Python, pyproject.toml, fichier de verrouillage, lockfile, uv.lock, pylock.toml, wheel, sdist, environnement virtuel, venv, miroir PyPI, dépendances en réseau fermé, build reproductible

### devtools/projet
- **ADR et design docs** — domaines : ai-eng, mlops · alias : ADR, ADRs, Architecture Decision Record, Architecture Decision Records, MADR, design doc, RFC, journal des décisions, decision log
- **Backlog, Kanban, Scrum et Shape Up** — domaines : ai-eng, data-eng, mlops · alias : backlog, Kanban, Scrum, Shape Up, méthodes agiles, gestion de backlog, limite de WIP, appetite, betting table, Scrum Guide
- **Boucle de Ralph** — domaines : ai-eng · alias : Ralph, Ralph Wiggum, Ralph Wiggum technique, Ralph loop, ralph-loop, agent en boucle
- **Branches courtes et worktrees pour agents** — domaines : ai-eng, mlops · alias : git worktree, worktrees, trunk-based development, TBD, branches de courte durée, agents en parallèle, isolation par worktree
- **Commits conventionnels, versions et changelog** — domaines : ai-eng, mlops · alias : Conventional Commits, SemVer, Semantic Versioning, Keep a Changelog, CalVer, versionnage sémantique, release automation
- **Cycle de vie d'un projet assisté par agent** — domaines : ai-eng, ml-eng · alias : cycle de vie agentique, workflow agentique, agentic software development lifecycle, cycle projet avec agent, SDLC agentique
- **Développement piloté par la spécification** — domaines : ai-eng · alias : spec-driven development, SDD, développement guidé par les specs, spec-first, specs d'abord
- **Fichiers de contexte pour agents** — domaines : ai-eng · alias : AGENTS.md, CLAUDE.md, context files, fichiers de règles, instructions de dépôt, repository context files, .cursor/rules, .clinerules, CONVENTIONS.md
- **Mesurer un projet - DORA, coût des agents et temps passé** — domaines : mlops, ai-eng · alias : DORA, DORA metrics, four keys, métriques de livraison, coût des agents, jetons, time tracking, suivi du temps, Goodhart
- **Modèle C4** — domaines : ai-eng, mlops, data-eng · alias : C4, C4 model, C4 diagrams, diagrammes C4, Context Containers Components Code, modèle C4 de Simon Brown
- **PRD et user stories** — domaines : ai-eng, data-eng · alias : PRD, product requirements document, document d'exigences produit, user story, user stories, histoires utilisateur, job stories, critères d'acceptation, INVEST
- **Quel skill pour quelle étape** — domaines : ai-eng, ml-eng · alias : choisir un skill, skills par étape du cycle de vie, catalogue de skills, quel skill utiliser
- **Revue, tests et définition de terminé avec un agent** — domaines : ai-eng, ml-eng, mlops · alias : definition of done, DoD, définition de terminé, revue de code d'agent, tests d'abord, test-first avec agent, vérification de code généré
- **Vibe coding contre ingénierie agentique** — domaines : ai-eng, ml-eng · alias : vibe coding, agentic engineering, ingénierie agentique, vibe engineering

### devtools/qualite
- **Typage statique en Python** — domaines : data-sci, data-eng, ml-eng, ai-eng, mlops · alias : Typage statique, typage graduel, gradual typing, type hints, annotations de type, static typing, type checking Python

### llm/agent-de-code
- **BMAD - la méthode** — domaines : ai-eng · alias : BMAD : la méthode, méthode BMAD, BMad Method, Agile AI-Driven Development, AiDD
- **BMAD - tour complet des skills** — domaines : ai-eng · alias : BMAD : tour complet des skills, skills BMAD, commandes BMAD, agents BMAD, modules BMAD, bmad-build, bmad-spec, bmad-ticket

### llm/agents
- **Agent patterns** — domaines : ai-eng · alias : patrons d'agents, agent design patterns, agentic patterns
- **Agent skills** — domaines : ai-eng · alias : skill, skills, agent skill, mémoire procédurale, procedural memory, SKILL.md
- **agent-loops** — domaines : ai-eng · alias : agent loop, boucle d'agent, boucle perception-action, agentic loop
- **Agents de navigation web** — domaines : ai-eng · alias : agent de navigation, agent navigateur, browser agent, web agent, computer use, agents qui naviguent sur le web
- **Architecture deep agent** — domaines : ai-eng · alias : deep agent, agent profond, agents profonds, agents à planification
- **Boucle d'amélioration d'un agent** — domaines : ai-eng, ml-eng · alias : auto-amélioration récursive, recursive self-improvement, RSI, auto-amélioration d'un agent, boucle d'auto-amélioration, scaffold improvement, évolution dirigée
- **Checkpointing et reprise** — domaines : ai-eng · alias : checkpointing, checkpoint, point de reprise, reprise après panne, durable execution, exécution durable, idempotence des outils d'agent, rejeu d'un nœud
- **Code Mode** — domaines : ai-eng · alias : code execution with MCP, programmatic tool calling, appel d'outils par code, exécution de code avec MCP
- **Deep research** — domaines : ai-eng · alias : recherche approfondie, deep research agent, agent de recherche approfondie
- **Harnais d'agent** — domaines : ai-eng · alias : harnais, harness, agent harness, scaffolding, échafaudage, agent scaffold
- **Human-in-the-loop** — domaines : ai-eng · alias : HITL, human in the loop, supervision humaine, validation humaine, intervention humaine
- **Multi-agent systems** — domaines : ai-eng · alias : systèmes multi-agents, multi-agent systems, MAS
- **Preuve formelle et assistant de preuve** — domaines : ai-eng, ml-eng · alias : Lean, Lean 4, assistant de preuve, proof assistant, vérification formelle, preuve vérifiée par machine, Mathlib, formalisation d'un énoncé
- **Reliability patterns** — domaines : ai-eng · alias : patrons de fiabilité, reliability patterns, fiabilité des apps LLM
- **Sous-agents et isolation du contexte** — domaines : ai-eng · alias : sous-agents, subagents, sub-agents, isolation du contexte, context isolation
- **Tool use patterns** — domaines : ai-eng · alias : patrons d'appel d'outils, tool use patterns, function calling patterns
- **tool-use** — domaines : ai-eng · alias : function calling, appel d'outils, tool calling, appel de fonctions

### llm/eval
- **Agent evaluation** — domaines : ai-eng · alias : évaluation d'agents, agent evaluation, agent eval
- **Ce qui change derrière une API** — domaines : ai-eng, mlops · alias : modèle nerfé, nerfed, dérive de service, molettes de service, variation de service, variation de mesure, identifiant épinglé, pinned version, drift d'un LLM en API
- **Choisir le plus petit modèle qui suffit** — domaines : ai-eng, mlops · alias : plus petit modèle qui suffit, choisir un modèle, sélection de modèle LLM, dimensionner un modèle pour une application
- **Code and math benchmarks** — domaines : ai-eng, ml-eng · alias : benchmarks code, benchmarks maths, HumanEval, MBPP, SWE-bench, GSM8K, MATH, AIME, pass@k, éval par exécution
- **Lire un score publié** — domaines : ai-eng, ml-eng · alias : lire un benchmark, score de vitrine, indice composite, version d'indice, banc saturé, score publié, lire un classement de modèles
- **LLM benchmarks** — domaines : ai-eng, ml-eng · alias : bancs d'essai LLM, benchmarks LLM, leaderboard, MMLU, GPQA, BBH, IFEval, MT-Bench, Chatbot Arena, LMArena, HELM
- **LLM eval metrics** — domaines : ai-eng · alias : métriques d'évaluation LLM, évaluation LLM, LLM evaluation, exact match, BLEU, ROUGE, BERTScore, pass@k, G-Eval, offline eval
- **LLM-as-judge** — domaines : ai-eng · alias : LLM as a judge, LLM juge, LLM évaluateur, G-Eval, pairwise comparison, reference-free evaluation, MT-Bench
- **RAG benchmarks** — domaines : ai-eng · alias : benchmarks RAG, bancs d'essai RAG, RGB, CRAG, RAGBench, TRACe, RAGTruth, FRAMES, TREC RAG, robustesse RAG, noise robustness, negative rejection
- **RAG eval** — domaines : ai-eng · alias : RAG evaluation, évaluation RAG, évaluation des pipelines RAG, faithfulness, groundedness, context precision, context recall, answer relevancy

### llm/finetuning
- **Fusion de modèles** — domaines : ai-eng, ml-eng · alias : model merging, merge de modèles, model soups, soupe de modèles, Task Arithmetic, task vectors, TIES-Merging, DARE, SLERP, mergekit, frankenmerge, depth up-scaling, fusion de poids, weight averaging
- **GRPO** — domaines : ml-eng, ai-eng · alias : Group Relative Policy Optimization, optimisation de politique par groupes, optimisation de politique relative par groupe
- **LoRA et QLoRA** — domaines : ml-eng, ai-eng · alias : LoRA, Low-Rank Adaptation, QLoRA, quantized LoRA, adapters LoRA, low-rank adapters
- **PEFT** — domaines : ml-eng, ai-eng · alias : parameter-efficient fine-tuning, fine-tuning paramétriquement efficace, adapters
- **Reward modeling** — domaines : ml-eng, ai-eng · alias : reward model, modèle de récompense, RM, preference model, modèle de préférence, RLAIF
- **RL for LLMs** — domaines : ml-eng, ai-eng · alias : RL for language models, reinforcement learning for LLMs, RL appliqué aux LLM, RL post-training, post-training RL, RLVR
- **RLHF and DPO** — domaines : ml-eng, ai-eng · alias : RLHF, DPO, alignement par préférences, preference tuning, direct preference optimization
- **Récompense vérifiable (RLVR)** — domaines : ml-eng, ai-eng · alias : Reinforcement Learning with Verifiable Rewards, apprentissage par renforcement à récompense vérifiable, récompense vérifiable, verifiable rewards, source de récompense
- **SFT** — domaines : ml-eng, ai-eng · alias : supervised fine-tuning, fine-tuning supervisé, instruction tuning, instruction fine-tuning
- **Sycophancy** — domaines : ai-eng, ml-eng · alias : flagornerie, sycophantie, complaisance des modèles, yes-man, modèle entraîné pour plaire, sycophancy LLM, gaslight sycophancy
- **Synthetic data generation** — domaines : ml-eng, ai-eng · alias : synthetic data, génération de données synthétiques, données synthétiques, self-instruct, evol-instruct, distillation de données
- **Vérificateur externe et loi de Goodhart** — domaines : ml-eng, ai-eng · alias : vérificateur externe, loi de Goodhart, Goodhart, model collapse, effondrement des modèles, effondrement de modèle, juge externe, vérificateur contournable

### llm/memoire
- **Agent memory** — domaines : ai-eng · alias : mémoire d'agent, agent memory, mémoire LLM

### llm/modele
- **Contexte long** — domaines : ai-eng, ml-eng · alias : fenêtre de contexte, longueur de contexte, long context, context window, contexte étendu, lost in the middle, needle in a haystack, NIAH, RULER, longueur effective, context rot, extension de contexte, RoPE scaling, YaRN, interpolation de positions
- **Decoding strategies** — domaines : ai-eng · alias : stratégies de décodage, décodage, sampling, greedy, top-k, top-p, nucleus sampling, beam search, température
- **Effort de raisonnement et courbe coût-qualité** — domaines : ai-eng · alias : effort de raisonnement, reasoning effort, thinkingLevel, réglage d'effort, low medium high xhigh max, budget de réflexion, courbe coût-qualité
- **Généalogie des modèles de langage (2011-GPT-3)** — domaines : ai-eng, ml-eng · alias : généalogie des LLM, histoire des modèles de langage, de 2011 à GPT-3, ancêtres de GPT-2, publication par étapes de GPT-2, staged release, monopole du langage
- **Hallucinations des LLM** — domaines : ai-eng · alias : hallucination, hallucinations, confabulation, confabulations, factualité, fidélité au contexte, faithfulness hallucination, factuality hallucination, SelfCheckGPT, FActScore, entropie sémantique
- **Licences de modèles open weights** — domaines : ai-eng, ml-eng · alias : open weights, poids ouverts, licences de modèles, licence d'un modèle de langage, open-weight licensing, Llama Community License, open washing
- **Perplexity** — domaines : ai-eng · alias : perplexité, PPL
- **Pré-entraînement, affinage et apprentissage en contexte** — domaines : ai-eng, ml-eng · alias : pré-entraînement, pretraining, pré-entraînement et affinage, apprentissage en contexte, zero-shot, one-shot, few-shot prompting, apprentissage à quelques exemples, apprentissage sans exemple, pretrain-then-finetune
- **Reasoning models** — domaines : ai-eng · alias : modèles de raisonnement, reasoning model, large reasoning model, LRM, test-time compute, inference-time scaling, long chain-of-thought, thinking models
- **Scaling laws** — domaines : ai-eng, ml-eng · alias : lois d'échelle, loi d'échelle, scaling law, Chinchilla, Kaplan, compute-optimal
- **Small Language Models** — domaines : ai-eng · alias : SLM, petits modèles de langage, small language model, modèles compacts, edge LLM, on-device LLM
- **Tokenization** — domaines : ai-eng · alias : tokenisation, découpage en tokens, BPE, byte-pair encoding, subword tokenization
- **Vision Language Models** — domaines : ml-eng, ai-eng · alias : VLM, vision-language models, modèles vision-langage, multimodal LLM, MLLM, image-text

### llm/observabilite
- **Canari de dérive d'un LLM en API** — domaines : ai-eng, mlops · alias : canari LLM, canary prompts, jeu de prompts figé, détection de dérive d'un modèle servi, bande de bruit, témoin à poids ouverts
- **LLM observability** — domaines : ai-eng, mlops · alias : observabilité LLM, observabilité des apps LLM, tracing LLM, online eval, monitoring LLM, traces, spans, coûts tokens

### llm/outillage
- **Tarif catalogue contre coût par tâche** — domaines : ai-eng · alias : prix par million de tokens, coût par tâche, coût par tâche accomplie, cost per task, tarif catalogue, prix au token, coût réel d'un LLM

### llm/passerelle
- **LLM caching** — domaines : ai-eng · alias : response caching, cache de réponses LLM, semantic cache, cache sémantique, exact-match cache, GPTCache
- **Routing and cascading** — domaines : ai-eng · alias : routing, query routing, semantic routing, model routing, model cascading, cascade de modèles, routage et cascade

### llm/prompt
- **Chain-of-Thought** — domaines : ai-eng · alias : CoT, chaîne de pensée, raisonnement pas à pas, self-consistency, zero-shot CoT
- **Context engineering** — domaines : ai-eng · alias : ingénierie de contexte, gestion du contexte, context window management
- **Optimisation automatique de prompts** — domaines : ai-eng, ml-eng · alias : prompt optimization, optimiseur de prompts, GEPA, MIPROv2, SIMBA, TextGrad, OPRO, évolution réflexive de prompts, teleprompter
- **Prompt engineering** — domaines : ai-eng · alias : conception de prompts, prompt design, few-shot prompting, in-context learning

### llm/protocole
- **a2a-protocol** — domaines : ai-eng · alias : A2A, Agent2Agent, Agent-to-Agent, protocole A2A, agent card
- **mcp-protocol** — domaines : ai-eng · alias : MCP, Model Context Protocol, protocole MCP, MCP Apps, MCP Tasks, MRTR, spec 2026-07-28, Agentic AI Foundation

### llm/rag
- **Advanced RAG** — domaines : ai-eng · alias : RAG avancé, advanced retrieval-augmented generation, modular RAG
- **Chunking strategies** — domaines : ai-eng · alias : chunking, découpage de documents, stratégies de découpage, text splitting
- **Coller le corpus ou récupérer** — domaines : ai-eng · alias : contexte long ou RAG, long contexte contre RAG, le RAG est-il mort, coller tout le corpus dans le prompt, cache chaud contre récupération, grep contre embeddings, règle de décision long contexte
- **Construction de graphes de connaissances** — domaines : ai-eng · alias : knowledge graph construction, KG construction, extraction d'entités et de relations, knowledge graph building, peuplement de graphe de connaissances
- **Droits d'accès dans un RAG** — domaines : ai-eng, data-eng · alias : permissions dans un RAG, contrôle d'accès RAG, security trimming, filtrage par droits, RAG et ACL, sur-partage, oversharing, index centralisé ou requête fédérée
- **GraphRAG** — domaines : ai-eng · alias : graph RAG, knowledge graph RAG, RAG sur graphe, RAG augmenté par graphe de connaissances
- **Hybrid retrieval** — domaines : ai-eng · alias : recherche hybride, hybrid search, retrieval hybride, dense + sparse
- **Late-interaction retrieval** — domaines : ai-eng · alias : colbert, colbertv2, late interaction, interaction tardive, recherche multi-vecteur, plaid, maxsim
- **Query transformations** — domaines : ai-eng · alias : query transformation, réécriture de requête, query rewriting, query expansion, query decomposition, multi-query, HyDE, step-back prompting
- **RAG** — domaines : ai-eng · alias : Retrieval-Augmented Generation, génération augmentée par récupération, retrieval augmented generation
- **RAG agentique** — domaines : ai-eng · alias : agentic RAG, RAG agentique, récupération adaptative, adaptive retrieval, Self-RAG, corrective RAG, recherche agentique, agentic search, active retrieval, FLARE, IRCoT, Search-R1
- **RAG documentaire on-prem - clé en main ou assemblé** — domaines : ai-eng · alias : RAG documentaire on-prem, RAG on-prem, RAG documentaire on-prem : clé en main ou assemblé, moteur RAG clé en main, RAG clé en main ou assemblé, RAG interne
- **RAG hiérarchique** — domaines : ai-eng · alias : hierarchical RAG, tree RAG, RAPTOR, parent-enfant, récupération parent-document, auto-merging retriever, pointer vers la bonne section, STAIR, RAG par table des matières
- **RAG visuel - retrouver des documents sans OCR** — domaines : ai-eng, data-eng · alias : RAG visuel : retrouver des documents sans OCR, RAG visuel, visual RAG, visual document retrieval, recherche de pages par image
- **Reranking** — domaines : ai-eng · alias : reranking, reclassement, re-ranking, rerank

### llm/runtime
- **Coût d'un token et taux d'utilisation** — domaines : ai-eng, mlops · alias : coût par million de tokens, coût d'inférence, marge d'un fournisseur de modèles ouverts, taux d'utilisation des GPU, utilisation GPU, économie de l'inférence, coût de production d'un token, seuil de rentabilité d'un GPU, tokenomics
- **Dimensionner la mémoire d'un serveur LLM** — domaines : ai-eng, mlops · alias : budget mémoire GPU, nombre d'utilisateurs maximum, capacité d'un serveur LLM, VRAM d'un serveur LLM, gpu-memory-utilization, réplication des têtes KV, dimensionnement vLLM, empreinte mémoire d'un LLM, combien d'utilisateurs sur un GPU
- **Inference optimization** — domaines : ai-eng, mlops · alias : optimisation de l'inférence, KV-cache, cache KV, continuous batching, batching dynamique, PagedAttention, débit LLM, latence LLM
- **Mesurer une latence** — domaines : ai-eng, mlops · alias : latence d'inférence, p50 et p95, médiane et percentile, latence de calcul contre aller-retour réseau, protocole de mesure de latence, comparer des latences, latence sur matériel nommé, benchmark de latence
- **Multi-Token Prediction** — domaines : ml-eng, ai-eng · alias : MTP, prédiction multi-tokens, MTP heads, têtes MTP, MTP-1, self-speculative decoding
- **Parallélisme en inférence** — domaines : ai-eng, mlops, ml-eng · alias : parallélisme de tenseurs, tensor parallelism, TP, parallélisme de données, data parallelism, DP, parallélisme d'experts, expert parallelism, EP, parallélisme de pipeline, all-reduce, répartir un LLM sur plusieurs GPU, multi-GPU inférence
- **Plafond de débit d'un GPU (roofline)** — domaines : ai-eng, mlops, ml-eng · alias : roofline, modèle roofline, mur mémoire, memory wall, memory-bound, compute-bound, intensité arithmétique, point d'inflexion, bande passante mémoire, plafond de decode, débit maximal d'un utilisateur
- **Prefill par morceaux et désagrégation prefill-decode** — domaines : ai-eng, mlops · alias : chunked prefill, prefill par tranches, désagrégation prefill/decode, disaggregated serving, disaggregated prefilling, TTFT, ITL, TPOT, inter-token latency, time to first token, goodput, interférence prefill decode, continuous batching, planification par itération
- **prompt-caching** — domaines : ai-eng · alias : prompt caching, cache de préfixes de prompt, prefix caching, cache de prompt, context caching
- **Quantification des LLM - GGUF, AWQ, GPTQ** — domaines : ai-eng, mlops, ml-eng · alias : Quantification des LLM : GGUF, AWQ, GPTQ, quantification de modèles de langage, quantification pour le serving, Q4_K_M, imatrix, SmoothQuant, NF4, W4A16, W8A8, quantification du cache KV, LLM.int8, bitsandbytes
- **Server-Sent Events & streaming LLM** — domaines : ai-eng · alias : SSE, server-sent events, streaming LLM, streaming de tokens, sse-starlette, text/event-stream, EventSource
- **Speculative decoding** — domaines : ai-eng · alias : décodage spéculatif, speculative sampling, échantillonnage spéculatif, draft model, modèle brouillon, EAGLE, Medusa, DSpark, DeepSpec, semi-autoregressive, ordonnanceur de confiance
- **Taille du cache KV par token** — domaines : ai-eng, mlops, ml-eng · alias : formule du cache KV, octets de cache par token, KV cache size, empreinte du cache KV, kappa, cache KV global, réduction du cache KV, compression du cache KV

### llm/sortie-structuree
- **Choisir entre règle, classifieur, modèle de décision et LLM** — domaines : ai-eng, ml-eng · alias : règle ou modèle de décision, le vrai concurrent est le if, quand utiliser un modèle de décision, règle contre classifieur contre LLM
- **Constrained decoding** — domaines : ai-eng · alias : génération contrainte, décodage contraint, structured generation, grammar-constrained decoding
- **Décomposer une question en signaux étroits** — domaines : ai-eng, ml-eng · alias : signaux étroits, décomposition en signaux, plusieurs questions étroites, question large contre signaux, décomposition de la décision
- **Entraîner pour la calibration** — domaines : ai-eng, ml-eng · alias : RLCD, règle de notation strictement propre, strictly proper scoring rule, score propre, calibration à l'entraînement, récompense calibrée
- **Generative UI** — domaines : ai-eng · alias : GenUI, interfaces génératives, interface générée par le modèle
- **Modèle de décision** — domaines : ai-eng, ml-eng · alias : modèles de décision, decision model, decision models, System One, modèle System One, décision typée, modèle à décisions typées
- **Structured outputs** — domaines : ai-eng · alias : sorties structurées, sortie structurée, JSON mode

### llm/text-to-sql
- **Interroger un graphe en langage naturel** — domaines : ai-eng · alias : text-to-SPARQL, text-to-Cypher, Text2Cypher, NL2SPARQL, NL2Cypher, question answering sur graphe de connaissances, KGQA, interroger un graphe de connaissances avec un LLM, langage naturel vers graphe

### math/algebre-lineaire
- **Eigendecomposition** — domaines : data-sci, ml-eng · alias : décomposition spectrale, diagonalisation, valeurs propres, vecteurs propres, eigenvalue decomposition, EVD
- **Matrix decompositions** — domaines : data-sci, ml-eng · alias : factorisation matricielle, décompositions matricielles, matrix factorization
- **Matrix products** — domaines : data-sci, ml-eng · alias : produit matriciel, multiplication matricielle, matrix multiplication, produit matrice-vecteur
- **Projections** — domaines : data-sci, ml-eng · alias : projection orthogonale, projecteur, projection
- **SVD** — domaines : data-sci, ml-eng · alias : décomposition en valeurs singulières, singular value decomposition, valeurs singulières
- **Vector norms** — domaines : data-sci, ml-eng · alias : normes vectorielles, normes, Lp norms, norme Lp

### math/information
- **Cross-entropy** — domaines : data-sci, ml-eng, ai-eng · alias : Entropie croisée, cross entropy, log-loss, log loss, perte d'entropie croisée, negative log-likelihood, NLL
- **Jensen-Shannon divergence** — domaines : data-sci, ml-eng · alias : Divergence de Jensen-Shannon, Jensen-Shannon, JSD, JS divergence, divergence JS
- **KL divergence** — domaines : data-sci, ml-eng · alias : Divergence de Kullback-Leibler, Kullback-Leibler, KL, relative entropy, entropie relative, divergence KL
- **Mutual information** — domaines : data-sci, ml-eng · alias : Information mutuelle, MI, mutual info, information mutuelle ponctuelle, PMI
- **Optimal transport** — domaines : data-sci, ml-eng · alias : Transport optimal, OT, Plan de transport, Monge-Kantorovich, Sinkhorn, Earth mover's distance problem
- **Shannon entropy** — domaines : data-sci, ml-eng · alias : Entropie de Shannon, entropie, information entropy, entropy, entropie de l'information
- **Wasserstein distance** — domaines : data-sci, ml-eng · alias : Distance de Wasserstein, Wasserstein, earth mover's distance, EMD, distance du transport optimal

### math/optimisation
- **Convexity** — domaines : data-sci, ml-eng · alias : Convexité, Convex optimization, Optimisation convexe, fonction convexe, ensemble convexe
- **Gradient descent** — domaines : data-sci, ml-eng · alias : Descente de gradient, GD, SGD, Stochastic gradient descent, Descente de gradient stochastique, Mini-batch
- **Learning rate schedules** — domaines : ml-eng, ai-eng · alias : Learning rate schedules, Planification du taux d'apprentissage, LR schedule, Warmup, Cosine decay, Cyclical learning rate
- **Loss landscape and saddle points** — domaines : ml-eng, ai-eng · alias : Loss landscape, Paysage de perte, Saddle points, Points-selles, Surface de perte, Sharp minima
- **Newton & quasi-Newton** — domaines : data-sci, ml-eng · alias : Newton, Méthode de Newton, Newton-Raphson, quasi-Newton, BFGS, L-BFGS, IRLS
- **Optimisation combinatoire** — domaines : data-sci, ml-eng · alias : Combinatorial optimization, Sac à dos, Knapsack, Problème d'affectation, Assignment problem, Set cover, Couverture d'ensemble, Voyageur de commerce, TSP
- **Optimisation sous contrainte** — domaines : data-sci, ml-eng · alias : Constrained optimization, Lagrangien, Multiplicateurs de Lagrange, Lagrange multipliers, KKT, Karush-Kuhn-Tucker, Conditions KKT, Dualité lagrangienne
- **Programmation linéaire en nombres entiers (MIP)** — domaines : data-sci, ml-eng · alias : MIP, MILP, Mixed-Integer Programming, ILP, Integer programming, Programmation linéaire, LP, Linear programming, Branch and bound, Relaxation LP
- **Programmation par contraintes** — domaines : data-sci, ml-eng · alias : constraint programming, CP, CP-SAT, CSP, constraint satisfaction problem, problème de satisfaction de contraintes, contraintes globales, global constraints, alldifferent, propagation de contraintes, constraint propagation, cohérence d'arc, arc consistency, lazy clause generation, LCG, MiniZinc

### math/recherche-operationnelle
- **Classification ABC-XYZ** — domaines : data-sci · alias : Classification ABC/XYZ, ABC analysis, analyse ABC, classification ABC, analyse XYZ, matrice ABC-XYZ, Pareto 80/20 (stock), loi de Pareto (stocks)
- **De la prévision probabiliste à la quantité commandée** — domaines : data-sci, ml-eng · alias : prescriptive analytics (stock), estimate-then-optimize, predict-then-optimize, decision-focused learning, big data newsvendor, prévision probabiliste et décision
- **Indicateurs de stock (rotation, couverture, rupture)** — domaines : data-sci · alias : inventory turnover, rotation des stocks, days of supply, couverture de stock, stockout, taux de rupture, DIO, days inventory outstanding, inventory turns, stock turns, inventory record accuracy, précision de stock, DSI, days sales of inventory, stock dormant
- **Modèle du vendeur de journaux (newsvendor)** — domaines : data-sci · alias : newsvendor, newsboy, vendeur de journaux, critical fractile, critical ratio, ratio critique, fractile critique
- **MRP et calcul des besoins** — domaines : data-sci, ml-eng · alias : MRP, Material Requirements Planning, calcul des besoins, calcul des besoins nets, CBN, éclatement de nomenclature, BOM explosion, nomenclature, bill of materials, BOM, code bas niveau, low-level code, ordre planifié, planned order release, MRP II, nervosité du MRP
- **Ordonnancement d'atelier (job-shop, flow-shop)** — domaines : data-sci, ml-eng · alias : job-shop, jobshop, job shop scheduling, flow-shop, flowshop, flow shop scheduling, open-shop, ordonnancement, ordonnancement d'atelier, makespan, durée totale, règle de Johnson, Johnson's rule, règles de priorité, dispatching rules, flexible job shop
- **Plannings de personnel (rostering)** — domaines : data-sci, ml-eng · alias : rostering, nurse rostering, nurse scheduling, staff scheduling, personnel scheduling, planning de personnel, planning du personnel, planning d'équipes, roulement, shift scheduling, tour scheduling, days-off scheduling, planification des équipes, INRC
- **Politiques de réapprovisionnement (s,S) et (R,Q)** — domaines : data-sci, ml-eng · alias : (s,S), (R,Q), (s,Q), (R,S), (R,s,S), (T,S), base-stock, order-up-to, point de commande, reorder point, min-max, réapprovisionnement périodique, réapprovisionnement continu, position de stock, inventory position, revue continue, revue périodique, politique de stock
- **Quantité économique de commande et tailles de lot** — domaines : data-sci · alias : EOQ, economic order quantity, formule de Wilson, formule de Harris, EPQ, lot sizing, tailles de lot, Wagner-Whitin, Silver-Meal, lot-for-lot
- **S&OP et plan directeur de production** — domaines : data-sci, ml-eng · alias : S&OP, Sales and Operations Planning, Sales & Operations Planning, plan industriel et commercial, PIC, plan directeur de production, PDP, MPS, Master Production Schedule, aggregate planning, planification agrégée, planning agrégé, ATP, available to promise, disponible à la vente, time fences, horizon gelé
- **Stock de sécurité et taux de service** — domaines : data-sci · alias : safety stock, service level, taux de service, fill rate, taux de remplissage, cycle service level, stock tampon
- **Tournées de véhicules (VRP)** — domaines : data-sci, ml-eng · alias : VRP, vehicle routing problem, CVRP, capacitated vehicle routing problem, VRPTW, VRP with time windows, tournées, optimisation de tournées, problème de tournées, route optimization, savings, algorithme des économies, Clarke et Wright, voyageur de commerce, TSP

### math/theorie-apprentissage
- **Double descente et généralisation des grands modèles** — domaines : data-sci, ml-eng · alias : Double descente, double descent, deep double descent, model-wise double descent, epoch-wise double descent, seuil d'interpolation, interpolation threshold, surparamétrisation, overparameterization, benign overfitting, surapprentissage bénin, interpolation, multiple descent
- **Generalization bounds** — domaines : data-sci, ml-eng · alias : Bornes de généralisation, borne de généralisation, generalization bound, erreur de généralisation, generalization gap
- **No Free Lunch theorem** — domaines : data-sci, ml-eng · alias : Théorème No Free Lunch, No Free Lunch, NFL, pas de repas gratuit, théorème du pas de modèle universel
- **PAC learning** — domaines : data-sci, ml-eng · alias : Apprentissage PAC, Probably Approximately Correct, PAC, PAC learnability, apprenabilité PAC
- **Rademacher complexity** — domaines : data-sci, ml-eng · alias : Complexité de Rademacher, Rademacher, complexité de Rademacher empirique, Rademacher averages
- **VC dimension** — domaines : data-sci, ml-eng · alias : Dimension VC, Vapnik-Chervonenkis dimension, dimension de Vapnik-Chervonenkis, VC dim, shattering

### ml/annotation
- **Active learning** — domaines : data-sci, ml-eng · alias : Apprentissage actif, active learning, apprentissage actif profond, deep active learning, échantillonnage par incertitude, uncertainty sampling, query by committee, requête par comité, pool-based sampling, sélection d'exemples à étiqueter, core-set, BADGE, BALD, TypiClust, démarrage à froid en apprentissage actif, oracle d'annotation
- **Annotation de données** — domaines : data-sci, ml-eng · alias : annotation, data labeling, étiquetage de données, labellisation, labeling, annotation d'images, annotation de texte

### ml/anomalie
- **Anomalie acoustique** — domaines : data-sci, ml-eng, mlops · alias : Anomalous sound detection, ASD, détection d'anomalie sonore, anomalie audio, DCASE, DCASE tâche 2, son anormal de machine
- **Anomalie visuelle par banque de mémoire** — domaines : data-sci, ml-eng · alias : SPADE, PaDiM, PatchCore, Détection d'anomalies par plus proche voisin, Memory bank anomaly detection, Coreset
- **Anomalie visuelle par reconstruction, distillation et flux** — domaines : data-sci, ml-eng · alias : DRAEM, RD4AD, Reverse Distillation, STFPM, EfficientAD, UniAD, FastFlow, CFlow, CFlow-AD, Détection d'anomalies multi-classe, Anomalie visuelle par réseau appris
- **Anomalie visuelle zero-shot et few-shot** — domaines : data-sci, ml-eng · alias : WinCLIP, AnomalyCLIP, AnomalyDINO, AdaCLIP, Détection d'anomalies zero-shot, Few-shot anomaly detection, Anomalie visuelle avec modèle vision-langage
- **Anomalies multivariées par apprentissage profond** — domaines : data-sci, ml-eng · alias : Deep learning pour anomalies multivariées, USAD, TranAD, Anomaly Transformer, LSTM-AE, TimesNet
- **Cause racine d'une anomalie** — domaines : data-sci, ml-eng, mlops · alias : RCA, Analyse de cause racine, Root cause analysis, Cause racine, Propagation de panne, Root cause localization
- **Contrôle statistique de procédé (SPC)** — domaines : data-sci, ml-eng · alias : SPC, Statistical process control, Maîtrise statistique des procédés, Cartes de contrôle, Control charts, Carte de Shewhart, Cartes EWMA, Capabilité de procédé, Cpk, Western Electric, Average run length
- **Distance de Mahalanobis** — domaines : data-sci, ml-eng · alias : distance de Mahalanobis, Mahalanobis distance, distance généralisée, distance de Mahalanobis au carré, D² de Mahalanobis
- **Détection d'anomalies en ligne** — domaines : data-sci, ml-eng, mlops · alias : Online anomaly detection, Streaming anomaly detection, Détection d'anomalies sur flux, Détection d'anomalies en streaming, Half-Space Trees, Random Cut Forest, RRCF
- **Détection d'anomalies visuelle** — domaines : data-sci, ml-eng · alias : Visual anomaly detection, Inspection visuelle par IA, Détection de défauts non supervisée, Industrial anomaly detection, Contrôle qualité visuel non supervisé
- **Détection d'outliers multivariée** — domaines : data-sci, ml-eng · alias : outliers multivarié, LOF, Isolation Forest, Elliptic Envelope, ECOD, COPOD, Mahalanobis
- **Détection d'outliers univariée** — domaines : data-sci, ml-eng · alias : outliers univarié, Z-score, IQR, MAD, règle de Tukey, modified Z-score
- **Détection de ruptures** — domaines : data-sci, ml-eng · alias : Change point detection, Changepoint detection, Détection de points de rupture, Segmentation de séries temporelles, CUSUM, PELT, BOCPD
- **Détection hors distribution (OOD)** — domaines : ml-eng, mlops, data-sci · alias : OOD, Out-of-distribution detection, Détection OOD, Entrée hors distribution
- **Expliquer une anomalie (contribution des capteurs)** — domaines : data-sci, ml-eng, mlops · alias : Attribution d'anomalie, Localisation d'anomalie, Contribution plots, Anomaly attribution, Explication d'anomalie, Bavure des contributions
- **Foundation models et anomalies de séries** — domaines : data-sci, ml-eng · alias : Détection d'anomalies zero-shot, Résidus de prévision zero-shot, TSFM pour anomalies, MOMENT, TimesFM
- **Isolation Forest** — domaines : data-sci, ml-eng · alias : iForest, Forêt d'isolement, IsolationForest
- **Local Outlier Factor** — domaines : data-sci, ml-eng · alias : LOF, Facteur d'aberration locale, LocalOutlierFactor, Densité locale
- **One-Class SVM** — domaines : data-sci, ml-eng · alias : OCSVM, SVM à une classe, OneClassSVM, SGDOneClassSVM, Novelty detection
- **Score et seuil d'alerte** — domaines : data-sci, ml-eng, mlops · alias : Seuil d'alerte, Seuillage des scores d'anomalie, Fatigue d'alerte, Taux de fausses alertes
- **Time series anomaly detection** — domaines : data-sci, mlops · alias : Détection d'anomalies temporelles, Outliers temporels, Time series anomaly, anomaly detection, matrix profile, discord
- **Types d'anomalies et régimes de supervision** — domaines : data-sci, ml-eng · alias : Typologie des anomalies, Anomalie ponctuelle contextuelle collective, Outlier novelty OOD, Contamination
- **T² et SPE** — domaines : data-sci, ml-eng, mlops · alias : T2 et SPE, T² de Hotelling, T2 de Hotelling, Hotelling T2, SPE, Q statistic, statistique Q, Squared prediction error, erreur de prédiction quadratique, surveillance multivariée par ACP, MSPC
- **Évaluer une détection d'anomalies** — domaines : data-sci, ml-eng · alias : Évaluation de la détection d'anomalies, Point-adjust, Métriques d'anomalies, VUS-PR, AU-PRO

### ml/apprentissage-profond
- **Adam optimizer** — domaines : data-sci, ml-eng · alias : Adam, AdamW, adaptive moment estimation, RMSprop, Adagrad, optimiseur adaptatif
- **Apprentissage contrastif** — domaines : ml-eng, ai-eng · alias : Contrastive learning, apprentissage par contraste, perte contrastive, InfoNCE, NT-Xent, SimCLR, MoCo, CLIP, BYOL, VICReg, SimSiam, SigLIP, négatifs, collapse de représentation, température
- **Architectures hybrides LLM** — domaines : ml-eng, ai-eng · alias : hybrid attention, architecture hybride, hybrid linear attention, ratio 3:1, Kimi Linear, Qwen3-Next, Nemotron-3, Jamba, MiniMax-01, interleaved attention
- **Attention linéaire** — domaines : ml-eng, ai-eng · alias : linear attention, attention sans softmax, DeltaNet, Gated DeltaNet, GDN, KDA, règle delta, delta rule, mémoire associative, RWKV, Transformers are RNNs
- **Attention Residuals** — domaines : ml-eng, ai-eng · alias : AttnRes, Block AttnRes, résiduels par attention, attention sur la profondeur, depth-wise attention, dilution PreNorm
- **Autoencodeurs** — domaines : data-sci, ml-eng · alias : Autoencodeur, Autoencoder, Auto-encodeur, AE, VAE, Variational Autoencoder, Autoencodeur variationnel, Denoising autoencoder
- **Calculs adaptatifs** — domaines : ml-eng, ai-eng · alias : adaptive computation, calcul adaptatif, early exit, sortie anticipée, Mixture of Depths, MoD, looped transformers, Mixture of Recursions, MoR, adaptive depth, ponder
- **Classification audio par spectrogramme** — domaines : data-sci, ml-eng · alias : classification audio, audio classification, sound classification, reconnaissance de sons, audio CNN, mel-spectrogramme CNN, acoustic scene classification, SpecAugment
- **CNN** — domaines : data-sci, ml-eng · alias : convnet, réseau convolutif, convolutional neural network, convolution, pooling, champ réceptif
- **Diffusion models** — domaines : ml-eng, ai-eng · alias : DDPM, denoising diffusion, score-based models, latent diffusion, modèles de diffusion, diffusion
- **Distillation** — domaines : ml-eng, ai-eng · alias : Knowledge distillation, distillation de connaissances, teacher-student, distillation prof-élève, soft labels, dark knowledge
- **Entraînement distribué** — domaines : ml-eng, mlops · alias : Distributed training, DDP, DistributedDataParallel, FSDP, ZeRO, data parallelism, model parallelism, pipeline parallelism, tensor parallelism, sharding, DeepSpeed, parallélisme de données
- **Flash Attention and efficient attention** — domaines : ml-eng, mlops, ai-eng · alias : Flash Attention, FlashAttention, attention efficace, multi-query attention, MQA, grouped-query attention, GQA, sparse attention, sliding window attention, attention différentielle, Differential Transformer, DIFF Transformer, bruit d'attention
- **GANs** — domaines : ml-eng, ai-eng · alias : GAN, generative adversarial network, génération adversariale, réseau antagoniste génératif, DCGAN, StyleGAN, WGAN, CycleGAN, pix2pix
- **Gradient checkpointing** — domaines : ml-eng · alias : Gradient checkpointing, activation checkpointing, recomputation, rematerialization, rematérialisation, recalcul d'activations, checkpoint
- **Graph Neural Networks** — domaines : ml-eng, data-sci · alias : GNN, graph neural network, réseaux de neurones sur graphes, GCN, GAT, GraphSAGE, message passing, passage de messages
- **Grokking** — domaines : ml-eng, data-sci · alias : généralisation retardée, delayed generalization
- **Image generation** — domaines : ml-eng, ai-eng · alias : text-to-image, T2I, génération d'images, Stable Diffusion, DALL-E, Midjourney, FLUX, inpainting
- **Kolmogorov-Arnold Networks** — domaines : ml-eng · alias : KAN, KANs, réseaux de Kolmogorov-Arnold, kolmogorov-arnold network
- **LSTM et réseaux récurrents** — domaines : ml-eng, data-sci · alias : LSTM, Long Short-Term Memory, RNN, réseaux récurrents, réseau de neurones récurrent, recurrent neural network, GRU, Gated Recurrent Unit, BiLSTM, LSTM bidirectionnel, BPTT, rétropropagation à travers le temps, xLSTM, cellule LSTM, forget gate
- **Maximal Update Parametrization** — domaines : ml-eng, ai-eng · alias : µP, muP, mu-P, µTransfer, muTransfer, transfert d'hyperparamètres, hyperparameter transfer, Tensor Programs, u-µP
- **Mixed precision** — domaines : ml-eng · alias : Mixed precision, précision mixte, AMP, automatic mixed precision, fp16, bf16, float16, bfloat16, loss scaling, autocast, half precision, demi-précision
- **Mixture of Experts** — domaines : ml-eng, ai-eng · alias : MoE, mélange d'experts, sparse MoE, Switch Transformer, experts conditionnels, top-k routing, fine-grained experts, shared experts, DeepSeekMoE, ratio de sparsité, expert parallelism
- **Multi-head Latent Attention** — domaines : ml-eng, ai-eng · alias : MLA, attention latente multi-tête, latent attention, compression du KV-cache, low-rank KV compression, decoupled RoPE
- **Méta-apprentissage et few-shot learning** — domaines : ml-eng, ai-eng · alias : Méta-apprentissage, meta-learning, learning to learn, apprendre à apprendre, few-shot learning, apprentissage à partir de peu d'exemples, one-shot learning, MAML, Reptile, réseaux prototypiques, prototypical networks, matching networks, apprentissage en contexte, in-context learning, épisodes, N-way K-shot
- **Normalisation et initialisation des réseaux** — domaines : ml-eng · alias : Normalisation des réseaux, initialisation des poids, BatchNorm, batch normalization, LayerNorm, layer normalization, GroupNorm, group normalization, RMSNorm, pré-norme, post-norme, pre-LN, post-LN, Xavier, Glorot, initialisation de He, Kaiming, internal covariate shift, QK-norm
- **Positional encoding** — domaines : ml-eng, ai-eng · alias : encodage de position, encodage positionnel, RoPE, rotary embeddings, ALiBi, sinusoidal positional encoding
- **Pruning** — domaines : ml-eng, ai-eng · alias : Pruning, élagage, élagage de modèle, sparsity, sparsité, structured pruning, unstructured pruning, élagage structuré, élagage non structuré, magnitude pruning, lottery ticket
- **Quantization** — domaines : ml-eng, ai-eng · alias : Quantification, quantisation, INT8, INT4, FP8, GGUF, GPTQ, AWQ, PTQ, QAT, K-quants, NVFP4, MXFP4, FP4, microscaling, block scaling, quantization 4 bits
- **Rétropropagation et différentiation automatique** — domaines : ml-eng, data-sci · alias : Rétropropagation, rétropropagation du gradient, backpropagation, backprop, différentiation automatique, automatic differentiation, autodiff, mode inverse, reverse-mode AD, mode avant, forward-mode AD, gradients qui disparaissent, gradients qui explosent, vanishing gradient, exploding gradient, gradient clipping, torch.autograd, jax.grad, no_grad, detach, produit hessienne-vecteur
- **Self-attention** — domaines : ml-eng, ai-eng · alias : auto-attention, scaled dot-product attention, multi-head attention, MHA, attention QKV, cross-attention
- **Speech models** — domaines : ml-eng, ai-eng · alias : ASR, TTS, speech-to-text, text-to-speech, reconnaissance vocale, synthèse vocale, Whisper, modèles de parole, speech-to-speech
- **State Space Models** — domaines : ml-eng, ai-eng · alias : SSM, modèles à espace d'états, Mamba, Mamba-2, Mamba-3, S4, S5, selective state space, linear-time sequence model, MIMO, discrétisation trapézoïdale
- **Transformer architectures** — domaines : ml-eng, ai-eng · alias : Transformer, transformeur, architecture transformeur, encoder-decoder, decoder-only, encoder-only
- **Video generation** — domaines : ml-eng, ai-eng · alias : text-to-video, T2V, génération de vidéos, Sora, video diffusion, image-to-video

### ml/embeddings
- **Choisir un modèle d'embedding** — domaines : data-sci, ai-eng · alias : choix d'un modèle d'embedding, sélectionner un modèle d'embeddings, MTEB, limites de MTEB
- **Embedding multimodal et modality gap** — domaines : ai-eng, ml-eng · alias : embeddings multimodaux, embedding joint texte-image, modality gap, espace commun texte et image, RAG multimodal, recherche d'images par une question, embedding image-texte
- **embeddings** — domaines : data-sci, ai-eng · alias : représentations vectorielles, plongements, embedding, vector embeddings

### ml/eval
- **Calibration** — domaines : data-sci, ml-eng · alias : Calibration des probabilités, fiabilité, diagramme de fiabilité, reliability diagram, Platt scaling, régression isotonique, temperature scaling, ECE, Expected Calibration Error
- **Classification metrics** — domaines : data-sci, ml-eng · alias : Métriques de classification, exactitude, accuracy, précision, rappel, F1, F1-score, log-loss, matrice de confusion, sensibilité, spécificité, taux de vrais négatifs, VPP, VPN, valeur prédictive positive, valeur prédictive négative, prévalence, rapport de vraisemblance, MCC, Brier
- **Compromis biais-variance** — domaines : data-sci, ml-eng · alias : Bias-variance tradeoff, Biais-variance, Sous-apprentissage, Surapprentissage, Underfitting, Overfitting
- **Data leakage** — domaines : data-sci, ml-eng · alias : fuite de données, fuite d'information, target leakage
- **Ranking metrics** — domaines : data-sci, ml-eng · alias : Métriques de ranking, métriques d'ordonnancement, NDCG, DCG, MAP, MRR, Precision@k, Recall@k, Hit Rate, learning-to-rank, métriques de recherche d'information
- **Regression metrics** — domaines : data-sci, ml-eng · alias : Métriques de régression, MSE, RMSE, MAE, R2, R², R² ajusté, coefficient de détermination, erreur quadratique moyenne, Huber, régression quantile
- **ROC-AUC / courbe PR** — domaines : data-sci, ml-eng · alias : ROC, AUC, courbe ROC, courbe PR, precision-recall, AUC-ROC, AUC-PR, ROC-AUC
- **Validation croisée** — domaines : data-sci, ml-eng · alias : Cross-validation, K-Fold, Validation croisée stratifiée, TimeSeriesSplit, CV
- **Équité et biais algorithmique** — domaines : data-sci, ml-eng · alias : Fairness, équité algorithmique, fairness in machine learning, biais algorithmique, algorithmic bias, parité démographique, demographic parity, parité statistique, statistical parity, égalité des chances, equal opportunity, equalized odds, odds égalisées, parité prédictive, predictive parity, calibration par groupe, disparate impact, règle des quatre cinquièmes, règle des 80 %, théorème d'impossibilité de l'équité, anti-classification, COMPAS, attribut sensible, reweighing, AI Act et biais

### ml/feature-store
- **Feature store — concept** — domaines : mlops, data-eng · alias : feature store, magasin de features, online store, offline store, point-in-time correctness, train/serve skew

### ml/graphe
- **Plongements de graphe et prédiction de liens** — domaines : ml-eng, data-sci · alias : knowledge graph embedding, KGE, plongements de graphe de connaissances, TransE, RotatE, ComplEx, DistMult, link prediction, prédiction de liens, complétion de graphe de connaissances, knowledge graph completion

### ml/hyperopt
- **Optimisation bayésienne** — domaines : data-sci, ml-eng · alias : Bayesian optimization, BO, Optimisation bayesienne, Optimisation de boîte noire, Black-box optimization, Expected improvement, GP-UCB, SMBO, Sequential model-based optimization, Tree-structured Parzen Estimator
- **Optimisation d'hyperparamètres** — domaines : data-sci, ml-eng · alias : Hyperparameter tuning, GridSearch, RandomSearch, HPO, Réglage des hyperparamètres

### ml/interpretabilite
- **Attribution par gradient** — domaines : data-sci, ml-eng · alias : Saliency, Saliency map, Carte de saillance, Integrated Gradients, IntegratedGradients, SmoothGrad, InputxGradient, Grad-CAM, GradientShap, Attribution methods
- **Explicabilité des modèles** — domaines : data-sci, ml-eng · alias : explicabilité, interprétabilité, explainability, interpretability, feature importance, SHAP, LIME, permutation importance
- **Interprétabilité mécaniste** — domaines : ai-eng, data-sci · alias : Mechanistic interpretability, Mech interp, Interpretabilite mecaniste, Circuits, Transformer circuits, Activation patching, Causal tracing
- **Probing** — domaines : data-sci, ai-eng · alias : Probe, Probes, Sonde linéaire, Linear probe, Sondage, Diagnostic classifier, Probing classifier
- **Sparse autoencoders** — domaines : data-sci, ai-eng · alias : SAE, Sparse autoencoder, Autoencodeur parcimonieux, Autoencodeur creux, TopK SAE, JumpReLU SAE, BatchTopK, Dictionary learning
- **Superposition** — domaines : data-sci, ai-eng · alias : Superposition hypothesis, Hypothèse de superposition, Polysémanticité, Polysemanticity, Neurones polysémantiques
- **Valeurs de Shapley** — domaines : data-sci, ml-eng · alias : Shapley, Shapley value, Shapley values, valeur de Shapley, attribution de Shapley, partage équitable

### ml/maintenance
- **Diagnostic de défauts de roulements** — domaines : data-sci, mlops · alias : Diagnostic de roulements, Défauts de roulements, Bearing fault diagnosis, Spectre d'enveloppe, Kurtogramme
- **Indicateurs de santé** — domaines : data-sci, mlops · alias : Health indicator, Health index, Indice de santé, Indicateur de santé
- **Jumeau numérique et modèles hybrides** — domaines : data-sci, ml-eng · alias : Jumeau numérique, Digital twin, Modèle hybride, Modèles hybrides physique-données
- **Maintenance prédictive avec peu de pannes** — domaines : data-sci, ml-eng, mlops · alias : PdM avec peu de pannes, Pannes rares, Peu de données de défaillance, Few failure data
- **Maintenance prédictive et RUL** — domaines : data-sci, mlops · alias : Maintenance prédictive / RUL, RUL, Remaining useful life, Durée de vie résiduelle, Pronostic, Predictive maintenance, PdM
- **Politique de maintenance et coût** — domaines : data-sci, mlops · alias : Politique de maintenance, Maintenance conditionnelle à seuil, Politique d'âge, Politique de bloc, Coût de maintenance
- **RUL par analyse de survie** — domaines : data-sci, mlops · alias : RUL par survie, Survie et RUL, Weibull et RUL
- **RUL par apprentissage profond** — domaines : data-sci, ml-eng · alias : RUL deep learning, Deep RUL, Pronostic par apprentissage profond
- **Santé de batterie (SOH et RUL)** — domaines : data-sci, ml-eng, mlops · alias : SOH, State of Health, état de santé batterie, fin de vie batterie, EOL, Pronostic de batterie, Durée de vie résiduelle d'une batterie
- **Surveillance conditionnelle et modes de défaillance** — domaines : data-sci, infra-ops · alias : CBM, Condition-based maintenance, Courbe P-F, Intervalle P-F, AMDEC, FMEA

### ml/monitoring
- **Data drift** — domaines : mlops, data-sci · alias : dérive de données, distribution shift, drift, dérive de distribution
- **Monitoring de modèle en production** — domaines : mlops · alias : model monitoring, monitoring ML, surveillance de modèle, observabilité ML, ML monitoring

### ml/nlp
- **BM25** — domaines : ai-eng, data-sci · alias : Okapi BM25, best matching 25, bm25
- **Classification de texte** — domaines : data-sci, ml-eng · alias : text classification, classification de documents, catégorisation de texte, analyse de sentiment
- **Fuzzy matching & similarité de chaînes** — domaines : data-eng, data-sci · alias : fuzzy matching, similarité de chaînes, string matching, approximate string matching, distance d'édition, Levenshtein, Jaro-Winkler, record linkage, déduplication
- **Liage d'entités** — domaines : ai-eng, data-sci · alias : entity linking, liaison d'entités, désambiguïsation d'entités, entity disambiguation, wikification, entity matching, appariement d'entités, record linkage, rapprochement d'enregistrements, NIL
- **NER et étiquetage de séquence** — domaines : data-sci, ml-eng · alias : NER, named entity recognition, reconnaissance d'entités nommées, étiquetage de séquence, sequence labeling, token classification, BiLSTM-CRF
- **Recherche d'information** — domaines : ai-eng, data-sci · alias : information retrieval, IR, recherche documentaire, retrieval lexical dense hybride
- **TF-IDF** — domaines : data-sci, ai-eng · alias : tf-idf, term frequency-inverse document frequency, pondération tf-idf
- **Traitement du langage naturel** — domaines : data-sci, ml-eng, ai-eng · alias : NLP, natural language processing, TALN, TAL, traitement automatique du langage

### ml/non-supervise
- **Apprentissage non supervisé** — domaines : data-sci · alias : Unsupervised learning, Apprentissage non supervise, Méthodes non supervisées
- **Classification hiérarchique (CAH)** — domaines : data-sci · alias : CAH, Classification ascendante hiérarchique, Hierarchical clustering, HAC, Agglomerative clustering, Dendrogramme
- **Clustering** — domaines : data-sci · alias : Partitionnement, Partitionnement non supervisé, Cluster analysis, Analyse de clusters, Regroupement
- **Clustering evaluation** — domaines : data-sci · alias : Évaluation du clustering, évaluation de clustering, silhouette, indice de silhouette, ARI, Adjusted Rand Index, NMI, AMI, Davies-Bouldin, Calinski-Harabasz, DBCV
- **Clustering hiérarchique par densité** — domaines : data-sci · alias : Hierarchical DBSCAN, Hierarchical Density-Based Spatial Clustering
- **DBSCAN** — domaines : data-sci · alias : Density-Based Spatial Clustering, Density-Based Spatial Clustering of Applications with Noise
- **Gaussian Mixture Models (GMM)** — domaines : data-sci · alias : GMM, Mélange de gaussiennes, Modèle de mélange gaussien, Mixture models, Mélanges gaussiens
- **ICA** — domaines : data-sci · alias : Independent Component Analysis, Analyse en composantes indépendantes, ACI, FastICA, Séparation aveugle de sources, Blind source separation
- **K-Means** — domaines : data-sci · alias : K-means, kmeans, K-moyennes, Lloyd, k-means++
- **k-médoïds (PAM)** — domaines : data-sci · alias : k-medoids, PAM, Partitioning Around Medoids, k-médoïdes, CLARA
- **Manifold learning** — domaines : data-sci · alias : manifold learning, apprentissage de variété, Isomap, LLE, Locally Linear Embedding, Kernel PCA, Laplacian Eigenmaps, spectral embedding
- **NMF** — domaines : data-sci · alias : Non-negative Matrix Factorization, Factorisation en matrices non négatives, Factorisation non négative, NNMF, Semi-NMF, Convex NMF
- **t-SNE and UMAP** — domaines : data-sci · alias : t-SNE, UMAP, visualisation haute dimension

### ml/orchestration
- **CI-CD pour le ML** — domaines : mlops · alias : CI/CD pour le ML, CI/CD ML, CD4ML, intégration continue ML, livraison continue ML, entraînement continu, continuous training

### ml/plateforme
- **Plateforme data & IA — concept** — domaines : data-sci, data-eng, mlops, ml-eng · alias : plateforme ML, plateforme data science, build vs buy, enfermement fournisseur, vendor lock-in

### ml/rl
- **Actor-Critic methods** — domaines : ml-eng · alias : actor-critic, acteur-critique, méthodes acteur-critique, A2C, A3C, advantage actor-critic
- **AlphaZero and self-play** — domaines : ml-eng, ai-eng · alias : AlphaZero, self-play, jeu contre soi-même, AlphaGo Zero, MuZero, apprentissage par self-play
- **Bellman equations** — domaines : ml-eng · alias : équations de Bellman, équation de Bellman, Bellman equation, Bellman optimality, optimalité de Bellman, Bellman backup
- **Counterfactual Regret Minimization** — domaines : ml-eng, ai-eng · alias : CFR, counterfactual regret minimization, minimisation du regret contrefactuel, CFR+, regret matching, Deep CFR, MCCFR
- **Exploration vs exploitation** — domaines : ml-eng, ai-eng · alias : exploration vs exploitation, exploration-exploitation, dilemme exploration-exploitation, exploration/exploitation, explore-exploit
- **Imitation learning** — domaines : ml-eng, ai-eng · alias : imitation learning, apprentissage par imitation, behavioral cloning, BC, learning from demonstration, inverse RL, IRL, GAIL
- **Markov Decision Process** — domaines : ml-eng · alias : MDP, processus de décision markovien, processus décisionnel de Markov, Markov decision process
- **Model-based RL** — domaines : ml-eng · alias : model-based RL, RL basé modèle, model-based reinforcement learning, RL avec modèle, world models, planification
- **Monte Carlo Tree Search** — domaines : ml-eng, ai-eng · alias : MCTS, Monte Carlo Tree Search, recherche arborescente Monte-Carlo, UCT, UCB applied to trees
- **Offline RL** — domaines : ml-eng · alias : offline RL, RL hors ligne, batch RL, offline reinforcement learning, RL hors interaction, batch reinforcement learning
- **Policy gradient** — domaines : ml-eng, ai-eng · alias : policy gradient, gradient de politique, méthodes basées politique, policy-based methods, REINFORCE, policy optimization
- **PPO** — domaines : ml-eng, ai-eng · alias : PPO, Proximal Policy Optimization, optimisation proximale de politique, clipped surrogate
- **Q-learning and DQN** — domaines : ml-eng · alias : Q-learning, DQN, Deep Q-Network, deep Q-learning, Q-apprentissage, apprentissage par Q
- **Reinforcement learning** — domaines : ml-eng, ai-eng · alias : RL, apprentissage par renforcement, reinforcement learning, agent-environnement
- **Reward shaping and hacking** — domaines : ml-eng, ai-eng · alias : reward shaping, reward hacking, façonnage de récompense, détournement de récompense, specification gaming, reward design, potential-based shaping
- **Théorie des jeux** — domaines : ml-eng, ai-eng · alias : game theory, théorie des jeux, équilibre de Nash, Nash equilibrium, jeu à somme nulle, zero-sum, information imparfaite, minimax
- **Value functions** — domaines : ml-eng · alias : fonctions de valeur, fonction de valeur, value function, V-function, Q-function, fonction Q, fonction de valeur d'état-action

### ml/series-temporelles
- **ARIMA SARIMA** — domaines : data-sci, ml-eng · alias : ARIMA, SARIMA, ARMA, Box-Jenkins, AutoARIMA
- **Autocorrelation** — domaines : data-sci · alias : Autocorrélation, ACF, PACF, Fonction d'autocorrélation, Corrélogramme
- **Causalité de Granger** — domaines : data-sci, ml-eng · alias : Granger, Granger causality, test de Granger, causalité au sens de Granger, grangercausalitytests
- **Exponential smoothing** — domaines : data-sci, ml-eng · alias : Lissage exponentiel, ETS, Holt-Winters, SES, Holt, AutoETS
- **Forecasting framing** — domaines : data-sci, ml-eng · alias : Cadrage forecasting, Cadrage d'une prévision, Forecasting problem framing
- **Forecasting metrics** — domaines : data-sci, ml-eng · alias : Métriques de prévision, MAPE, sMAPE, MASE, WAPE, RMSSE, pinball loss, forecast accuracy
- **Foundation models pour séries temporelles** — domaines : data-sci, ml-eng · alias : Time series foundation models, TSFM, Modèles de fondation séries temporelles, Foundation models time series, Zero-shot forecasting
- **Hierarchical forecasting** — domaines : data-sci, ml-eng · alias : Prévision hiérarchique, Réconciliation, Hierarchical reconciliation, MinT, bottom-up, top-down
- **Intermittent demand** — domaines : data-sci, ml-eng · alias : Demande intermittente, Croston, SBA, TSB, demande sporadique, slow movers
- **Stationarity** — domaines : data-sci · alias : Stationnarité, Série stationnaire, Stationnaire, Racine unitaire
- **Time series feature engineering** — domaines : data-sci, ml-eng · alias : Features temporelles, Lag features, Rolling features, Fourier terms, Time series features
- **Walk-forward CV** — domaines : data-sci, ml-eng · alias : Validation glissante, Backtesting, Rolling origin, Expanding window, Time series cross-validation, cutoff, cutoffs

### ml/serving
- **Déploiement de modèles** — domaines : mlops · alias : model deployment, déploiement de modèle, canary, blue-green, shadow deployment, progressive delivery, déploiement progressif, rollout
- **Inférence en bordure - modèles sur du matériel d'atelier** — domaines : mlops, infra-ops · alias : Inférence en bordure : modèles sur du matériel d'atelier, inférence en bordure, inférence edge, edge inference, edge AI, inférence sur site, IA en bordure

### ml/socle
- **Adaptation de domaine** — domaines : data-sci, ml-eng, mlops · alias : Domain adaptation, adaptation de domaine non supervisée, UDA, unsupervised domain adaptation, domain shift, décalage de domaine, covariate shift, décalage de covariables, importance weighting, pondération par importance, DANN, adaptation au test, test-time adaptation, TTA, généralisation de domaine, domain generalization, transfert entre machines
- **Analyse discriminante** — domaines : data-sci, ml-eng · alias : LDA, QDA, Linear Discriminant Analysis, Quadratic Discriminant Analysis, Analyse discriminante linéaire, Analyse factorielle discriminante, AFD, LinearDiscriminantAnalysis
- **Apprentissage fédéré** — domaines : ml-eng, mlops · alias : Federated learning, FL, apprentissage fédéré, entraînement fédéré, FedAvg, Federated Averaging, FedProx, FedSGD, cross-device, cross-silo, inter-appareils, inter-silos, non-IID, hétérogénéité des clients, fuite de gradients, gradient inversion, deep leakage from gradients, agrégation sécurisée, secure aggregation, apprentissage collaboratif sans partage de données
- **Apprentissage semi-supervisé** — domaines : data-sci, ml-eng · alias : Semi-supervised learning, SSL, apprentissage semi supervisé, peu d'étiquettes, données non étiquetées, auto-apprentissage, self-training, pseudo-étiquettes, pseudo-labels, pseudo-labeling, régularisation par cohérence, consistency regularization, Mean Teacher, FixMatch, propagation de labels, label propagation, label spreading, hypothèse de cluster, hypothèse de la variété, apprentissage transductif
- **Apprentissage supervisé** — domaines : data-sci, ml-eng · alias : Supervised learning, Apprentissage supervise, Modélisation supervisée
- **Classification** — domaines : data-sci, ml-eng · alias : Classification supervisée, Classifieur, Classifier, Classement
- **Confidentialité différentielle** — domaines : data-sci, ml-eng · alias : Differential privacy, DP, ε-DP, (ε, δ)-DP, budget de confidentialité, privacy budget, mécanisme de Laplace, mécanisme gaussien, sensibilité, composition, DP-SGD, moments accountant, écrêtage des gradients, Opacus, JAX Privacy, TensorFlow Privacy, VaultGemma, unité de confidentialité
- **GAM** — domaines : data-sci, ml-eng · alias : Modèles additifs généralisés, Generalized Additive Model, Modèle additif généralisé
- **Gaussian Process** — domaines : data-sci, ml-eng · alias : GP, Processus gaussien, Régression par processus gaussien, GaussianProcessRegressor, Krigeage, Kriging
- **GLM** — domaines : data-sci, ml-eng · alias : Modèles linéaires généralisés, Generalized Linear Model, Modèle linéaire généralisé
- **Histoire de l'IA (1943-2026)** — domaines : ml-eng, ai-eng · alias : histoire de l'intelligence artificielle, chronologie de l'IA, hiver de l'IA, AI winter, jalons de l'IA, premier hiver de l'IA, second hiver de l'IA
- **k-NN** — domaines : data-sci, ml-eng · alias : KNN, k plus proches voisins, k-Nearest Neighbors, Plus proches voisins, KNeighborsClassifier, Apprentissage paresseux, Lazy learning
- **Learning to rank** — domaines : data-sci, ml-eng · alias : LTR, Apprentissage du classement, Classement supervisé, LambdaMART, LambdaRank, RankNet, ListNet, RankSVM, pointwise, pairwise, listwise, Unbiased learning to rank, ULTR
- **Méthodes à noyau** — domaines : data-sci, ml-eng · alias : Kernel methods, Méthodes à noyaux, Fonction noyau, Kernel ridge regression, Régression ridge à noyau, KRR, Random Fourier Features, Nyström, RKHS, Neural Tangent Kernel, NTK
- **Naive Bayes** — domaines : data-sci, ml-eng · alias : Bayésien naïf, Classifieur bayésien naïf, GaussianNB, MultinomialNB, BernoulliNB, ComplementNB
- **Perceptron et MLP** — domaines : data-sci, ml-eng · alias : Perceptron, MLP, Multi-Layer Perceptron, Perceptron multicouche, Réseau de neurones, Feedforward network, MLPClassifier
- **Régression** — domaines : data-sci, ml-eng · alias : Regression, Régression supervisée, Modélisation de cible continue
- **Régression et classification multi-sorties** — domaines : data-sci · alias : multi-output, multioutput, multi-sorties, multi-target, multi-label, MultiOutputRegressor, MultiOutputClassifier, RegressorChain, ClassifierChain
- **Régression linéaire** — domaines : data-sci, ml-eng · alias : Linear regression, OLS, Moindres carrés ordinaires
- **Régression logistique** — domaines : data-sci, ml-eng · alias : Logistic regression, Régression logit
- **Régression quantile** — domaines : data-sci, ml-eng · alias : Quantile regression, QuantileRegressor, Perte pinball, Pinball loss, Régression médiane, Intervalles de prédiction
- **Régularisation** — domaines : data-sci, ml-eng · alias : Ridge, Lasso, ElasticNet, Pénalisation L1/L2, Regularization
- **SVM** — domaines : data-sci, ml-eng · alias : Support Vector Machine, Machine à vecteurs de support, Séparateur à vaste marge, SVC, SVR, Astuce du noyau, Kernel trick
- **Systèmes de recommandation** — domaines : data-sci, ml-eng · alias : recommender systems, recsys, filtrage collaboratif, collaborative filtering, factorisation matricielle, matrix factorization, two-tower
- **Types de données et choix de modèle** — domaines : data-sci, ml-eng · alias : Choix de modèle, Model selection, Quel modèle choisir, Aiguillage modèle, Cheat sheet modèles, Types de variables

### ml/tabulaire
- **AdaBoost** — domaines : data-sci, ml-eng · alias : Adaptive Boosting, Boosting adaptatif, AdaBoostClassifier, SAMME
- **Arbres de décision** — domaines : data-sci, ml-eng · alias : Decision tree, Arbre de décision, CART
- **Bagging** — domaines : data-sci, ml-eng · alias : Bootstrap aggregating, Ensachage
- **Boosting** — domaines : data-sci, ml-eng · alias : Boostage
- **Encodage des variables catégorielles** — domaines : data-sci · alias : Encodage catégoriel, Categorical encoding, One-Hot encoding, Target encoding, Weight of Evidence, WoE
- **Ensembling** — domaines : data-sci, ml-eng · alias : méthodes d'ensemble, ensemble learning, ensemble de modèles, agrégation de modèles
- **Extra Trees** — domaines : data-sci, ml-eng · alias : ExtraTrees, Extremely Randomized Trees, Arbres extrêmement aléatoires, ExtraTreesClassifier, Extra-Trees
- **Gradient Boosting (GBDT)** — domaines : data-sci, ml-eng · alias : GBDT, Gradient boosting, Gradient boosted trees, Boosting de gradient, GBM
- **Imbalanced classification** — domaines : data-sci, ml-eng · alias : classes déséquilibrées, déséquilibre de classes, class imbalance
- **Imputation des valeurs manquantes** — domaines : data-sci · alias : Imputation, Missing value imputation, Gestion des valeurs manquantes, MICE, KNN imputer
- **Ingénierie des caractéristiques** — domaines : data-sci, ml-eng · alias : Feature engineering, Ingénierie des variables, Feature preprocessing
- **Mise à l'échelle** — domaines : data-sci · alias : Normalisation, Standardisation, Feature scaling, Scaling, StandardScaler, MinMaxScaler, RobustScaler
- **Mécanismes de données manquantes** — domaines : data-sci · alias : MCAR, MAR, MNAR, missingness, mécanisme du manque, données manquantes, missing data mechanism, Rubin
- **Random Forest** — domaines : data-sci, ml-eng · alias : RF, Forêts aléatoires, Random forests, Forêt aléatoire
- **Sélection de variables** — domaines : data-sci, ml-eng · alias : Feature selection, Sélection de caractéristiques, Sélection d'attributs, RFE, SelectKBest

### ml/tracking
- **Model registry & versioning** — domaines : mlops · alias : model registry, registre de modèles, model versioning, versioning de modèles, lignage de modèle, model lineage, champion-challenger

### ml/vision
- **Apprentissage auto-supervisé en vision** — domaines : data-sci, ml-eng · alias : self-supervised learning, SSL, auto-supervisé, SimCLR, MoCo, BYOL, DINO, MAE, masked autoencoder
- **Architectures CNN** — domaines : ml-eng · alias : ResNet, MobileNet, EfficientNet, ConvNeXt, backbone vision, CNN architectures
- **Augmentation d'images** — domaines : data-sci, ml-eng · alias : data augmentation, augmentation de données, Mixup, CutMix, RandAugment
- **Classification d'images** — domaines : data-sci, ml-eng · alias : image classification, classification d'image, top-1, top-5, ImageNet
- **Détection d'objets** — domaines : data-sci, ml-eng · alias : object detection, détection d'objet, bounding box, boîtes englobantes, anchors, NMS, YOLO, Faster R-CNN, RetinaNet, DETR
- **Estimation de pose** — domaines : data-sci, ml-eng · alias : pose estimation, keypoints, points-clés, pose humaine, OpenPose, HRNet, ViTPose, MediaPipe, OKS, PCK, heatmap
- **Metric learning & ré-identification** — domaines : data-sci, ml-eng · alias : metric learning, apprentissage de métrique, ré-identification, re-identification, re-id, person re-id, reconnaissance faciale, face recognition, triplet loss, contrastive loss, ArcFace, CosFace, Siamese, CMC, Rank-1
- **Modèles de fondation vision** — domaines : ml-eng, ai-eng · alias : foundation models vision, vision foundation models, CLIP, DINOv2, DINOv3, SigLIP, OpenCLIP, modèles de fondation visuels
- **Métriques vision** — domaines : data-sci, ml-eng · alias : métriques de vision, vision metrics, mAP, mean average precision, IoU, intersection over union, Dice, mIoU, AP
- **OCR** — domaines : data-sci, ml-eng · alias : reconnaissance optique de caractères, reconnaissance de texte, text recognition, text detection, scene text, Tesseract, PaddleOCR, EasyOCR, docTR, CRNN, CTC, TrOCR, CER, WER
- **Rendu neuronal 3D & estimation de profondeur** — domaines : data-sci, ml-eng · alias : NeRF, neural radiance fields, 3D Gaussian Splatting, 3DGS, gaussian splatting, rendu neuronal, novel view synthesis, estimation de profondeur, depth estimation, MiDaS, DPT, Depth Anything
- **Segment Anything (SAM)** — domaines : ml-eng, ai-eng · alias : SAM, Segment Anything Model, segmentation promptable, promptable segmentation, SAM 2, SAM 3, SA-1B
- **Segmentation** — domaines : data-sci, ml-eng · alias : segmentation d'image, image segmentation, segmentation sémantique, segmentation d'instance, segmentation panoptique, U-Net, Mask R-CNN, DeepLab
- **Suivi d'objets** — domaines : data-sci, ml-eng · alias : object tracking, MOT, multi-object tracking, suivi multi-cibles, tracking-by-detection, SORT, DeepSORT, ByteTrack, Kalman, MOTA, IDF1, HOTA
- **Transfer learning vision** — domaines : data-sci, ml-eng · alias : transfer learning, transfert d'apprentissage, fine-tuning vision, feature extraction, backbone gelé
- **Vision par ordinateur** — domaines : data-sci, ml-eng · alias : computer vision, CV, vision
- **Vision Transformers (ViT)** — domaines : ml-eng, ai-eng · alias : ViT, Vision Transformer, vision transformers, DeiT, Swin Transformer, transformeur de vision

### network/acces-distant
- **Accès distant derrière un NAT** — domaines : infra-ops · alias : accès distant, traversée de NAT, VPN maillé, tunnel inverse
- **Segmentation réseau et confiance zéro** — domaines : infra-ops · alias : segmentation du réseau, segmentation réseau, cloisonnement réseau, VLAN, microsegmentation, confiance zéro, zero trust, ZTNA

### network/analyse
- **Analyse du trafic réseau** — domaines : infra-ops · alias : analyse de trafic, capture de paquets, analyse de flux, NetFlow, IPFIX, sniffing, pcap
- **Détection d'intrusion** — domaines : infra-ops · alias : IDS, IPS, NIDS, HIDS, IDPS, système de détection d'intrusion, détection d'intrusions

### observability/supervision
- **Journalisation structurée et traçabilité** — domaines : infra-ops, mlops · alias : logs structurés, structured logging, logging Python, structlog, loguru, identifiant de corrélation, correlation id, canonical log lines, wide events, journalisation, syslog
- **Métriques, logs et traces** — domaines : infra-ops, mlops · alias : three pillars, trois piliers, télémétrie, telemetry, signaux d'observabilité, métriques logs traces
- **SLO et alerting** — domaines : infra-ops, mlops · alias : SLO, SLI, SLA, service level objective, budget d'erreur, error budget, burn rate, taux de consommation, alerting, alerte sur les SLO

### security/analyse
- **Supply chain logicielle et SBOM** — domaines : infra-ops, mlops · alias : sbom, software bill of materials, supply chain logicielle, chaîne d'approvisionnement logicielle, vex, cyclonedx, spdx, nomenclature logicielle, provenance
- **Test d'intrusion** — domaines : infra-ops, ai-eng · alias : pentest, penetration testing, test de pénétration, tests d'intrusion, pentesting

### security/auth
- **OAuth2 et OpenID Connect** — domaines : infra-ops, ai-eng · alias : oauth2, oauth 2.0, oidc, openid connect, authorization code pkce, jeton d'accès, id token

### security/ia
- **AI security** — domaines : ai-eng · alias : sécurité IA, sécurité LLM, LLM security, AI security, OWASP LLM Top 10, sécurité des apps LLM
- **Chaîne d'approvisionnement des serveurs MCP et des skills** — domaines : ai-eng, infra-ops · alias : supply chain MCP, serveur MCP malveillant, empoisonnement d'outil, tool poisoning, rug pull MCP, skills tiers, ASI04, McpInject
- **Données personnelles et anonymisation pour LLM** — domaines : ai-eng, infra-ops · alias : données personnelles et LLM, RGPD et LLM, PII masking, masquage de données personnelles, pseudonymisation, anonymisation de données personnelles, PII
- **Excessive agency et lethal trifecta** — domaines : ai-eng, infra-ops · alias : excessive agency, agence excessive, lethal trifecta, trifecta létale, triade mortelle, OWASP LLM06, LLM06, exfiltration par un agent
- **Garde-fous hors modèle** — domaines : ai-eng, infra-ops · alias : garde-fous hors du modèle, règles hors modèle, enforcement hors modèle, sécurité hors du modèle, runtime enforcement, complete mediation, médiation complète
- **Guardrails** — domaines : ai-eng · alias : garde-fous, guardrails, garde-fous LLM, garde-fous d'entrée/sortie
- **Isolation par politique déclarative** — domaines : ai-eng, infra-ops · alias : politique déclarative, isolation déclarative, policy-as-code pour agents, Landlock et seccomp, proxy réseau à politique, identifiants substitués, credentials substitués, deny by default
- **Jailbreaking and defenses** — domaines : ai-eng · alias : jailbreak, jailbreaking, contournement de l'alignement, jailbreaking and defenses, DAN
- **Prompt injection** — domaines : ai-eng · alias : injection de prompt, prompt injection, indirect prompt injection, injection indirecte, LLM01
- **Référentiels de risques (OWASP, MITRE ATLAS)** — domaines : ai-eng, infra-ops · alias : OWASP Top 10 agentique, OWASP Agentic Top 10, ASI01, MITRE ATLAS, NIST AI 100-2, taxonomie des attaques sur l'IA, référentiels de sécurité IA
- **Sandboxing de code généré** — domaines : ai-eng · alias : sandboxing, sandbox, bac à sable, code execution sandbox, exécution isolée, microVM

### security/secrets
- **Gestion des secrets** — domaines : infra-ops, mlops · alias : secrets management, gestion de secrets, coffre à secrets, secret zéro, rotation des secrets
- **Honeytokens** — domaines : infra-ops · alias : honeytoken, canary tokens, canarytokens, jetons canari, faux secrets, leurres

### signal/traitement
- **Analyse vibratoire** — domaines : data-sci, ml-eng · alias : Vibration analysis, Analyse de vibrations, Suivi d'ordres, Order tracking, Facteur de crête
- **Filtrage numérique** — domaines : data-sci, ml-eng · alias : filtre numérique, Butterworth, fenêtrage, apodisation, FIR, IIR, transformée de Hilbert, digital filter
- **Ondelettes** — domaines : data-sci, ml-eng · alias : wavelets, DWT, CWT, transformée en ondelettes, multirésolution, scalogramme
- **STFT et spectrogramme** — domaines : data-sci, ml-eng · alias : STFT, spectrogramme, short-time Fourier transform, mel-spectrogramme, MFCC, mel spectrogram
- **Traitement du signal** — domaines : data-sci, ml-eng · alias : TdS, signal processing, DSP, traitement numérique du signal
- **Transformée de Fourier** — domaines : data-sci, ml-eng · alias : FFT, DFT, transformée de Fourier discrète, transformée de Fourier rapide, analyse spectrale, domaine fréquentiel

### stats/bayesien
- **A priori conjugués** — domaines : data-sci · alias : conjugate priors, conjugate prior, lois a priori conjuguées, prior conjugué, conjugaison
- **Estimation MAP** — domaines : data-sci · alias : MAP, maximum a posteriori, maximum a posteriori estimation, estimation maximum a posteriori
- **Inférence bayésienne** — domaines : data-sci · alias : Bayesian inference, inference bayesienne, Bayes, statistique bayésienne
- **MCMC** — domaines : data-sci · alias : Markov chain Monte Carlo, Monte-Carlo par chaînes de Markov, Metropolis-Hastings, NUTS, Gibbs
- **Modèles graphiques probabilistes** — domaines : data-sci · alias : Modèles graphiques probabilistes, modèles graphiques, probabilistic graphical models, PGM, réseaux bayésiens, réseau bayésien, Bayesian network, Bayes net, belief network, champs de Markov, champ de Markov, Markov random field, MRF, réseau de Markov, modèle graphique orienté, modèle graphique non orienté, d-séparation, d-separation, élimination de variables, variable elimination, arbre de jonction, junction tree, propagation de croyances, belief propagation, loopy belief propagation, pgmpy
- **Monte Carlo et inférence variationnelle** — domaines : data-sci · alias : Monte Carlo et inférence variationnelle, Monte Carlo, méthodes de Monte Carlo, inférence variationnelle, variational inference, VI, ELBO, evidence lower bound, champ moyen, mean field, CAVI, ADVI, échantillonnage préférentiel, importance sampling, échantillonnage par rejet, rejection sampling, reparameterization trick, astuce de reparamétrisation, SVI, BBVI, PSIS, Pareto smoothed importance sampling

### stats/causal
- **Diff-in-Diff** — domaines : data-sci · alias : DiD, difference-in-differences, différence des différences, doubles différences
- **Découverte causale** — domaines : data-sci · alias : causal discovery, structure learning causale, apprentissage de structure causale, causal structure learning, PC algorithm, algorithme PC, FCI, GES, greedy equivalence search, LiNGAM, NOTEARS, d-séparation, d-separation, CPDAG, classe d'équivalence de Markov, Markov equivalence class, varsortability, fidélité, faithfulness, suffisance causale
- **Inférence causale** — domaines : data-sci · alias : causal inference, inférence causale, causalité, DAG, confounding, confondeur, backdoor, propensity score, score de propension
- **Modélisation d'uplift** — domaines : data-sci · alias : uplift modeling, uplift, modélisation de l'uplift, effet incrémental, CATE, conditional average treatment effect, effet de traitement hétérogène, heterogeneous treatment effects, HTE, meta-learner, S-learner, T-learner, X-learner, R-learner, DR-learner, causal tree, arbre causal, causal forest, forêt causale, courbe de Qini, Qini, AUUC, ciblage marketing

### stats/experimentation
- **A/B testing** — domaines : data-sci · alias : AB testing, test A/B, split testing, online controlled experiment, OCE, randomized experiment
- **CUPED** — domaines : data-sci · alias : Controlled-experiment Using Pre-Experiment Data, variance reduction, regression adjustment
- **Multi-armed bandits** — domaines : data-sci · alias : MAB, bandit manchot, bandits, Epsilon-Greedy, Thompson Sampling, exploration-exploitation
- **Sequential testing** — domaines : data-sci · alias : test séquentiel, analyse séquentielle, peeking, always-valid inference, SPRT, alpha spending

### stats/exploratoire
- **CA** — domaines : data-sci · alias : AFC, Analyse des correspondances, Analyse factorielle des correspondances, Correspondence Analysis
- **FAMD** — domaines : data-sci · alias : AFDM, Analyse factorielle de données mixtes, Factor Analysis of Mixed Data
- **GPA** — domaines : data-sci · alias : Generalized Procrustes Analysis, Analyse procustéenne généralisée, Procruste généralisé
- **HCPC** — domaines : data-sci · alias : Classification hiérarchique sur composantes principales, Hierarchical Clustering on Principal Components
- **MCA** — domaines : data-sci · alias : ACM, Analyse des correspondances multiples, Multiple Correspondence Analysis
- **MFA** — domaines : data-sci · alias : AFM, Analyse factorielle multiple, Multiple Factor Analysis
- **PCA** — domaines : data-sci · alias : ACP, Analyse en composantes principales, Principal Component Analysis
- **PGA** — domaines : data-sci · alias : Principal Geodesic Analysis, Analyse géodésique principale
- **Réduction de dimension** — domaines : data-sci · alias : dimensionality reduction, réduction de dimensionnalité

### stats/inference
- **Analyse de puissance** — domaines : data-sci · alias : power analysis, statistical power, taille d'échantillon
- **Analyse de survie** — domaines : data-sci · alias : survival analysis, time-to-event, analyse de survie, Kaplan-Meier, Cox, risques proportionnels, hazard, censure
- **Bootstrap** — domaines : data-sci · alias : resampling, rééchantillonnage
- **Correction des tests multiples** — domaines : data-sci · alias : multiple testing, multiple comparisons, Bonferroni, FDR
- **Facteurs de Bayes et tailles d'effet** — domaines : data-sci · alias : Facteurs de Bayes et tailles d'effet, facteur de Bayes, facteurs de Bayes, Bayes factor, BF, BF10, taille d'effet, tailles d'effet, effect size, d de Cohen, Cohen's d, g de Hedges, Hedges' g, eta carré, êta carré, omega carré, f² de Cohen, rapport de cotes, odds ratio, a priori JZS, Cauchy prior, paradoxe de Jeffreys-Lindley, Jeffreys-Lindley paradox, déclaration de l'ASA sur les p-valeurs, significativité statistique, e-values, ROPE
- **Intervalles de confiance** — domaines : data-sci · alias : confidence interval, confidence intervals, IC
- **MANOVA et tests multivariés** — domaines : data-sci · alias : MANOVA, tests multivariés, multivariate analysis of variance, Hotelling, Hotelling T2, Wilks lambda, trace de Pillai
- **Maximum de vraisemblance** — domaines : data-sci · alias : MLE, maximum likelihood estimation, maximum likelihood, vraisemblance maximale
- **Modèles à effets mixtes** — domaines : data-sci · alias : mixed effects models, mixed models, modèles mixtes, modèles linéaires mixtes, LMM, linear mixed model, multilevel model, modèle multiniveau, modèle hiérarchique, random effects, effets aléatoires, random intercept, intercept aléatoire, random slope, pente aléatoire, REML, pseudo-réplication, pseudoreplication, partial pooling, lme4, MixedLM
- **Prédiction conforme** — domaines : data-sci · alias : conformal prediction, conformal inference, inférence conforme, split conformal, conformal split, jackknife+, CV+, full conformal, ensembles de prédiction, prediction sets, intervalle de prédiction, distribution-free, couverture marginale, couverture conditionnelle, conformal risk control, adaptive conformal inference, ACI, MAPIE
- **Test du khi-deux** — domaines : data-sci · alias : chi-squared, chi-square, khi2, test d'indépendance
- **Test t et ANOVA** — domaines : data-sci · alias : t-test, ANOVA, test de Student, comparaison de moyennes
- **Tests d'hypothèse** — domaines : data-sci · alias : hypothesis testing, test statistique, H0, significativité
- **Tests non paramétriques** — domaines : data-sci · alias : non-parametric, non-parametric tests, Wilcoxon, Mann-Whitney, Kruskal-Wallis

### stats/probabilite
- **Chaînes de Markov** — domaines : data-sci · alias : Markov chains, propriété de Markov, Markov property
- **Inégalités de concentration** — domaines : data-sci · alias : Concentration inequalities, Hoeffding, Chebyshev, inégalité de Markov
- **Loi de Weibull** — domaines : data-sci, mlops · alias : Weibull, Weibull distribution, distribution de Weibull, Weibull à deux paramètres, courbe en baignoire, bathtub curve, durée de vie Weibull, B10
- **Loi des grands nombres** — domaines : data-sci · alias : Law of large numbers, LGN, LLN
- **Modèles de Markov cachés et filtre de Kalman** — domaines : data-sci · alias : HMM, hidden Markov model, modèle de Markov caché, Kalman filter, filtre de Kalman, state-space model, modèle à espace d'états, modèle d'état latent, Baum-Welch, Viterbi, forward-backward, EKF, UKF, extended Kalman filter, unscented Kalman filter, particle filter, filtre particulaire, RTS smoother, lisseur de Kalman, HSMM, linear Gaussian state-space model, LGSSM
- **Mouvement brownien** — domaines : data-sci · alias : Brownian motion, processus de Wiener, Wiener process
- **Processus de Poisson** — domaines : data-sci · alias : Poisson process, processus ponctuel de Poisson
- **Théorie des valeurs extrêmes** — domaines : data-sci · alias : Théorie des valeurs extrêmes, valeurs extrêmes, extreme value theory, EVT, loi des extrêmes, GEV, loi GEV, generalized extreme value, loi de Pareto généralisée, GPD, generalized Pareto, POT, peaks over threshold, dépassements de seuil, block maxima, maxima par blocs, niveau de retour, return level, période de retour, return period, indice de queue, tail index, estimateur de Hill, Fisher-Tippett-Gnedenko, Pickands-Balkema-de Haan, loi de Gumbel, loi de Fréchet, SPOT, DSPOT
- **Théorème central limite** — domaines : data-sci · alias : Central limit theorem, CLT, TCL

### storage/objet
- **Stockage objet et API S3** — domaines : data-eng, mlops, infra-ops · alias : API S3, compatibilité S3, S3-compatible, choisir un stockage objet on-prem

### web/api
- **API REST, GraphQL et gRPC** — domaines : ai-eng, data-eng, mlops · alias : REST, API REST, GraphQL, gRPC, protocol buffers, protobuf, openapi, problem details, pagination par curseur, versionnage d'API, api first

### web/backend
- **Programmation asynchrone en Python** — domaines : ai-eng, mlops, data-eng · alias : asyncio, async await, coroutines Python, boucle d'événements, event loop, TaskGroup, concurrence structurée, structured concurrency, python sans gil, free-threading, bloquer la boucle

### web/proxy
- **Reverse proxy et TLS** — domaines : infra-ops, mlops · alias : reverse proxy, terminaison tls, tls interne, autorité de certification interne, gateway api et ingress

## Comparatifs — ce qui départage plusieurs briques

### automation/no-code
- **Comparatif - Automatisation no-code** — —

### compute/a-la-demande
- **Comparatif - Isolation d'exécution d'un agent** — —

### compute/distribue
- **Comparatif - Calcul distribué** — —

### data/bi
- **Comparatif - BI auto-hébergée** — —

### data/catalogue
- **Comparatif - Catalogues et lignage de données** — —

### data/eda
- **Comparatif - Outils EDA - profiling** — —

### data/fiabilite
- **Comparatif - Qualité de données** — —
- **Comparatif - Versionnage de données** — —

### data/industrie
- **Comparatif - Brokers MQTT** — —

### data/ingestion
- **Comparatif - Ingestion de données** — —

### data/messagerie
- **Comparatif - Brokers de messages** — —

### data/orchestration
- **Comparatif - Orchestrateurs data** — —

### data/parsing
- **Comparatif - Parsing de documents** — —

### data/scraping
- **Comparatif - Scraping** — —

### data/tableau
- **Comparatif - Manipulation de données** — —

### data/transformation
- **Comparatif - Transformation SQL** — —

### data/viz
- **Comparatif - Visualisation** — —

### database/admin
- **Comparatif - Clients de bases de données** — —

### database/analytique
- **Comparatif - Bases colonnes** — —

### database/cle-valeur
- **Comparatif - Bases NoSQL** — —

### database/graphe
- **Comparatif - Bases graphes** — —

### database/migration
- **Comparatif - Migrations de schéma** — —

### database/orm
- **Comparatif - ORM** — —

### database/rdf
- **Comparatif - Moteurs RDF** — —
- **Comparatif - Outils RDF et OWL en Python** — —

### database/recherche
- **Comparatif - Moteurs de recherche** — —

### database/relationnel
- **Comparatif - Bases relationnelles** — —

### database/series-temporelles
- **Comparatif - Bases temporelles** — —

### database/vecteur
- **Comparatif - Bases vectorielles** — —

### design/diagramme
- **Comparatif - Diagrammes** — —

### design/ui
- **Comparatif - Design & prototypage** — —

### devops/ci
- **Comparatif - CI-CD auto-hébergé** — —

### devops/conteneur
- **Comparatif - Orchestration de conteneurs** — —
- **Comparatif - Registres d'images** — —

### devtools/cli
- **Comparatif - Frameworks CLI** — —

### devtools/client-api
- **Comparatif - Clients d'API** — —

### devtools/documentation
- **Comparatif - Générateurs de documentation** — —

### devtools/paquet
- **Comparatif - Gestionnaires de paquets Python** — —

### devtools/projet
- **Comparatif - Suivi de projet auto-hébergé** — —
- **Comparatif - Versions et changelog** — —

### devtools/qualite
- **Comparatif - Vérificateurs de types Python** — —

### llm/agent-de-code
- **Comparatif - Assistants de code IA** — —

### llm/agents
- **Comparatif - Frameworks LLM** — —

### llm/assistant
- **Comparatif - Plateformes LLM auto-hébergées** — —

### llm/eval
- **Comparatif - Évaluation LLM** — —

### llm/finetuning
- **Comparatif - Fine-tuning LLM** — —

### llm/memoire
- **Comparatif - Mémoire pour agents** — —

### llm/observabilite
- **Comparatif - Observabilité LLM** — —

### llm/outillage
- **Comparatif - Dimensionnement et charge LLM** — —

### llm/rag
- **Comparatif - Rerankers** — —

### llm/runtime
- **Comparatif - Exécution & serving LLM** — —

### llm/text-to-sql
- **Comparatif - Frameworks text-to-SQL** — —

### math/optimisation
- **Comparatif - Solveurs d'optimisation** — —

### ml/anomalie
- **Comparatif - Détection d'anomalies** — —
- **Comparatif - Détection d'anomalies en séries temporelles** — —
- **Comparatif - Détection d'anomalies visuelles** — —

### ml/embeddings
- **Comparatif - Embeddings** — —

### ml/hyperopt
- **Comparatif - Optimisation d'hyperparamètres** — —

### ml/interpretabilite
- **Comparatif - Explicabilité** — —

### ml/monitoring
- **Comparatif - Monitoring de modèles** — —

### ml/nlp
- **Comparatif - NLP** — —

### ml/non-supervise
- **Comparatif - Réduction de dimension** — —

### ml/orchestration
- **Comparatif - Orchestrateurs ML** — —

### ml/plateforme
- **Comparatif - Plateformes data & IA** — —

### ml/rl
- **Comparatif - Reinforcement learning** — —

### ml/series-temporelles
- **Comparatif - Forecasting** — —

### ml/serving
- **Comparatif - Runtimes d'inférence CPU et edge** — —
- **Comparatif - Serving de modèles** — —

### ml/tabulaire
- **Comparatif - Boosting** — —

### ml/tracking
- **Comparatif - Suivi d'expériences ML** — —

### ml/vision
- **Comparatif - Détection & segmentation** — —

### network/acces-distant
- **Comparatif - Accès distant** — —

### security/analyse
- **Comparatif - Scanners de sécurité** — —

### security/auth
- **Comparatif - Fournisseurs d'identité** — —

### security/ia
- **Comparatif - Garde-fous pour LLM** — —

### signal/traitement
- **Comparatif - Traitement du signal** — —

### stats/inference
- **Comparatif - Outils stats** — —

### storage/objet
- **Comparatif - Stockage objet** — —

### ui/data-app
- **Comparatif - Apps data & démos ML** — —
- **Comparatif - Frontends web légers** — —

### web/proxy
- **Comparatif - Reverse proxies** — —

## Patterns — architectures éprouvées

### (sans catégorie)
- **Pattern - Agent sur LLM auto-hébergé** — —
- **Pattern - Détection d'anomalies en deux étages** — —
- **Pattern - Graphe de connaissances industriel sur site** — —
- **Pattern - Inspection visuelle en ligne de production** — —
- **Pattern - Moteur de jeu pur + IA séparée** — —
- **Pattern - Pipeline de maintenance prédictive on-prem** — —
- **Pattern - Pipeline scraping → matching → optimisation** — —
- **Pattern - Prévoir puis optimiser** — —
- **Pattern - RAG structuré graphe + human-in-the-loop** — —
- **Pattern - Stack démo ML locale multi-services** — —

## Rules — règles transverses

### (sans catégorie)
- **Rule - Commits conventionnels et versions automatiques** — —
- **Rule - Config typée** — —
- **Rule - Entraîner sur du normal vérifié** — —
- **Rule - Git et identité** — —
- **Rule - Image Docker minimale** — —
- **Rule - Packaging démo** — —
- **Rule - Projet assisté par agent** — —
- **Rule - Qualité stricte** — —
- **Rule - README, docs et décisions** — —
- **Rule - Secrets hors du dépôt** — —
- **Rule - Structure de projet** — —
- **Rule - Tests Python avec pytest** — —
- **Rule - Toolchain Python** — —
- **Rule - Évaluer une anomalie par événement, pas par point** — —

## hub

### (sans catégorie)
- **Accès distant** — Atteindre une machine ou un service depuis un autre réseau, sans ouvrir de port sur le site.
- **Administration** — Clients graphiques pour explorer, requêter et administrer un serveur de base de données.
- **Agents** — Les bibliothèques avec lesquelles on écrit un agent — une boucle qui planifie, appelle des outils et reprend là où elle en était.
- **Agents de code** — Les agents qui lisent et modifient un dépôt — dans le terminal, dans l'éditeur, ou au-dessus des deux.
- **AI Engineering** — Construire une application autour d'un modèle de langage — contexte, outils, garde-fous, évaluation.
- **Algèbre linéaire** — Le langage dans lequel les données et les modèles sont écrits — normes, produits, projections, et les décompositions qui rendent tout le reste calculable.
- **Analyse de vulnérabilités** — Savoir ce que contient ce qu'on livre et ce que ça expose — composants vulnérables d'une image ou d'un dépôt, secrets oubliés dans l'historique Git, failles dans le code, et suivi des versions déjà livrées.
- **Analyse factorielle** — Résumer un grand tableau par quelques axes qu'on puisse interpréter — l'école française de l'analyse de données, et ses variantes selon le type de variables.
- **Apprentissage par renforcement** — Apprendre par interaction plutôt que sur un jeu de données figé — un agent agit, reçoit une récompense, et ajuste sa politique.
- **Apprentissage profond** — Comment un réseau de neurones est fait et comment on l'entraîne — architectures, optimisation, mise à l'échelle, compression — et les socles qui le font tourner.
- **Assistants** — Les applications d'agent prêtes à déployer — un produit devant un utilisateur, pas une bibliothèque à assembler.
- **Authentification** — Prouver qui appelle — vérifier un jeton dans le code d'une API, ou déléguer la connexion à un fournisseur d'identité ou à un portail placé devant le reverse proxy.
- **Automatisation no-code** — Enchaîner des services par un graphe plutôt que par du code — utile pour l'intégration, trompeur pour la logique métier.
- **Bases de données** — Stocker et interroger de la donnée de façon durable — les familles de moteurs, leurs compromis, et quand basculer de l'une à l'autre.
- **Bases de graphes** — Stocker des entités et leurs relations, et interroger des chemins de profondeur variable — les moteurs de graphe, leurs langages et ce que leur licence permet.
- **Bayésien** — Traiter le paramètre comme une variable aléatoire — une distribution en sortie plutôt qu'un point, au prix d'un a priori assumé et d'un échantillonnage à faire converger.
- **Calcul distribué** — Faire tourner un calcul qui ne tient pas sur une machine — sur plusieurs nœuds, sur GPU, ou sur une infrastructure louée à la demande.
- **Comparatifs** — Ce qui départage plusieurs briques d'un même thème — un tableau par thème, rangé dans le domaine qu'il compare.
- **Conteneurs & orchestration** — Exécuter des applications en conteneurs, de la machine unique au cluster — le moteur, la pile locale, l'orchestrateur et l'outil qui installe dessus.
- **Data & pipelines** — Amener la donnée d'où elle est jusqu'à une forme exploitable — la collecter, la mettre en forme, la faire circuler, la regarder.
- **Data Engineering** — Amener la donnée d'où elle naît jusqu'où elle sert, de façon répétable, traçable et vérifiable.
- **Data Science** — Comprendre un jeu de données et en tirer un modèle qui répond à une question — explorer, tester, mesurer, expliquer.
- **DataFrames** — Charger, filtrer, joindre et agréger de la donnée tabulaire en mémoire — le geste le plus fréquent de tout le domaine.
- **Design & diagrammes** — Dessiner — une interface qu'on prototype, ou un système qu'on explique.
- **DevOps** — Déployer et faire tourner ce qui a été fabriqué — packager en image, et l'exécuter à chaque commit.
- **Diagrammes** — Expliquer un système par un dessin — à la main sur un canevas, ou en texte versionnable à côté du code.
- **Documentation technique** — Documenter un projet logiciel dans son dépôt — quoi écrire, et avec quel générateur fabriquer et publier le site.
- **Documents** — Manipuler des documents comme des documents — un PDF qu'on découpe, une page web qu'on rapatrie en Markdown.
- **Données industrielles** — Amener la donnée de l'atelier jusqu'au système d'information par les protocoles industriels — brokers MQTT, piles OPC UA, outils de flux — et sécuriser le chemin.
- **Détection d'anomalies** — Repérer ce qui s'écarte du normal — points, motifs, images — et décider à partir de quel écart on alerte.
- **Embeddings & encodeurs** — Produire des vecteurs à partir de texte — choisir le modèle, puis l'outil qui le calcule ou le sert, sans dépendre d'une API externe.
- **Fiabilité des données** — Savoir à quoi se fier dans une donnée — la rejouer sans doublon, la raffiner par couches, la contractualiser, la vérifier, la figer.
- **Fine-tuning** — Modifier les poids d'un modèle plutôt que son prompt — apprentissage supervisé, alignement sur des préférences, renforcement.
- **Forges & CI-CD** — Héberger le code et exécuter ce qui le construit, le teste et le livre — la forge, le serveur de CI, et le déploiement depuis Git.
- **Formats de fichiers et de tables** — Comment la donnée est rangée sur disque ou sur stockage objet — le format de fichier qui décide de la vitesse de lecture, le format de table posé par-dessus qui apporte transactions et time travel.
- **Gestion de projet** — Conduire un projet de développement, avec ou sans agent — cycle de vie, spécification, backlog, décisions, contexte, revue, versions, mesure.
- **Infrastructure & Ops** — Axe métier **Infrastructure & Ops** (`infra-ops`) — explorer par sous-domaine, puis descendre via le graphe local.
- **Ingestion de données** — Amener la donnée d'une source — base, API, fichier, journal — jusqu'à sa destination, sans la remodeler, et savoir la recharger sans tout relire.
- **Interfaces & apps data** — Donner une interface à un modèle ou à un jeu de données en quelques dizaines de lignes de Python, sans écrire de front.
- **Interprétabilité** — Rendre compte d'une prédiction — ce qui l'a causée pour le métier, et ce qui se passe à l'intérieur du réseau pour le chercheur.
- **LLM & IA générative** — Construire avec des modèles de langage — les faire tourner, les brancher sur de la donnée, leur donner des outils, et mesurer ce qu'ils valent.
- **Machine Learning** — Apprendre une fonction à partir de données — la cadrer, l'entraîner, mesurer ce qu'elle vaut, puis la tenir en production.
- **Maintenance prédictive** — Estimer l'état de santé d'une machine et décider quand intervenir — surveillance, indicateurs, diagnostic de défauts, durée de vie résiduelle, coût.
- **Mathématiques** — Les quatre socles mathématiques sur lesquels le ML repose — algèbre linéaire, optimisation, théorie de l'information, théorie de l'apprentissage.
- **Messagerie** — Transporter des événements et des tâches entre services sans les interpréter — brokers en journal ou en file, file de tâches Python par-dessus — et savoir ce que chacun garantit à la livraison.
- **ML Engineering** — Faire tenir un entraînement à l'échelle — données, mémoire, temps de calcul — et le rendre reproductible.
- **MLOps** — Mettre un modèle en production et savoir, ensuite, s'il marche encore.
- **Modèles de langage** — Ce qu'est un modèle de langage avant toute application — ce qu'il lit, ce qu'il produit, ce que sa taille achète.
- **Monitoring de modèles** — Savoir qu'un modèle déployé se dégrade avant que ses utilisateurs ne le disent — dérive, performance sans étiquettes, tests avant mise en production.
- **Médias** — Produire, consommer et donner à lire des médias — de la dictée vocale au montage vidéo, jusqu'à la vidéo qu'un agent regarde.
- **Mémoire des agents** — Garder ce qu'un agent a appris d'une session à l'autre — faits, graphe daté, contexte comprimé — sans envoyer les données chez un tiers.
- **Méthodes causales** — Passer de « ces deux choses varient ensemble » à « celle-ci fait varier celle-là » — estimer un effet sans randomisation simple, par individu, ou retrouver le graphe qui le porte.
- **NLP** — Les bibliothèques dont l'entrée est du texte sans génération — découper, étiqueter, classer, extraire, retrouver.
- **Non supervisé** — Chercher une structure sans cible — regrouper, réduire — sans plus rien qui dise qu'on a raison.
- **Notebooks** — Exécuter du code par cellules, avec le résultat à côté — et le faire sans sacrifier le diff, la revue et le versionnage.
- **Observabilité** — Savoir ce qu'un système fait en production — métriques, logs et traces, puis un endroit unique pour les regarder.
- **Observabilité des LLM** — Voir ce qu'une application LLM fait en production — traces, coût, latence, qualité sur le trafic réel.
- **Ontologies et RDF** — Décrire des choses et leurs relations avec un sens partagé — ontologie, triplets RDF, SPARQL, OWL, SHACL, données liées — et tout ce qui s'y rattache, regroupé pour ne pas se perdre.
- **Optimisation** — Minimiser une fonction — le mécanisme qui fait apprendre un modèle, les garanties qu'on a ou non, et la branche discrète qu'on délègue à un solveur.
- **Orchestration** — Faire tourner des traitements dans le bon ordre, à l'heure, et savoir quoi rejouer quand l'un d'eux échoue.
- **Outils de développement** — Fabriquer du logiciel — écrire, valider, tester, configurer, packager — par opposition au déployer, qui est du DevOps.
- **Parsing** — Extraire du contenu structuré depuis des documents — PDF, Office, scans — pour le rendre lisible par une machine.
- **Passerelles** — Une seule API devant plusieurs fournisseurs — router, replier, plafonner, et ne pas rappeler ce qu'on a déjà demandé.
- **Patterns** — Des combinaisons de briques déjà éprouvées — ce qui marche ensemble, et pourquoi ces briques-là.
- **Plateformes data & IA** — Les suites qui couvrent tout le cycle sous une console unique — et la question qu'elles posent toutes : sur quel matériel, et à quel prix de sortie.
- **Probabilités** — Ce qui rend l'inférence possible — les théorèmes qui disent qu'un échantillon converge, et les processus qui modélisent le hasard dans le temps.
- **Qualité du code** — Contrôler du code Python sans l'exécuter, ou avant qu'il n'entre dans l'historique — style, types, hooks — par opposition au tester, qui exécute le code.
- **RAG & retrieval** — Ancrer une réponse sur des documents récupérés à la volée — et rattraper le retrieval quand la version naïve plafonne.
- **Recherche** — Indexer des documents pour la recherche plein texte, lexicale ou hybride, avec un classement par pertinence.
- **Recherche d'hyperparamètres** — Régler un modèle en connaissant le coût d'un essai — grille, hasard, substitut bayésien, arrêt précoce, et les bibliothèques qui les exécutent.
- **Recherche opérationnelle** — Décider combien commander et quand, puis planifier, ordonnancer et tourner — du vendeur de journaux au plan agrégé, au MRP, à l'atelier, aux plannings de personnel et aux tournées de véhicules.
- **Relationnel** — Tables à schéma fixe, SQL et transactions ACID — le défaut solide de la majorité des applications.
- **Reverse proxies** — Exposer des services derrière un nom, un certificat et une répartition de charge — le proxy qui reçoit le monde, et l'autorité qui signe ce qu'il présente.
- **Rules** — Les contraintes qui tiennent quelle que soit la stack — outillage, structure, qualité, tests, git, conteneurs, documentation, secrets, travail avec un agent.
- **Runtimes** — Faire tourner un modèle de langage — sur un poste, sur un GPU, ou derrière une API à haut débit.
- **Réseau** — Voir ce qui circule sur un lien, et faire circuler un fichier d'une machine à l'autre.
- **Scraping** — Extraire de la donnée depuis des pages web — et tenir face à ce que le site oppose.
- **Serving** — Exposer un modèle déjà entraîné derrière une API — et tenir la latence, le débit et les versions.
- **Signal & audio** — Analyser un signal échantillonné — le décomposer en fréquences, le filtrer, en tirer des descripteurs.
- **Socle** — Cadrer le problème avant de choisir l'algorithme, puis la boîte classique qui le résout — celle qui ne suppose rien de la nature des données.
- **Sortie typée** — Obtenir du modèle un objet conforme à un schéma plutôt que du texte à parser.
- **Statistiques & inférence** — Généraliser d'un échantillon à une population, et mesurer ce que cette généralisation vaut — tests, estimation, inférence causale.
- **Stockage** — Ranger des fichiers en masse et les servir par le réseau — le sol sur lequel reposent les lakehouses et les artefacts de modèle.
- **Suivi d'expériences** — Enregistrer ce qui a produit quel modèle — paramètres, métriques, données, artefacts — pour pouvoir le comparer et le refaire.
- **Systèmes IA** — La surface d'attaque d'un système qui embarque un modèle, et les défenses qui tiennent.
- **Sécurité** — Prouver qui appelle, garder les secrets hors du code, savoir ce que contient et ce qu'expose ce qu'on livre, voir ce qu'un système montre de lui-même vu de l'extérieur, et tenir un modèle qui obéit à ce qu'on lui donne à lire.
- **Séries temporelles** — Les bibliothèques dont l'entrée est indexée par le temps — prévoir, détecter une rupture, et valider sans tricher avec le futur.
- **Tabulaire** — Des lignes, des colonnes, une cible — les arbres et leurs ensembles, et le travail sur les variables qui décide de leur score.
- **Tests & estimation** — Ce qu'un échantillon déjà collecté permet de conclure — une décision binaire, une fourchette, ou un paramètre estimé.
- **Text-to-SQL** — Traduire une question en langage naturel en SQL exécutable — le point dur est le SQL sémantiquement juste, pas le SQL valide.
- **Théorie de l'apprentissage** — Pourquoi la généralisation est possible et de quoi elle dépend — les bornes qui relient erreur d'entraînement, capacité du modèle et taille d'échantillon.
- **Théorie de l'information** — Mesurer l'incertitude d'une loi et l'écart entre deux lois — d'où viennent la perte de la classification et la plupart des critères de comparaison de distributions.
- **Traitement** — Décomposer un signal échantillonné en fréquences et le filtrer — les transformées, ce qu'elles coûtent, et les deux boîtes à outils qui les implémentent.
- **Vectoriel** — Stocker des embeddings et retrouver les plus proches voisins par recherche approchée (ANN).
- **Vision** — Ce qu'on fait d'une image ou d'une vidéo — détecter, segmenter, suivre, estimer une pose, lire du texte — les backbones qui le permettent et les bibliothèques qui l'implémentent.
- **Visualisation** — Rendre une donnée regardable — du graphique jetable d'exploration à la figure publiée.
- **Web & API** — Exposer un service par HTTP et rendre des pages — le socle par lequel un modèle ou un pipeline devient utilisable.
- **Évaluation** — Mesurer ce que vaut une application LLM sur un jeu de tests — avant la production, et de façon rejouable.
- **Évaluation de modèles** — Obtenir un chiffre honnête, puis choisir celui qui décrit vraiment le coût des erreurs — le protocole avant la métrique.
