---
role: brique
nom: lm-evaluation-harness
alias: [lm-eval, lm_eval, EleutherAI LM Evaluation Harness, Language Model Evaluation Harness]
pitch: "Banc d'essai académique de modèles de langage (MIT, EleutherAI) — plus de 60 examens publics et leurs centaines de variantes, lancés à l'identique sur des poids locaux, vLLM, SGLang, llama.cpp ou une API ; le moteur de l'Open LLM Leaderboard de Hugging Face."
categorie: llm/eval
famille: cli
domaines: [ai-eng, ml-eng]
licence_type: open-source
maturite: production
langage: Python
alternatives: ["[[EvalScope]]", "[[Inspect AI]]"]
complements: []
tags: [llm, llm-eval, benchmark, model-evaluation]
url_docs: https://github.com/EleutherAI/lm-evaluation-harness/tree/main/docs
url_repo: https://github.com/EleutherAI/lm-evaluation-harness
---

# lm-evaluation-harness

<!-- AUTO:BANDEAU:START -->
> Banc d'essai académique de modèles de langage (MIT, EleutherAI) — plus de 60 examens publics et leurs centaines de variantes, lancés à l'identique sur des poids locaux, vLLM, SGLang, llama.cpp ou une API ; le moteur de l'Open LLM Leaderboard de Hugging Face.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI Python | open-source | en ligne de commande, rien à héberger | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Fait passer à un modèle les **examens publics** (MMLU, HellaSwag, GSM8K…) avec des consignes
publiées, pour que deux scores obtenus par deux équipes soient comparables. Une tâche est un
fichier YAML : jeu de données, consigne, exemples fournis, extraction de la réponse, métrique. On
peut donc ajouter les siennes, mais l'outil note un **modèle**, pas une application avec sa
recherche documentaire et ses outils. Il sert surtout à vérifier qu'une quantification ou un
affinage n'a pas dégradé un modèle, ou à refaire soi-même un score annoncé.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Refaire un score public sur sa propre version du modèle (quantifiée, affinée, fusionnée) | Choisir un modèle pour un métier : un examen public ne dit rien de la tâche réelle → [[Lire un score publié]] |
| Comparer avant / après une quantification ou un adaptateur LoRA, à consignes identiques | Noter une application, un RAG ou une conversation de bout en bout |
| Brancher un modèle local déjà servi (`local-completions`, `local-chat-completions`, `gguf`) | Modèle accessible **seulement** par une API de chat : sans probabilités par token, seules les tâches de génération tournent, pas les choix multiples notés par vraisemblance |

## Mise en œuvre

- Installation — `uv add "lm_eval[hf]"`, `[vllm]` ou `[api]` : depuis fin 2025 le paquet de base n'installe plus `torch` ni `transformers`
- Point d'entrée — `lm-eval run --model … --tasks …` ; `lm-eval ls tasks` liste les examens ; `simple_evaluate()` en Python
- Prérequis — Python ≥ 3.10 ; un GPU pour les poids locaux ; un GGUF chargé par le moteur `hf` sans tokenizer séparé peut bloquer des heures, préférer un serveur llama.cpp
- Exécution — en local, multi-GPU par `accelerate` ; pas de multi-nœud natif
- Coût — gratuit, MIT

## Écosystème

### Alternatives

- [[EvalScope]] — Framework d'évaluation et de test de charge de modèles (Apache-2.0, ModelScope / Alibaba) — bancs publics, questions maison notées par règle ou par un modèle juge, duels de modèles (arène), et montée en charge jusqu'à la limite de latence fixée ; rapports dans une interface web. — ajoute l'arène, les questions maison notées par un juge et le test de charge.
- [[Inspect AI]] — Framework d'évaluation de LLM et d'agents (MIT, UK AI Security Institute et Meridian Labs) — des tâches composées d'un dataset, d'un solver et d'un scorer (texte ou noté par un modèle), 200+ évaluations prêtes à lancer, sandbox pour le code non fiable, visualiseur web et extension VS Code. — pour des tâches d'agents avec outils et bac à sable.

## Ressources

- Documentation — https://github.com/EleutherAI/lm-evaluation-harness/tree/main/docs
- Dépôt — https://github.com/EleutherAI/lm-evaluation-harness — relevé le 2026-12-28 : v0.4.13 (2026-08-31), 14 769 étoiles, dernier envoi de code le 2026-12-21
- Dépôt — liste des tâches : https://github.com/EleutherAI/lm-evaluation-harness/tree/main/lm_eval/tasks

## Voir aussi

- [[LLM benchmarks]] — ce que mesurent ces examens, leur contamination et leur saturation
- [[Lire un score publié]] — la grille de lecture d'un score
- [[Quantification des LLM - GGUF, AWQ, GPTQ]] — la perte de qualité qu'il permet de mesurer
- [[Comparatif - Évaluation LLM]] — ce qui départage les outils du dossier
