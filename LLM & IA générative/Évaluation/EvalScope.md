---
role: brique
nom: EvalScope
alias: [evalscope, ModelScope EvalScope]
pitch: "Framework d'évaluation et de test de charge de modèles (Apache-2.0, ModelScope / Alibaba) — bancs publics, questions maison notées par règle ou par un modèle juge, duels de modèles (arène), et montée en charge jusqu'à la limite de latence fixée ; rapports dans une interface web."
categorie: llm/eval
famille: cli
domaines: [ai-eng, mlops]
licence_type: open-source
maturite: production
langage: Python
alternatives: ["[[lm-evaluation-harness]]", "[[Inspect AI]]", "[[GuideLLM]]", "[[AIPerf]]"]
complements: []
tags: [llm, llm-eval, llm-as-judge, benchmark, hardware-sizing]
url_docs: https://evalscope.readthedocs.io/en/latest/
url_repo: https://github.com/modelscope/evalscope
---

# EvalScope

<!-- AUTO:BANDEAU:START -->
> Framework d'évaluation et de test de charge de modèles (Apache-2.0, ModelScope / Alibaba) — bancs publics, questions maison notées par règle ou par un modèle juge, duels de modèles (arène), et montée en charge jusqu'à la limite de latence fixée ; rapports dans une interface web.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI Python | open-source | en ligne de commande, rien à héberger | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Framework du projet ModelScope qui réunit deux mesures d'ordinaire séparées : la **qualité** des
réponses et la **charge** qu'un serveur supporte. Côté qualité : des bancs publics (MMLU, GPQA,
HumanEval…), des jeux maison en choix multiple, question-réponse ou appel de fonction, un modèle
juge ([[LLM-as-judge]]) et une **arène** où chaque candidat affronte un modèle de référence.
Côté charge : `evalscope perf` mesure le délai du premier token (TTFT), le temps par token et le
débit, et `--sla-auto-tune` cherche seul la plus haute concurrence qui respecte une limite.

**Essayé** (1.16.0, banc local, décembre 2026) : 240 verdicts connus sur 240 retrouvés avec un
correcteur en code. La recherche automatique de limite fonctionne, et son résultat dépend
entièrement de l'objectif écrit. Leçon principale : **le modèle seul (réponses de 200 jetons)
tenait au moins 8 demandes simultanées, l'application entière 1 à 4** selon le modèle (20 questions par palier, 95 % des
réponses en 30 s, une seule machine). Aucun envoi vers [[MLflow]] : un script d'une centaine de
lignes.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Mesurer la qualité puis la charge d'un même modèle servi, avec un seul outil | Noter une **application** entière derrière sa propre route web : la cible attendue est un modèle (API compatible OpenAI, Anthropic, poids locaux) ; tout autre format demande une passerelle ou un adaptateur `ModelAPI` |
| Répondre à « combien de requêtes simultanées sous 2 s au p99 ? » sans écrire la boucle de recherche | Bloquer une régression par des assertions dans la suite pytest du projet : ce n'est pas sa forme |
| Comparer des modèles deux à deux sur des questions sans réponse unique (arène, taux de victoire, Elo) | Suivre le trafic réel en production → [[Comparatif - Observabilité LLM]] |
| Évaluer aussi des agents, des embeddings, des rerankers ou des modèles d'image | Installation légère : 888 Mo avec charge et page web, plus de 3 Go à télécharger en plus pour noter une recherche de documents |

## Mise en œuvre

- Installation — `uv add evalscope` ; extras `evalscope[perf]` (charge) et `evalscope[service]` (interface web et API REST)
- Point d'entrée — `evalscope eval`, `evalscope perf`, `evalscope service`, ou `run_task` en Python
- Prérequis — Python 3.11 ou 3.12 (au-delà, `editdistance` demande un compilateur C++) ; un modèle servi ou des poids locaux ; un modèle juge pour les réponses libres. Les jeux de données viennent par défaut de ModelScope (`--dataset-hub huggingface` pour changer). `evalscope service` écoute par défaut sur `0.0.0.0:9000` : le restreindre par `--host 127.0.0.1`. La recherche automatique multiplie les requêtes (trois passes par palier par défaut) : borner `--sla-upper-bound`
- Exécution — en local ; le client de charge se lance de préférence hors de la machine mesurée
- Coût — gratuit, Apache-2.0 ; tokens du modèle juge s'il est distant

## Écosystème

### Alternatives

- [[lm-evaluation-harness]] — Banc d'essai académique de modèles de langage (MIT, EleutherAI) — plus de 60 examens publics et leurs centaines de variantes, lancés à l'identique sur des poids locaux, vLLM, SGLang, llama.cpp ou une API ; le moteur de l'Open LLM Leaderboard de Hugging Face. — le banc académique de référence, sans test de charge.
- [[Inspect AI]] — Framework d'évaluation de LLM et d'agents (MIT, UK AI Security Institute et Meridian Labs) — des tâches composées d'un dataset, d'un solver et d'un scorer (texte ou noté par un modèle), 200+ évaluations prêtes à lancer, sandbox pour le code non fiable, visualiseur web et extension VS Code. — plus à l'aise pour écrire ses propres tâches d'agents en bac à sable.
- [[GuideLLM]] — Outil de test de charge de serveurs LLM (Apache-2.0, projet vLLM) — simule des utilisateurs contre une API compatible OpenAI, monte la charge par paliers, s'arrête à la saturation et rend TTFT, délai entre tokens et débit en JSON, CSV ou HTML. — la charge seule, sans la qualité.
- [[AIPerf]] — Outil de mesure de performance de serveurs d'IA générative (Apache-2.0, NVIDIA), successeur de GenAI-Perf — trafic à débit ou concurrence fixés, traces réelles rejouées, recherche automatique de la charge maximale sous contrainte de latence, télémétrie GPU et export MLflow ou OpenTelemetry. — la charge seule, plus fine sur les profils de trafic.

## Ressources

- Documentation — https://evalscope.readthedocs.io/en/latest/
- Dépôt — https://github.com/modelscope/evalscope — relevé le 2026-12-28 : v1.16.0 (2026-12-15), 3 871 étoiles ; le paquet se déclare encore « Beta » dans ses métadonnées
- Documentation — recherche automatique de la limite : https://evalscope.readthedocs.io/en/latest/user_guides/stress_test/sla_auto_tune.html
- Documentation — mode arène : https://evalscope.readthedocs.io/en/latest/user_guides/arena.html

## Voir aussi

- [[Choisir le plus petit modèle qui suffit]] — la démarche où il couvre deux étapes, qualité et charge
- [[LLM benchmarks]] — ce que valent les bancs publics qu'il lance
- [[Mesurer une latence]] — lire un TTFT et un p99 sans se tromper
- [[Comparatif - Évaluation LLM]] — ce qui départage les outils de qualité
- [[Comparatif - Dimensionnement et charge LLM]] — ce qui départage les outils de taille et de charge

## Retours

- 2026-12-28 — essai incomplet affiché « Completed » avec un bon score, les questions sans réponse étant retirées du calcul : lire « Samples » ou `execution_summary`. (banc local, décembre 2026)
- 2026-12-28 — avis du juge illisible (JSON entouré de balises) remplacé sans arrêt par BLEU et ROUGE : imposer `response_format`, puis vérifier `judge_summary`. (banc local, décembre 2026)
- 2026-12-28 — sans réglage, les réponses à juger visent un service en ligne et la consigne de `general_qa` est en chinois : toujours fixer le modèle et l'adresse du juge, et écrire `prompt_template`. (banc local, décembre 2026)
- 2026-12-28 — « not reached its performance bottleneck » alors que l'attente a presque doublé, le conseil ne regardant que le débit : décider sur les 95 % et son propre objectif. (banc local, décembre 2026)
