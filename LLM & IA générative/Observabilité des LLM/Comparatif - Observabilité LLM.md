---
role: comparatif
nom: Comparatif - Observabilité LLM
categorie: llm/observabilite
tags: [llm-observability, tracing]
---

# Comparatif - Observabilité LLM

> On tranche sur : comment la trace est captée — proxy sur le chemin critique ou SDK OpenTelemetry —, et sur la licence, qui décide de l'auto-hébergement. Deux sont libres en entier ([[MLflow]], [[Opik]], Apache-2.0), une l'est au cœur ([[Langfuse]], MIT plus des dossiers `ee/`), une se lit sans être libre ([[Phoenix Arize]], Elastic License 2.0), une est propriétaire ([[LangSmith]]).

![[Comparatif - Observabilité LLM.base]]

## Ce qui départage

- [[Langfuse]] — le workflow le plus **abouti** autour des jeux de questions : un cas créé depuis une trace, rejoué en expérience, comparé cas par cas, bloquant en CI. Deux réserves : c'est de l'**open-core** — cœur MIT, mais rôles par projet, rétention et journaux d'audit sont dans `ee/`, sous clé payante — et le self-host veut ClickHouse, Postgres, Redis et un stockage S3 (six conteneurs, environ 2,2 Go de mémoire au repos ; banc local, décembre 2026).
- [[Opik]] — **tout le code** sous Apache-2.0, serveur compris, avec optimiseur de prompts. La limite est l'exploitation : auto-hébergé, il n'a **pas de gestion des utilisateurs**, ses principaux garde-fous sont réservés au cloud entreprise, et la pile est la plus lourde du lot.
- [[MLflow]] — le choix **le plus simple à héberger** (environ 0,9 Go au repos avec sa base ; banc local, décembre 2026), et le seul à couvrir aussi l'apprentissage classique : traces, prompts, juges, jeux de questions, plus une passerelle dont les budgets savent **refuser** une requête, une fois le modèle doté d'un prix. Authentification à activer soi-même.
- [[Phoenix Arize]] — bâti **nativement sur OpenTelemetry / OpenInference** : l'instrumentation est portable et ne couple à aucun éditeur de framework, et le self-host tient en un conteneur. Sa licence **Elastic 2.0 est *source-available*, pas OSI** : usage interne permis, service hébergé pour des tiers interdit — c'est le point qui bloque en procurement, pas une fonction manquante.
- [[LangSmith]] — le produit **propriétaire** de LangChain Inc. : l'intégration la plus serrée avec LangChain/LangGraph, éval continue et déploiement d'agents inclus. Le self-host est **réservé à l'offre entreprise** ; une petite équipe reste sur le SaaS.
- [[Helicone]] — le seul en **mode proxy** : on change l'URL de base et on obtient logs, coûts, cache et rate-limiting sans instrumenter le code — au prix d'un intermédiaire sur le chemin critique des appels. Racheté par Mintlify le 3 mars 2026 et passé en **maintenance mode** : plus de roadmap, à écarter pour un projet à horizon long.

### Cités sans fiche

- **Agenta** — MIT hors dossiers `ee/` et `web/website/`. Se présente désormais comme un espace de construction d'agents et d'automatisations plutôt que comme un banc de comparaison de prompts.
- **TensorZero** — passerelle, observabilité et expériences (Apache-2.0) : **dépôt archivé**, dernier envoi de code en juin 2026. À ne plus choisir.

État relevé le 2026-12-28 dans les dépôts et leurs fichiers de licence.

## Voir aussi

- [[Choisir le plus petit modèle qui suffit]] — où le suivi se place dans le choix d'un modèle
- [[Comparatif - Évaluation LLM]] — noter sur un jeu figé, avant la production
- [[Comparatifs]] — le hub qui réunit tous les comparatifs du brain, groupés par domaine.
