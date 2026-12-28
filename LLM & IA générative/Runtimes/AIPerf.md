---
role: brique
nom: AIPerf
alias: [aiperf, NVIDIA AIPerf, ai-dynamo/aiperf]
pitch: "Outil de mesure de performance de serveurs d'IA générative (Apache-2.0, NVIDIA), successeur de GenAI-Perf — trafic à débit ou concurrence fixés, traces réelles rejouées, recherche automatique de la charge maximale sous contrainte de latence, télémétrie GPU et export MLflow ou OpenTelemetry."
categorie: llm/runtime
famille: cli
domaines: [ai-eng, mlops]
licence_type: open-source
maturite: beta
langage: Python
alternatives: ["[[GuideLLM]]", "[[EvalScope]]"]
complements: []
tags: [llm, model-serving, inference, benchmark, gpu, hardware-sizing]
url_docs: https://github.com/ai-dynamo/aiperf/tree/main/docs
url_repo: https://github.com/ai-dynamo/aiperf
---

# AIPerf

<!-- AUTO:BANDEAU:START -->
> Outil de mesure de performance de serveurs d'IA générative (Apache-2.0, NVIDIA), successeur de GenAI-Perf — trafic à débit ou concurrence fixés, traces réelles rejouées, recherche automatique de la charge maximale sous contrainte de latence, télémétrie GPU et export MLflow ou OpenTelemetry.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI Python | open-source | en ligne de commande, rien à héberger | beta | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Générateur de charge de NVIDIA pour serveurs de modèles, présenté comme le remplaçant de
GenAI-Perf. Plusieurs processus envoient les requêtes et mesurent délai du premier token, latence
entre tokens, débit par utilisateur et débit total, en moyenne et en percentiles. Il va plus loin
que le balayage simple : rejeu de traces de production, sessions d'agents à plusieurs tours, mesure
du *goodput* (requêtes servies **dans** la limite de latence), recherche bayésienne de réglages,
et `adaptive_scale`, qui monte la charge jusqu'à la rupture puis s'y maintient.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Rejouer un trafic réel ou des sessions d'agents, là où un trafic synthétique uniforme trompe | Un simple ordre de grandeur sur un poste : l'outil est surdimensionné |
| Mesurer le débit **utile** sous contrainte, pas seulement le débit brut | Python 3.14 ou plus : le paquet demande 3.11 à 3.13 |
| Relier la charge à l'état des GPU (DCGM, `pynvml`) et envoyer les résultats dans [[MLflow]] | Juger des réponses métier : le mode exactitude ne couvre que des examens publics → [[Comparatif - Évaluation LLM]] |
| Un banc distribué sur Kubernetes (opérateur et chart Helm fournis) |  |

## Mise en œuvre

- Installation — `uv add aiperf` ; extras `mlflow`, `otel`, `wandb`
- Point d'entrée — `aiperf profile --model … --url … --endpoint-type chat --streaming --concurrency 5 --request-count 10`, ou un fichier YAML
- Prérequis — un serveur en marche ; fixer la longueur de sortie par `ignore_eos` ou `min_tokens`, sinon elle n'est pas garantie ; une configuration invalide peut laisser le processus bloqué (problème connu, documenté)
- Exécution — en ligne de commande ou sur Kubernetes. Une **réécriture en Rust**, expérimentale, est dans le même dépôt ; la version Python reste la version stable, première version Rust annoncée pour fin mars 2027
- Coût — gratuit, Apache-2.0

## Écosystème

### Alternatives

- [[GuideLLM]] — Outil de test de charge de serveurs LLM (Apache-2.0, projet vLLM) — simule des utilisateurs contre une API compatible OpenAI, monte la charge par paliers, s'arrête à la saturation et rend TTFT, délai entre tokens et débit en JSON, CSV ou HTML. — une seule commande suffit pour un premier balayage.
- [[EvalScope]] — Framework d'évaluation et de test de charge de modèles (Apache-2.0, ModelScope / Alibaba) — bancs publics, questions maison notées par règle ou par un modèle juge, duels de modèles (arène), et montée en charge jusqu'à la limite de latence fixée ; rapports dans une interface web. — la charge et la qualité dans le même outil.

## Ressources

- Documentation — https://github.com/ai-dynamo/aiperf/tree/main/docs
- Dépôt — https://github.com/ai-dynamo/aiperf — relevé le 2026-12-28 : v0.15.0 (2026-12-12), 1 003 étoiles
- Documentation — migration depuis GenAI-Perf : https://github.com/ai-dynamo/aiperf/blob/main/docs/migrating.md
- Documentation — recherche de la limite : https://github.com/ai-dynamo/aiperf/blob/main/docs/tutorials/adaptive-scale.md

## Voir aussi

- [[Choisir le plus petit modèle qui suffit]] — l'étape « charge » de la démarche
- [[Mesurer une latence]] — ce qu'une mesure doit nommer pour être comparable
- [[TensorRT-LLM]] · [[vLLM]] · [[SGLang]] — les serveurs qu'il met sous charge
- [[Comparatif - Dimensionnement et charge LLM]] — ce qui départage les outils de taille et de charge
