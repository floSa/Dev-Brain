---
role: brique
nom: Opik
alias: [opik, Comet Opik, comet-ml/opik]
pitch: "Plateforme d'observabilité et d'évaluation d'applications LLM (Apache-2.0, Comet) — traces d'agents, jeux de questions, comparaison d'expériences, juges, registre de prompts et optimisation automatique, serveur compris ; auto-hébergée sans gestion des utilisateurs, celle-ci restant au cloud et à l'offre entreprise."
categorie: llm/observabilite
famille: plateforme
domaines: [ai-eng, mlops]
licence_type: open-source
hosted: [self, managed]
scaling: distributed
maturite: production
langage: Java
alternatives: ["[[Langfuse]]", "[[Phoenix Arize]]", "[[LangSmith]]", "[[MLflow]]"]
complements: []
tags: [llm, llm-observability, tracing, llm-eval]
url_docs: https://www.comet.com/docs/opik/
url_repo: https://github.com/comet-ml/opik
---

# Opik

<!-- AUTO:BANDEAU:START -->
> Plateforme d'observabilité et d'évaluation d'applications LLM (Apache-2.0, Comet) — traces d'agents, jeux de questions, comparaison d'expériences, juges, registre de prompts et optimisation automatique, serveur compris ; auto-hébergée sans gestion des utilisateurs, celle-ci restant au cloud et à l'offre entreprise.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Plateforme Java | open-source | self-hébergé ou managé · distribué | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Plateforme de Comet qui suit une application LLM du premier essai à la production : **traces**
imbriquées (décorateur `@track` ou intégrations), **jeux de questions** et **expériences** à
comparer, métriques par [[LLM-as-judge]], registre de prompts, bac à sable, règles de notation en
ligne et optimiseur de prompts. Particularité de licence : tout le dépôt, serveur compris, est sous
Apache-2.0, sans dossier entreprise. La limite est ailleurs : la version auto-hébergée est livrée
**sans gestion des utilisateurs**.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Une licence libre sur tout le code, serveur et évaluation compris, sans module commercial à trier | Plusieurs équipes à cloisonner sur site : la documentation annonce l'auto-hébergement « sans gestion des utilisateurs » ; à placer derrière un proxy qui authentifie |
| Relier traces, jeux de questions et expériences au même endroit, avec une intégration pytest | Compter sur ses garde-fous sur site : données personnelles, thèmes et injection sont réservés au plan entreprise du cloud ; ailleurs ces contrôles échouent, seule la règle par modèle juge tourne dans le SDK |
| Optimiser des prompts automatiquement à partir des mêmes jeux de questions | Une petite machine : ClickHouse, ZooKeeper, MySQL, Redis et MinIO à faire tourner |

## Mise en œuvre

- Installation — `./opik.sh` (Docker Compose) pour essayer ; chart Helm sur Kubernetes pour la production, seule voie recommandée
- Point d'entrée — SDK Python et TypeScript (`@track`), interface web sur le port 5173, API REST, serveur MCP
- Prérequis — Docker ou Kubernetes ; `opik configure --use_local` pour viser son serveur et non le cloud ; statistiques d'usage actives par défaut, `OPIK_USAGE_REPORT_ENABLED=false` pour couper
- Exécution — auto-hébergé ou cloud Comet ; services sans état et ClickHouse, extensible horizontalement
- Coût — gratuit en auto-hébergement, Apache-2.0 ; cloud managé et offre entreprise vendus à part par Comet

## Écosystème

### Alternatives

- [[Langfuse]] — Plateforme open-core d'ingénierie LLM (cœur MIT + dossiers ee/) — traçage, gestion de prompts, évals (LLM-as-judge) et datasets dans un workflow unifié ; auto-hébergeable ou Langfuse Cloud, intègre OpenTelemetry. — communauté plus large et connexion unique incluse en auto-hébergement ; quelques modules sous licence commerciale.
- [[Phoenix Arize]] — Plateforme source-available d'observabilité et d'éval LLM d'Arize (Elastic License 2.0) — traçage bâti sur OpenTelemetry/OpenInference, évals par LLM, datasets et expérimentations ; auto-hébergeable (un conteneur) ou cloud, version gratuite de la plateforme Arize AX. — un seul conteneur, mais Elastic License 2.0.
- [[LangSmith]] — Plateforme propriétaire d'observabilité et d'éval LLM de LangChain — traçage, dashboards, évaluations et déploiement d'agents, framework-agnostique au-delà de LangChain ; cloud managé, self-host réservé à l'offre entreprise. — l'auto-hébergement y demande l'offre entreprise.
- [[MLflow]] — Plateforme open-source de cycle de vie ML et LLM (Apache-2.0, Linux Foundation) — suivi d'expériences, registre de modèles et déploiement ; pour les applications LLM, traces, registre de prompts, juges, jeux de questions et passerelle avec budgets ; agnostique au framework et au cloud. — aussi Apache-2.0, plus simple à héberger, et couvre l'apprentissage classique.

## Ressources

- Documentation — https://www.comet.com/docs/opik/
- Dépôt — https://github.com/comet-ml/opik — relevé le 2026-12-28 : v2.5.17 (2026-12-28), 23 738 étoiles, fichier `LICENSE` lu
- Documentation — auto-hébergement et ses limites : https://www.comet.com/docs/opik/self-host/overview
- Documentation — disponibilité des garde-fous : https://www.comet.com/docs/opik/guardrails/overview

## Voir aussi

- [[LLM observability]] — la notion du dossier
- [[Comet]] — la plateforme propriétaire du même éditeur, pour le suivi d'expériences classique
- [[Optimisation automatique de prompts]] — ce que fait son optimiseur
- [[Comparatif - Observabilité LLM]] — ce qui départage les plateformes du dossier
