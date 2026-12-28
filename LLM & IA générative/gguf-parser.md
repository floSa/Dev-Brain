---
role: brique
nom: gguf-parser
alias: [gguf-parser-go, GGUF Parser, gpustack/gguf-parser-go]
pitch: "CLI et bibliothèque Go (MIT, GPUStack) qui lit l'en-tête d'un fichier GGUF distant sans le télécharger et estime la RAM et la VRAM nécessaires selon le contexte, les séquences parallèles et la répartition des couches ; écart annoncé d'environ 100 Mio."
categorie: llm/outillage
famille: cli
domaines: [ai-eng, mlops]
licence_type: open-source
maturite: production
langage: Go
os: "Windows, macOS, Linux"
alternatives: ["[[llmfit]]", "[[whichllm]]"]
complements: []
tags: [local-llm, hardware-sizing, quantization]
url_docs: https://github.com/gpustack/gguf-parser-go
url_repo: https://github.com/gpustack/gguf-parser-go
---

# gguf-parser

<!-- AUTO:BANDEAU:START -->
> CLI et bibliothèque Go (MIT, GPUStack) qui lit l'en-tête d'un fichier GGUF distant sans le télécharger et estime la RAM et la VRAM nécessaires selon le contexte, les séquences parallèles et la répartition des couches ; écart annoncé d'environ 100 Mio.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI Go | open-source | en ligne de commande, rien à héberger | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Donne la mémoire qu'un fichier **GGUF précis** demandera, avant de le télécharger. L'outil lit par
morceaux les métadonnées du fichier (Hugging Face, ModelScope, bibliothèque Ollama, URL ou disque)
et calcule RAM et VRAM pour une taille de contexte, un nombre de séquences parallèles, un nombre de
couches sur le GPU et une répartition entre plusieurs cartes. Il peut aussi borner le débit si on
lui fournit la puissance et la bande passante de l'appareil. Il ne détecte pas la machine et ne
recommande rien : c'est une calculette, que GPUStack utilise pour placer ses modèles.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Le modèle et la quantification sont choisis : savoir s'ils tiennent, à quel contexte | Fichiers safetensors servis par [[vLLM]] ou [[SGLang]] : seul le format GGUF est lu (hf-mem, sans fiche, lit aussi safetensors et ONNX) |
| Répartir un modèle entre plusieurs GPU, ou entre GPU et RAM | Choisir un modèle : aucune note de qualité |
| Automatiser le calcul dans un script ou un programme Go | Architecture toute récente : vérifier l'estimation contre un chargement réel |

## Mise en œuvre

- Installation — binaire des *releases* GitHub, ou l'image Docker `gpustack/gguf-parser`
- Point d'entrée — `gguf-parser --hf-repo <dépôt> --hf-file <fichier.gguf> --ctx-size 8192 --parallel 4` ; aussi `--url`, `--ol-model` (Ollama) ou `--path` (fichier local)
- Prérequis — réseau vers le dépôt du modèle ; `--gpu-layers -1` (« auto » de llama.cpp) est refusé, donner un nombre ou `-2` pour tout charger ; exposé à des utilisateurs, la bibliothèque doit filtrer les adresses privées
- Exécution — en ligne de commande, sans GPU
- Coût — gratuit, MIT

## Écosystème

### Alternatives

- [[llmfit]] — CLI Rust (MIT) qui détecte le matériel — RAM, CPU, GPU, VRAM, backend d'accélération — puis classe des centaines de modèles locaux sur quatre axes : tenue en mémoire, vitesse estimée, qualité et contexte ; TUI interactive, mode script et benchmarks communautaires. — choisit parmi des centaines de modèles au lieu d'en mesurer un.
- [[whichllm]] — CLI Python (MIT) qui lit GPU, RAM et bande passante mémoire, puis classe les modèles ouverts qui tournent sur la machine selon des bancs publics récents, avec la commande de lancement exacte ; simule une autre carte et compare des achats de GPU. — classe les modèles par bancs publics pour la machine.

## Ressources

- Documentation — https://github.com/gpustack/gguf-parser-go — relevé le 2026-12-28 : v0.32.1 (2026-12-26), 325 étoiles ; l'écart de 100 Mio est une annonce du projet, non vérifiée ici
- Documentation — options et compatibilité : https://github.com/gpustack/gguf-parser-go/blob/main/cmd/gguf-parser/README.md

## Voir aussi

- [[Choisir le plus petit modèle qui suffit]] — l'étape « taille » de la démarche
- [[Dimensionner la mémoire d'un serveur LLM]] — les postes de mémoire qu'il additionne
- [[Taille du cache KV par token]] — le poste qui grandit avec le contexte
- [[llama.cpp]] — le moteur dont il reproduit les règles
- [[Comparatif - Dimensionnement et charge LLM]] — ce qui départage les outils de taille et de charge
- [[LLM & IA générative]] — le hub du domaine
