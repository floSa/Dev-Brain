---
role: brique
nom: llmfit
alias: [llm-fit, alexsjones/llmfit]
pitch: "CLI Rust (MIT) qui détecte le matériel — RAM, CPU, GPU, VRAM, backend d'accélération — puis classe des milliers de modèles locaux sur quatre axes : tenue en mémoire, vitesse estimée, qualité et contexte ; TUI interactive, mode script et benchmarks communautaires."
categorie: llm/outillage
famille: cli
domaines: [ai-eng]
licence_type: open-source
maturite: production
os: "Windows, macOS, Linux"
langage: Rust
alternatives: ["[[whichllm]]", "[[gguf-parser]]"]
complements: []
tags: [local-llm, hardware-sizing, quantization, benchmark, terminal-ui]
url_docs: https://github.com/AlexsJones/llmfit
url_repo: https://github.com/AlexsJones/llmfit
---

# llmfit

<!-- AUTO:BANDEAU:START -->
> CLI Rust (MIT) qui détecte le matériel — RAM, CPU, GPU, VRAM, backend d'accélération — puis classe des milliers de modèles locaux sur quatre axes : tenue en mémoire, vitesse estimée, qualité et contexte ; TUI interactive, mode script et benchmarks communautaires.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI Rust | open-source | en ligne de commande, rien à héberger | production | à jour · 2026-12-21 |
<!-- AUTO:BANDEAU:END -->

## Définition

Répond à une question qui précède tout déploiement local : **quel modèle cette machine
peut-elle réellement faire tourner**. L'outil inspecte le matériel — cœurs CPU, RAM, GPU
dédié ou intégré, VRAM, architecture d'accélération (CUDA, Apple Silicon, ROCm, OneAPI) —
puis confronte ce profil à un catalogue de 23 254 modèles (v1.1.28). Le résultat n'est
pas un oui/non mais un classement sur **quatre axes** : tenue en mémoire, vitesse estimée,
qualité, longueur de contexte soutenable — un modèle peut tenir en mémoire et rester
inutilisable en vitesse, et les axes séparés rendent ce compromis lisible au lieu de le
masquer derrière un score unique. Il **outille la décision, il ne sert aucun modèle** : les
runtimes d'inférence sont détectés comme environnements cibles, pas remplacés. Il gère les
configurations multi-GPU, les architectures Mixture-of-Experts — dont les paramètres actifs
ne correspondent pas à l'empreinte totale —, le choix du format de quantization (GGUF, AWQ,
GPTQ, EXL2) et une surcharge manuelle de la mémoire pour simuler une autre machine.

**Essayé** (v1.1.28, banc local, décembre 2026 : trois modèles, une carte de 16 Go) : la carte et
sa mémoire sont bien reconnues, WSL compris, et la taille des fichiers est juste à environ 10 %
près. Le reste se vérifie : mémoire prédite de -21 % à +50 % de la mesure, vitesse de -60 % à 0 %,
et un classement **inverse** de la qualité mesurée (le modèle le mieux noté par llmfit donne 43
réponses justes sur 60, le dernier 57). Trois modèles ne font pas une règle. Les mesures viennent
de campagnes séparées, au contexte supposé identique.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Dimensionner un poste ou un serveur avant d'acheter du matériel, ou écarter les modèles bien trop gros avant de télécharger | Servir le modèle : c'est le rôle des runtimes → [[Ollama]], [[llama.cpp]], [[vLLM]] |
| Arbitrer entre plusieurs quantizations d'un même modèle sur une machine donnée | Mesurer la **qualité** d'un modèle sur une tâche métier : l'axe qualité combine nombre de paramètres, réputation de la famille, perte de quantification et une table de bancs publics, pas une évaluation → [[Comparatif - Évaluation LLM]] |
| Simuler une cible différente de la machine courante, via la surcharge de mémoire | Dimensionner un **entraînement** ou un fine-tuning : l'outil raisonne inférence |
| Obtenir une liste de candidats à essayer, puis vérifier par un chargement réel | La marge est faible (moins de 3 Go), plusieurs modèles partagent la carte, ou des couches restent au processeur : la prédiction ne tranche pas. Modèle déjà sur la machine : le charger et lire `nvidia-smi` répond mieux |
| Confronter une intuition de faisabilité à des mesures réelles remontées par d'autres | Modèles absents du catalogue, notamment des poids privés ou très récents |
| Prévoir ce qu'une **grappe** peut servir avant de lancer [[vLLM]] (mode cluster, en préversion : Kubernetes, Ray ou fichier `cluster.toml`, GPU entiers seulement) | La vitesse affichée est **estimée** (bande passante mémoire ÷ taille du modèle × un facteur de 0,55) tant que `llmfit bench` n'a pas tourné, les estimations mémoire ignorent souvent le coût réel du cache KV à long contexte, et les hypothèses de répartition sur MoE ou multi-GPU sont plus fragiles que sur un dense mono-GPU : un ordre de grandeur pour trier, pas un engagement de débit |
| Remplacer l'estimation par une mesure sur sa propre machine (`llmfit bench`, sur un modèle déjà servi) | Les benchmarks communautaires sont auto-déclarés, sur du matériel non contrôlé |

## Mise en œuvre

- Installation — `uvx llmfit` sans rien installer, `uv tool install -U llmfit`, `brew install llmfit` (macOS, Linux), `scoop install llmfit` ou WinGet (Windows), image Docker `ghcr.io/alexsjones/llmfit`, ou binaires des *releases*
- Point d'entrée — TUI interactive par défaut ; `llmfit fit`, `llmfit recommend --json`, `llmfit --memory=24G --ram=64G fit` pour simuler une autre machine ; `llmfit serve` expose une API REST et un tableau de bord web (port 8787)
- Prérequis — macOS Intel et Apple Silicon, Linux x86_64 et ARM64, Windows x86_64 ; aucune dépendance à un service tiers pour la détection matérielle
- Exécution — en ligne de commande sur le poste, rien à héberger ; `llmfit bench --share` alimente un jeu de mesures communautaires, en opt-in explicite
- Coût — gratuit

## Écosystème

### Alternatives

- [[whichllm]] — CLI Python (MIT) qui lit GPU, RAM et bande passante mémoire, puis classe les modèles ouverts qui tournent sur la machine selon des bancs publics récents, avec la commande de lancement exacte ; simule une autre carte et compare des achats de GPU. — note de qualité appuyée sur des bancs publics récents, avec le niveau de preuve.
- [[gguf-parser]] — CLI et bibliothèque Go (MIT, GPUStack) qui lit l'en-tête d'un fichier GGUF distant sans le télécharger et estime la RAM et la VRAM nécessaires selon le contexte, les séquences parallèles et la répartition des couches ; écart annoncé d'environ 100 Mio. — la mémoire d'un fichier précis, sans classement.

## Ressources

- Dépôt — https://github.com/AlexsJones/llmfit — relevé le 2026-12-28 : v1.1.28 (2026-12-27), 42 049 étoiles, publications presque quotidiennes
- Documentation — méthode d'estimation : https://github.com/AlexsJones/llmfit/blob/main/docs/how-it-works.md

## Voir aussi

- [[Quantization]] — la notion : le levier principal de la tenue en mémoire
- [[Small Language Models]] — la notion : la classe de modèles que ce cadrage rend accessible
- [[Tokenization]] — la notion : ce qui détermine le coût du contexte
- [[Choisir le plus petit modèle qui suffit]] — l'étape « taille » de la démarche
- [[Comparatif - Dimensionnement et charge LLM]] — ce qui départage les outils de taille et de charge
- [[Comparatif - Exécution & serving LLM]] — ce qui départage les runtimes qui, eux, servent le modèle
- [[LM Studio]] — autre runtime détecté comme environnement cible
- [[LLM & IA générative]] — le hub du domaine
- [[Contexte long]] — le cache KV, que les estimations de mémoire ignorent souvent à long contexte
- [[Quantification des LLM - GGUF, AWQ, GPTQ]] — le format de quantification change ce qui tient en mémoire et la qualité obtenue

## Retours

- 2026-12-28 — le verdict de `llmfit plan` change selon ce qui occupe la carte (le même modèle passe de 68 à 24 jetons/s) : fixer la mémoire, par exemple `--memory 16380M`. (banc local, décembre 2026)
- 2026-12-28 — modèle à experts avec des couches au processeur, mémoire prédite 70 % sous la mesure (ordre de grandeur) car llmfit ne compte que les experts utilisés : charger le modèle et relever `nvidia-smi`. (banc local, décembre 2026)
- 2026-12-28 — module d'image du modèle et autres modèles déjà chargés absents du calcul : garder 2 à 3 Go de marge et réduire soi-même `--memory`. (banc local, décembre 2026)
