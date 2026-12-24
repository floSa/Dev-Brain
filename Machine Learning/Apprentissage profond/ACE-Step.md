---
role: brique
nom: ACE-Step
alias: [ACE Step, ACE-Step 1.5, acestep]
pitch: "Modèle ouvert de génération de musique exécutable en local : morceaux chantés ou instrumentaux de 10 secondes à 10 minutes depuis une description et des paroles, avec interface Gradio, API et affinage LoRA ; MIT."
categorie: ml/apprentissage-profond
famille: modele
domaines: [ai-eng]
licence_type: open-source
maturite: beta
langage: Python
alternatives: []
complements: []
tags: [generative-model, diffusion, gpu, self-hosted]
url_docs: https://github.com/ACE-Music/ACE-Step-1.5
url_repo: https://github.com/ACE-Music/ACE-Step-1.5
---

# ACE-Step

<!-- AUTO:BANDEAU:START -->
<!-- AUTO:BANDEAU:END -->

## Définition

Modèle de **génération musicale** à deux étages. Un modèle de langage transforme la demande en
plan du morceau (structure, paroles, métadonnées), puis un Transformer de diffusion produit
l'audio. La version 1.5 couvre aussi la reprise d'un morceau, la retouche d'un passage, la
séparation en pistes et l'affinage [[LoRA et QLoRA|LoRA]] sur quelques chansons ; une variante XL
de 4 milliards de paramètres est sortie en avril 2026.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Produire de la musique en local, sans service en ligne ni quota | Droits de diffusion à garantir : la licence du code ne tranche pas l'usage d'un morceau généré |
| Petite carte graphique : le dépôt annonce un fonctionnement sous 4 Go de VRAM en configuration réduite | Variante XL voulue sur moins de 12 Go de VRAM |
| Intégrer par API REST ou Python, ou retoucher dans une interface web | Parole ou synthèse vocale : ce n'est pas l'objet → [[Speech models]] |

## Mise en œuvre

- Installation — `git clone` puis `uv sync` ; archives prêtes à lancer pour Windows et macOS
- Point d'entrée — `uv run acestep` (interface web, port 7860) ou `uv run acestep-api` (API, port 8001)
- Prérequis — Python 3.11 ou 3.12 ; GPU CUDA conseillé, ROCm, Apple Silicon, Intel et CPU pris en charge
- Exécution — en local ; les modèles se téléchargent au premier lancement
- Coût — gratuit (MIT) ; le dépôt renvoie aussi vers un service en ligne de l'éditeur, facultatif

## Écosystème

## Ressources

- Dépôt — https://github.com/ACE-Music/ACE-Step-1.5
- Papier — https://arxiv.org/abs/2602.00744 (ACE-Step 1.5: Pushing the Boundaries of Open-Source Music Generation)

## Voir aussi

- [[Diffusion models]] — la famille du générateur audio
- [[Apprentissage profond]] — le hub du dossier
