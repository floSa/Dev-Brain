---
role: brique
nom: gepa
alias: [GEPA, gepa-ai/gepa, Genetic-Pareto, reflective prompt evolution]
pitch: "Bibliothèque Python d'optimisation de prompts par réflexion (MIT, UC Berkeley) — un LLM relit les traces d'exécution, diagnostique les échecs en langage naturel et réécrit le prompt, en gardant un front de Pareto de candidats ; vise 100 à 500 évaluations là où l'apprentissage par renforcement en demande des milliers, et optimise aussi du code ou des configurations ; v0.1.x, intégrée à DSPy."
categorie: llm/socle
famille: paquet
licence_type: open-source
maturite: beta
langage: Python
alternatives: []
complements: ["[[DSPy]]"]
tags: [prompt-optimization, llm]
url_docs: https://gepa-ai.github.io/gepa/
url_repo: https://github.com/gepa-ai/gepa
---

# gepa

<!-- AUTO:BANDEAU:START -->
> Bibliothèque Python d'optimisation de prompts par réflexion (MIT, UC Berkeley) — un LLM relit les traces d'exécution, diagnostique les échecs en langage naturel et réécrit le prompt, en gardant un front de Pareto de candidats ; vise 100 à 500 évaluations là où l'apprentissage par renforcement en demande des milliers, et optimise aussi du code ou des configurations ; v0.1.x, intégrée à DSPy.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Librairie Python | open-source | en bibliothèque, rien à héberger | beta | à jour · 2026-07-15 |
<!-- AUTO:BANDEAU:END -->

## Définition

Bibliothèque Python qui **améliore automatiquement un texte que l'on donne à un LLM** : prompt système, consignes d'un agent, description d'outil, voire un morceau de code. On fournit un texte de départ, un jeu d'exemples et une **métrique** ; elle lance le système, **lit les traces** (raisonnement, appels d'outils, erreurs), demande à un modèle de réflexion de **dire en langage naturel ce qui a échoué**, puis réécrit le texte. Elle garde plusieurs candidats qui réussissent sur des exemples différents (un front de Pareto), au lieu de tout recentrer sur le meilleur score moyen.

GEPA vient de l'université de Californie à Berkeley (premier auteur Lakshya A. Agrawal, avec des équipes de Stanford, du MIT et de Databricks) ; ce n'est **pas** un projet de Google. Article : arXiv 2507.19457, retenu en présentation orale à ICLR 2026. La méthode et ses voisines sont dans la notion [[Optimisation automatique de prompts]].

**Relevé le 2026-12-20.** Licence MIT, lue dans le fichier `LICENSE` ; version 0.1.4 du 2026-07-15 (PyPI), Python 3.10 à 3.14 ; dépôt créé le 2025-08-05, environ 7 900 étoiles. Les chiffres de performance ci-dessous sont ceux du **projet et de son article**, pas des mesures du brain : l'article annonce, sur six tâches, un gain moyen de 6 points sur GRPO avec jusqu'à 35 fois moins d'évaluations, et plus de 10 points sur MIPROv2 ; le README ajoute un cas de production à 90 fois moins cher chez Databricks. Un résultat sur une tâche donnée ne se transpose pas : mesurer sur ses propres données.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Un pipeline LLM a une **métrique mesurable** et quelques dizaines d'exemples, et le prompt écrit à la main plafonne | Aucune **métrique** fiable : l'optimiseur améliore ce qu'on mesure, rien d'autre ([[promptfoo]] ou une évaluation d'abord) |
| Les évaluations coûtent cher (modèle payant ou lent) : peu d'appels d'évaluation est l'argument de la méthode | Le programme est déjà écrit avec DSPy et un optimiseur du framework suffit → utiliser `dspy.GEPA` dans [[DSPy]], sans ajouter la bibliothèque à la main |
| Optimiser aussi des **descriptions d'outils**, du code ou une configuration (`optimize_anything`) | Un projet **à la v0.1** n'est pas acceptable en production sans épinglage et relecture du résultat |
| Un retour **textuel** est disponible (message d'erreur, correction) : la réflexion s'en nourrit | Les poids du modèle doivent changer : c'est du fine-tuning, pas de l'optimisation de prompt |

## Mise en œuvre

- Installation — `pip install gepa` ; des extras par intégration (`gepa[langchain]`, `gepa[confidence]`)
- Point d'entrée — `gepa.optimize(seed_candidate, trainset, valset, task_lm, max_metric_calls, reflection_lm)` ; des adaptateurs prêts pour les prompts mono-tour, les programmes DSPy, le RAG, les outils MCP, LangChain ; l'interface `GEPAAdapter` pour tout autre système
- Prérequis — deux modèles : un `task_lm` qui exécute la tâche et un `reflection_lm` qui analyse les échecs ; le README les nomme au style LiteLLM (`openai/gpt-4.1-mini`, `openai/gpt-5`) et ne montre pas de modèle local : à vérifier avant de l'imposer sur un site isolé
- Exécution — en local, dans le processus Python ; le budget se fixe en nombre d'appels à la métrique (`max_metric_calls`)
- Coût — gratuit ; les appels aux deux modèles se paient (ou se calculent en local)

## Limites à connaître

- **Jeune** : v0.1.x, API susceptible de bouger. Épingler la version.
- **Sur-apprentissage possible** : un prompt optimisé sur un petit jeu d'exemples peut échouer ailleurs ; garder un jeu de validation (`valset`) séparé et un jeu de test jamais vu de l'optimiseur.
- **Le prompt gagnant peut devenir long et opaque** ; le relire avant de le déployer, comme du code.
- **Dans DSPy**, un cas connu : des prédicteurs qui partagent la même signature (suivi dans le dépôt de DSPy) ; lire les limites de `dspy.GEPA` avant de l'adopter.

## Écosystème

### Alternatives

- *Aucune alternative n'a de fiche : les optimiseurs voisins (MIPROv2, SIMBA, BootstrapFewShot) vivent dans [[DSPy]], TextGrad et OPRO sont des articles de recherche. La notion [[Optimisation automatique de prompts]] les compare.*

### Compléments

- [[DSPy]] — Framework de Stanford pour programmer — non prompter — les LLM : modules déclaratifs à signatures typées qu'un optimiseur compile en prompts (ou fine-tune) jusqu'à convergence des métriques. — GEPA y existe comme optimiseur (`dspy.GEPA`) ; la bibliothèque autonome sert hors DSPy ou avec son adaptateur de programme complet.

## Ressources

- Documentation — https://gepa-ai.github.io/gepa/
- Dépôt — https://github.com/gepa-ai/gepa
- Article — https://arxiv.org/abs/2507.19457

## Voir aussi

- [[Optimisation automatique de prompts]] — la notion : ce que font GEPA, MIPROv2, TextGrad et OPRO
- [[Prompt engineering]] — écrire un prompt à la main, ce que l'optimiseur automatise
- [[Langfuse]] — suivre les versions de prompt et leurs mesures
- [[LLM & IA générative]] — le hub du dossier
