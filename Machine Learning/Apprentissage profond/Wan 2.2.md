---
role: brique
nom: Wan 2.2
alias: [Wan2.2, Wan, Wan-Video]
pitch: "Modèles ouverts de génération vidéo d'Alibaba (texte ou image vers vidéo) : un 5 milliards de paramètres en 720p sur une carte 24 Go, des 14 milliards à partir de 80 Go ; code et poids Apache 2.0."
categorie: ml/apprentissage-profond
famille: modele
domaines: [ai-eng, ml-eng]
licence_type: open-source
maturite: production
langage: Python
alternatives: []
complements: []
tags: [generative-model, video-generation, diffusion, multimodal, gpu, self-hosted]
url_docs: https://github.com/Wan-Video/Wan2.2
url_repo: https://github.com/Wan-Video/Wan2.2
---

# Wan 2.2

<!-- AUTO:BANDEAU:START -->
<!-- AUTO:BANDEAU:END -->

## Définition

Famille de modèles de **génération vidéo** publiés avec leurs poids : texte vers vidéo
(T2V-A14B), image vers vidéo (I2V-A14B), un modèle compact de 5 milliards de paramètres qui fait
les deux (TI2V-5B), plus des variantes pilotées par l'audio (S2V) et pour l'animation de
personnages (Animate). Les modèles A14B répartissent le débruitage entre deux experts selon
l'étape ([[Mixture of Experts]] appliqué à la diffusion) ; TI2V-5B s'appuie sur un VAE à forte
compression pour tenir sur une carte grand public.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Générer de la vidéo chez soi, sans envoyer prompts ni images à une API | Pas de GPU d'au moins 24 Go de VRAM pour les commandes du dépôt |
| Licence permissive sur le code et les poids | Qualité 14B visée sur une seule carte grand public : le dépôt annonce 80 Go de VRAM |
| Intégrer dans ComfyUI ou Diffusers | Génération rapide exigée : sans optimisation, 5 secondes en 720p demandent jusqu'à 9 minutes (TI2V-5B) |
| | Clips longs : les commandes du dépôt produisent des séquences courtes |

## Mise en œuvre

- Installation — cloner le dépôt et ses dépendances, ou passer par Diffusers ou ComfyUI
- Point d'entrée — `python generate.py --task ti2v-5B ...` après téléchargement des poids
- Prérequis — GPU CUDA ; 24 Go de VRAM pour TI2V-5B avec déchargement, 80 Go pour les A14B
- Exécution — en local, mono-GPU ou multi-GPU (`torchrun`, FSDP)
- Coût — gratuit (Apache 2.0) ; le coût est celui du GPU

## Écosystème

## Ressources

- Dépôt — https://github.com/Wan-Video/Wan2.2
- Papier — https://arxiv.org/abs/2503.20314 (Wan: Open and Advanced Large-Scale Video Generative Models)
- Documentation — https://docs.comfy.org/tutorials/video/wan/wan2_2

## Voir aussi

- [[Video generation]] — la notion : diffusion spatio-temporelle et cohérence
- [[Diffusion models]] — le socle génératif
- [[Apprentissage profond]] — le hub du dossier
