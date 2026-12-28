---
role: brique
nom: MLflow
alias: [mlflow]
pitch: "Plateforme open-source de cycle de vie ML et LLM (Apache-2.0, Linux Foundation) — suivi d'expériences, registre de modèles et déploiement ; pour les applications LLM, traces, registre de prompts, juges, jeux de questions et passerelle avec budgets ; agnostique au framework et au cloud."
categorie: ml/tracking
famille: plateforme
licence_type: open-source
hosted: [self, managed]
maturite: production
langage: Python
scaling: single-node
alternatives: ["[[Weights & Biases]]", "[[Comet]]", "[[ClearML]]", "[[Aim]]", "[[TensorBoard]]", "[[Langfuse]]", "[[Opik]]"]
complements: ["[[Evidently]]", "[[Databricks]]", "[[lakeFS]]", "[[DVC]]"]
tags: [experiment-tracking, model-registry, llm-observability, tracing, llm-eval]
url_docs: https://mlflow.org/docs/latest/
url_repo: https://github.com/mlflow/mlflow
---

# MLflow

<!-- AUTO:BANDEAU:START -->
> Plateforme open-source de cycle de vie ML et LLM (Apache-2.0, Linux Foundation) — suivi d'expériences, registre de modèles et déploiement ; pour les applications LLM, traces, registre de prompts, juges, jeux de questions et passerelle avec budgets ; agnostique au framework et au cloud.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Plateforme Python | open-source | self-hébergé ou managé · mono-nœud | production | à jour · 2026-12-23 |
<!-- AUTO:BANDEAU:END -->

## Définition

Standard du cycle de vie ML hébergé par la Linux Foundation, en quatre briques modulaires :
*Tracking* journalise paramètres, métriques, artefacts et code de chaque exécution ; *Model
Registry* versionne les modèles et les promeut par **alias** et tags de version (les **stades** Staging / Production / Archived sont dépréciés depuis la 2.9.0) ; *Projects*
empaquette une exécution reproductible ; *Models* définit un format d'échange déployable sur
plusieurs cibles. L'ensemble est agnostique au framework comme au cloud, et l'*autologging*
capture l'essentiel sans instrumenter le code. C'est le seul du dossier à porter un registre
de modèles ouvert. Un second volet couvre les **applications LLM** (tableau plus bas).

**Essayé** (3.19.0, banc local, décembre 2026) : 240 verdicts connus sur 240 retrouvés avec un
correcteur en code, écart entre deux modèles testé par `compare_evaluations`. Avec la bonne
réponse, un juge local s'accorde sur 57 réponses sur 60 (`Correctness`) et 59 sur 60 (juge
maison) ; ses erreurs portent sur des arrondis. MLflow **n'a pas de bouton d'import** : les
résultats de [[promptfoo]], [[DeepEval]] et [[EvalScope]] y entrent par une vingtaine de lignes
chacun.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Tracking auto-hébergeable et gratuit, sans dépendance à un service tiers | Le serveur démarre **sans authentification** : activer l'extra `mlflow[auth]` (mot de passe, droits par ressource) ou le placer derrière un reverse-proxy ou un SSO |
| Registre de modèles ouvert, pour gérer alias, tags et promotions (les stades sont dépréciés depuis la 2.9.0, à ne pas adopter pour un nouveau registre) | Ancien stockage en fichiers `mlruns/` : jeux de questions et passerelle exigent un backend SQL (SQLite par défaut depuis la 3.7.0 ; `mlflow migrate-filestore` pour migrer) |
| Stack hétérogène : un seul format de modèle pour servir partout | L'autologging ne capture pas la même chose selon le framework : vérifier ce qui part réellement |
| Un seul serveur pour l'apprentissage classique **et** les applications LLM, sous une licence libre sans module payant | Mesurer la tenue en charge d'un modèle servi → [[Comparatif - Dimensionnement et charge LLM]] |
| Garder au même endroit l'historique de plusieurs outils d'évaluation | Un essai d'une heure entre deux consignes : il faut écrire du Python → [[promptfoo]] |
| Déjà sur Databricks : Managed MLflow intégré (auth, Unity Catalog), rien à opérer | Serveur de tracking mono-nœud : ce n'est pas une plateforme d'orchestration |

## Volet applications LLM

| Fonction | Ce qu'elle fait | À savoir |
|---|---|---|
| Traces | Capture les étapes d'une application, compatible [[OpenTelemetry]], plus de 60 intégrations en une ligne | Latence, tokens et coût par étape |
| Registre de prompts | Versions immuables, comparaison, alias pour promouvoir ou revenir en arrière | Même principe d'alias que les modèles |
| Juges | Juges fournis, règles en langage naturel, juges maison, fonctions Python ; [[Ragas]] et [[DeepEval]] branchables | Juge OpenAI par défaut hors Databricks : le désigner explicitement (Ollama possible par la passerelle) |
| Jeux de questions | Cas créés à la main ou depuis des traces, rejoués sur plusieurs prompts ou modèles ; tests pytest `@mlflow.test` | Backend SQL obligatoire ; test de significativité entre deux passes encore expérimental (3.18) |
| Passerelle | Un point d'accès pour plusieurs fournisseurs, dont Ollama : clés centralisées, repli, partage du trafic, garde-fous par juge | Intégrée au serveur, rien à installer de plus ; repli essayé, garde-fou avec `PIIDetection` en échec (erreur 500) |
| Budgets | Plafond en dollars par période : alerte par webhook, ou refus en HTTP 429 | La requête qui dépasse le plafond aboutit ; chaque processus compte à part, donc plusieurs *workers* peuvent dépasser le plafond ; un modèle local sans prix n'est pas borné |

## Mise en œuvre

- Installation — `uv add mlflow` ; en local, `uvx mlflow server` suffit, sur une base SQLite créée d'office
- Point d'entrée — API Python (`mlflow.log_*`, `autolog`), CLI et UI web ; serveur de tracking dès qu'on est plusieurs
- Prérequis — en équipe, une base SQL (Postgres) pour les métadonnées et un stockage d'artefacts (S3, [[MinIO]] — projet archivé, voir sa fiche ; [[SeaweedFS]], [[Garage]] ou [[Ceph]] comme alternatives)
- Exécution — serveur auto-hébergé (commande, Docker Compose avec PostgreSQL, chart Helm officiel), ou managé chez Databricks et d'autres clouds
- Coût — gratuit, Apache-2.0 ; Managed MLflow (Databricks) payant, intégré à la plateforme

## Écosystème

### Alternatives

- [[Weights & Biases]] — Plateforme SaaS de suivi d'expériences et de visualisation — dashboards riches, sweeps d'hyperparamètres, artefacts et registre de modèles ; référence en R&D deep learning.
- voisin : Neptune (service arrêté en mars 2026) — tracker d'expériences pour les entraînements longs, racheté par OpenAI.
- [[Comet]] — Plateforme SaaS de suivi d'expériences ML couplée à l'observabilité LLM (Opik, open-source) — du tracking classique au monitoring d'applications génératives.
- [[ClearML]] — Plateforme MLOps open-source tout-en-un — tracking automatique sans code, plus gestion de données, pipelines, orchestration d'agents et serving.
- [[Aim]] — Tracker d'expériences open-source léger et auto-hébergé — UI de comparaison rapide sur des centaines de milliers de runs, sans dépendance à un SaaS.
- [[TensorBoard]] — Boîte à outils de visualisation d'entraînement de TensorFlow — courbes de scalaires, histogrammes, graphe du modèle, images et projecteur d'embeddings depuis des event files locaux ; branché à PyTorch via torch.utils.tensorboard.
- [[Langfuse]] — Plateforme open-core d'ingénierie LLM (cœur MIT + dossiers ee/) — traçage, gestion de prompts, évals (LLM-as-judge) et datasets dans un workflow unifié ; auto-hébergeable ou Langfuse Cloud, intègre OpenTelemetry. — pour une application LLM seule : interface d'annotation et de prompts plus poussée, quatre services à opérer.
- [[Opik]] — Plateforme d'observabilité et d'évaluation d'applications LLM (Apache-2.0, Comet) — traces d'agents, jeux de questions, comparaison d'expériences, juges, registre de prompts et optimisation automatique, serveur compris ; auto-hébergée sans gestion des utilisateurs, celle-ci restant au cloud et à l'offre entreprise. — même usage LLM, sous la même licence, sans l'apprentissage classique.

### Compléments

- [[Evidently]] — Framework open-source d'évaluation et de monitoring ML/LLM en Python — 100+ métriques pour détecter la dérive de données, mesurer qualité et performance et générer rapports et tableaux de bord, de l'expérimentation à la production. — le versant dérive et qualité des données, en aval du run suivi
- [[Databricks]] — Plateforme lakehouse bâtie sur Spark et Delta Lake, managée sur AWS, Azure ou GCP : data engineering, SQL analytique et ML dans un même espace, gouvernés par Unity Catalog ; très technique, et sans auto-hébergement. — la plateforme dont il est né, et qui en propose une édition managée intégrée à l'authentification et au catalogue.
- [[lakeFS]] — Versionnage d'un dépôt d'objets à la manière de Git — branches, commits, merges atomiques, retour en arrière, hooks — au-dessus d'un stockage S3-compatible, sans copier les données ; serveur Go avec PostgreSQL, sous licence BSL 1.1 depuis la v1.87.0 (usage interne non modifié), édition libre limitée à un utilisateur. — intégration officielle de lakeFS : le run journalise un jeu de données dont la source est `s3://dépôt/<commit>/…`, avec une branche par expérience.
- [[DVC]] — Versionnage de données et de modèles en ligne de commande, posé sur Git : des pointeurs `.dvc` dans le dépôt, le contenu dans un cache adressé par le hash et des remotes (S3 compatible, SSH, NAS), plus des pipelines reproductibles par `dvc repro` ; Apache-2.0, projet racheté par lakeFS en novembre 2025. — aucune intégration native : l'identifiant du commit Git ou DVC se journalise comme paramètre du run, et un article d'AWS de 2026 en donne la recette.

## Ressources

- Documentation — https://mlflow.org/docs/latest/
- Documentation — dépréciation des stades de modèles, au profit des alias et des tags de version (depuis la 2.9.0) : https://mlflow.org/docs/latest/ml/model-registry/workflow/
- Dépôt — https://github.com/mlflow/mlflow — relevé le 2026-12-28 : v3.19.0 (2026-12-21), 30 686 étoiles
- Documentation — volet applications LLM : https://mlflow.org/docs/latest/genai/
- Dépôt — banc d'essai et tutoriel exécutables : https://github.com/floSa/MLflow-Test-Bench
- Documentation — budgets de la passerelle : https://mlflow.org/docs/latest/genai/governance/ai-gateway/budget-alerts-limits/

## Voir aussi

- [[Model registry & versioning]] — la notion du dossier qu'il implémente : alias, tags de version, lignage (les stades sont dépréciés depuis la 2.9.0)
- [[Déploiement de modèles]] — l'étape aval que son format de modèle sert
- [[Monitoring de modèle en production]] — ce qui prend le relais une fois le modèle servi
- [[PyTorch]] · [[Scikit-Learn]] · [[XGBoost]] · [[Optuna]] — les frameworks que son autologging reconnaît
- [[LLM observability]] — la notion derrière ses traces
- [[Choisir le plus petit modèle qui suffit]] — l'étape « suivi » de la démarche
- [[Comparatif - Observabilité LLM]] — ce qui le départage des plateformes LLM
- [[Comparatif - Suivi d'expériences ML]] — ce qui départage les briques du dossier

## Retours

- 2026-12-28 — budget dépassé mais un seul refus sur 24 appels, chaque processus ne relisant les budgets que toutes les 600 s : `MLFLOW_GATEWAY_BUDGET_REFRESH_INTERVAL=5`, et donner un prix au modèle local, sinon chaque appel compte pour zéro. (banc local, décembre 2026)
- 2026-12-28 — juge en ligne qui ne note rien : `MLFLOW_SERVER_ENABLE_JOB_EXECUTION=true` (le serveur passe de 640 Mio à 2 Gio), un juge branché sur la passerelle, et cinq minutes d'attente après la trace. (banc local, décembre 2026)
- 2026-12-28 — durée médiane, jetons moyens et moins bon de plusieurs passages absents du run : les calculer sur les traces puis `log_metrics`. (banc local, décembre 2026)
