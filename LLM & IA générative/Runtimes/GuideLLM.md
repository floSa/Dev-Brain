---
role: brique
nom: GuideLLM
alias: [guidellm, vllm-project/guidellm]
pitch: "Outil de test de charge de serveurs LLM (Apache-2.0, projet vLLM) — simule des utilisateurs contre une API compatible OpenAI, monte la charge par paliers, s'arrête à la saturation et rend TTFT, délai entre tokens et débit en JSON, CSV ou HTML."
categorie: llm/runtime
famille: cli
domaines: [ai-eng, mlops]
licence_type: open-source
maturite: beta
langage: Python
os: "Linux, macOS"
alternatives: ["[[AIPerf]]", "[[EvalScope]]"]
complements: []
tags: [llm, model-serving, inference, benchmark, hardware-sizing]
url_docs: https://github.com/vllm-project/guidellm/tree/main/docs
url_repo: https://github.com/vllm-project/guidellm
---

# GuideLLM

<!-- AUTO:BANDEAU:START -->
> Outil de test de charge de serveurs LLM (Apache-2.0, projet vLLM) — simule des utilisateurs contre une API compatible OpenAI, monte la charge par paliers, s'arrête à la saturation et rend TTFT, délai entre tokens et débit en JSON, CSV ou HTML.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI Python | open-source | en ligne de commande, rien à héberger | beta | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Répond à « combien d'utilisateurs ce serveur tient-il avant de ralentir ? ». L'outil envoie du
trafic synthétique ou tiré d'un jeu réel vers un serveur déjà lancé, selon un profil : une requête
à la fois, N en parallèle, débit constant, arrivées de Poisson. Le profil `sweep` part d'une
requête isolée, cherche le débit maximal et mesure les paliers entre les deux ; `knee` repère le
point où ajouter des utilisateurs n'apporte presque plus de débit. Un détecteur de sursaturation
arrête la mesure quand la file ne se vide plus. Il ne juge pas les réponses.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Dimensionner un serveur [[vLLM]], [[SGLang]] ou tout point d'accès compatible OpenAI avant l'ouverture | Juger la **qualité** des réponses → [[Comparatif - Évaluation LLM]] |
| Trouver le point de fonctionnement avec une seule commande (`sweep`, `knee`) | Savoir si un modèle tient en mémoire : il faut que le serveur tourne déjà |
| Comparer deux réglages du même serveur à trafic identique et graine fixée | Poste client sous Windows natif : Linux et macOS seulement |

## Mise en œuvre

- Installation — `uv add "guidellm[recommended]"`, ou l'image `ghcr.io/vllm-project/guidellm`
- Point d'entrée — `guidellm run --backend kind=openai_http,target=http://localhost:8000 --profile kind=sweep --constraint kind=max_duration,seconds=30 --data kind=synthetic_text,prompt_tokens=256,output_tokens=128`
- Prérequis — Python 3.11 à 3.15 ; un serveur en marche ; des longueurs de texte proches de l'usage réel, sans quoi la limite trouvée ne vaut rien. Version 0.x dont les options ont changé en 0.7 : épingler
- Exécution — en ligne de commande, de préférence depuis une autre machine que le serveur
- Coût — gratuit, Apache-2.0

## Écosystème

### Alternatives

- [[AIPerf]] — Outil de mesure de performance de serveurs d'IA générative (Apache-2.0, NVIDIA), successeur de GenAI-Perf — trafic à débit ou concurrence fixés, traces réelles rejouées, recherche automatique de la charge maximale sous contrainte de latence, télémétrie GPU et export MLflow ou OpenTelemetry. — plus de profils de trafic et de traces rejouées, télémétrie GPU, mais prise en main plus lourde.
- [[EvalScope]] — Framework d'évaluation et de test de charge de modèles (Apache-2.0, ModelScope / Alibaba) — bancs publics, questions maison notées par règle ou par un modèle juge, duels de modèles (arène), et montée en charge jusqu'à la limite de latence fixée ; rapports dans une interface web. — la charge et la qualité dans le même outil.

## Ressources

- Documentation — https://github.com/vllm-project/guidellm/tree/main/docs
- Dépôt — https://github.com/vllm-project/guidellm — relevé le 2026-12-28 : v0.9.0 (2026-12-08), 1 881 étoiles
- Documentation — trouver la concurrence optimale : https://github.com/vllm-project/guidellm/blob/main/docs/en/examples/optimal_concurrency.md

## Voir aussi

- [[Choisir le plus petit modèle qui suffit]] — l'étape « charge » de la démarche
- [[Mesurer une latence]] — TTFT, délai entre tokens, médiane et queue
- [[Dimensionner la mémoire d'un serveur LLM]] — le calcul à confronter à la mesure
- [[Comparatif - Dimensionnement et charge LLM]] — ce qui départage les outils de taille et de charge
