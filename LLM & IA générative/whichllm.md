---
role: brique
nom: whichllm
alias: [which-llm, Andyyyy64/whichllm]
pitch: "CLI Python (MIT) qui lit GPU, RAM et bande passante mémoire, puis classe les modèles ouverts qui tournent sur la machine selon des bancs publics récents, avec la commande de lancement exacte ; simule une autre carte et compare des achats de GPU."
categorie: llm/outillage
famille: cli
domaines: [ai-eng]
licence_type: open-source
maturite: beta
langage: Python
os: "Windows, macOS, Linux"
alternatives: ["[[llmfit]]", "[[gguf-parser]]"]
complements: []
tags: [local-llm, hardware-sizing, quantization, benchmark]
url_docs: https://github.com/Andyyyy64/whichllm/tree/main/docs
url_repo: https://github.com/Andyyyy64/whichllm
---

# whichllm

<!-- AUTO:BANDEAU:START -->
> CLI Python (MIT) qui lit GPU, RAM et bande passante mémoire, puis classe les modèles ouverts qui tournent sur la machine selon des bancs publics récents, avec la commande de lancement exacte ; simule une autre carte et compare des achats de GPU.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI Python | open-source | en ligne de commande, rien à héberger | beta | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Répond à « quel est le meilleur modèle que cette machine fait tourner ? ». Le classement combine la
tenue en mémoire (poids, cache KV calculé couche par couche, tampons), une vitesse **estimée**
depuis la bande passante mémoire, et une qualité tirée de bancs publics (Artificial Analysis,
LiveBench), pondérée par la fiabilité de la preuve. Il sait placer les experts d'un modèle MoE en
RAM, ce qui fait entrer de gros modèles sur de petites cartes, et pénalise ce qui passe sous
8 tokens par seconde. `whichllm bench` confronte l'estimation à la machine réelle.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Trouver un point de départ en une commande, avec la ligne `llama-server` à copier | Décider pour un métier : le classement vient d'examens publics, pas de la tâche → [[Comparatif - Évaluation LLM]] |
| Comparer des cartes avant achat (`--gpu`, `upgrade`, `plan`) | Prévoir plusieurs utilisateurs simultanés : l'estimation porte sur une conversation |
| Exiger une preuve derrière la note de qualité : exacte, dérivée ou déclarée par l'auteur | Poste sans aucun accès réseau : l'index des modèles est téléchargé, reconstruit chaque jour par l'éditeur |

## Mise en œuvre

- Installation — `uvx whichllm@latest` sans rien installer, ou `uv tool install whichllm`
- Point d'entrée — `whichllm`, `whichllm --gpu "RTX 4090"`, `whichllm --context-length 64k`, `whichllm --json`
- Prérequis — Python ≥ 3.11 ; `whichllm run` et `bench` téléchargent un modèle ; indiquer `--context-length`, qui change ce qui tient (les commandes d'exemple partent de 4 096 tokens)
- Exécution — en ligne de commande, rien à héberger
- Coût — gratuit, MIT

## Écosystème

### Alternatives

- [[llmfit]] — CLI Rust (MIT) qui détecte le matériel — RAM, CPU, GPU, VRAM, backend d'accélération — puis classe des centaines de modèles locaux sur quatre axes : tenue en mémoire, vitesse estimée, qualité et contexte ; TUI interactive, mode script et benchmarks communautaires. — mode cluster, interface plein écran et mesures partagées ; sa note de qualité repose davantage sur la taille et la famille.
- [[gguf-parser]] — CLI et bibliothèque Go (MIT, GPUStack) qui lit l'en-tête d'un fichier GGUF distant sans le télécharger et estime la RAM et la VRAM nécessaires selon le contexte, les séquences parallèles et la répartition des couches ; écart annoncé d'environ 100 Mio. — la mémoire d'un fichier précis, sans classement.

## Ressources

- Documentation — https://github.com/Andyyyy64/whichllm/tree/main/docs
- Dépôt — https://github.com/Andyyyy64/whichllm — relevé le 2026-12-28 : v0.6.11 (2026-12-23), 6 954 étoiles ; projet lancé en mars 2026
- Documentation — calcul de la note : https://github.com/Andyyyy64/whichllm/blob/main/docs/scoring.md

## Voir aussi

- [[Choisir le plus petit modèle qui suffit]] — l'étape « taille » de la démarche
- [[Plafond de débit d'un GPU (roofline)]] — la formule derrière ses vitesses estimées
- [[Lire un score publié]] — pourquoi un classement public ne suffit pas
- [[Comparatif - Dimensionnement et charge LLM]] — ce qui départage les outils de taille et de charge
- [[LLM & IA générative]] — le hub du domaine
