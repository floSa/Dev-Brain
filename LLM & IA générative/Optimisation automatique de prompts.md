---
role: notion
nom: Optimisation automatique de prompts
alias: [prompt optimization, optimiseur de prompts, GEPA, MIPROv2, SIMBA, TextGrad, OPRO, évolution réflexive de prompts, teleprompter]
categorie: llm/prompt
domaines: [ai-eng, ml-eng]
tags: [prompt-optimization, prompting, llm]
---

# Optimisation automatique de prompts

## Aperçu

- Au lieu d'écrire un prompt à la main puis de l'ajuster à l'intuition, on **donne un point de départ, des exemples et une métrique**, et un programme propose des variantes, les mesure et garde les meilleures. Le prompt devient un **paramètre qu'on apprend** à partir de données.
- Ce que l'optimiseur règle : les **consignes** (le texte du prompt), les **exemples** donnés au modèle (*few-shot*), ou les deux. Il ne touche pas aux poids du modèle : c'est la différence avec le fine-tuning.
- Cela suppose ce que l'écriture à la main n'exige pas : une **métrique fiable** et un **jeu d'exemples**. Sans eux, l'optimiseur n'a rien à viser. Écrire un prompt à la main reste la première étape : [[Prompt engineering]].

## Concepts clés

### Les familles de méthodes

| Famille | Principe | Exemples |
|---|---|---|
| **Choix d'exemples** | générer ou sélectionner les meilleures démonstrations à mettre dans le prompt | `BootstrapFewShot`, `BootstrapFewShotWithRandomSearch` (DSPy) |
| **Recherche d'instructions** | un modèle propose des consignes, une recherche (hill-climbing, bayésienne) garde les meilleures | `COPRO`, `MIPROv2` (DSPy) |
| **Réflexion sur les échecs** | un modèle relit les traces des erreurs, en tire des règles en langage naturel et réécrit le prompt | `SIMBA` (DSPy), **GEPA** |
| **Le LLM comme optimiseur** | on décrit le problème en texte ; le modèle propose une solution à chaque tour, voit les scores précédents et propose mieux | OPRO (Google DeepMind) |
| **Gradients textuels** | un retour critique en langage naturel joue le rôle d'un gradient qu'on « rétropropage » sur les composants d'un système | TextGrad |
| **Mise à jour des poids** | on ajuste le modèle lui-même (distillation, renforcement) | `BootstrapFinetune` (DSPy), GRPO ; c'est le fine-tuning, pas du prompt |

### GEPA, en une page

GEPA (*Genetic-Pareto*) vient de l'université de Californie à Berkeley (premier auteur Lakshya A. Agrawal, avec Stanford, le MIT et Databricks) : arXiv 2507.19457, présentation orale à ICLR 2026. **Il ne vient pas de Google**, contrairement à une idée répandue : le travail de Google DeepMind dans ce domaine est OPRO, et l'ADK de Google intègre GEPA.

Le cycle : exécuter le système sur quelques exemples, **lire les traces** (raisonnement, appels d'outils, sorties), faire écrire par un modèle ce qui a échoué et pourquoi, **réécrire le prompt** en conséquence, tester. Un point distingue GEPA d'une simple montée de colline : il garde un **front de Pareto** de candidats, c'est-à-dire ceux qui sont les meilleurs sur au moins un exemple, et combine leurs leçons plutôt que de ne garder que la meilleure moyenne.

Résultats annoncés par l'article (version 2) : sur six tâches, GEPA dépasse le renforcement GRPO de 6 points en moyenne et jusqu'à 20 points, avec **jusqu'à 35 fois moins d'évaluations** (rollouts), et dépasse MIPROv2 de plus de 10 points (dont +12 points sur AIME-2025). Ces chiffres sont ceux des auteurs, sur leurs tâches et leurs modèles. La brique : [[gepa]] (MIT, v0.1.x) ; dans DSPy, l'optimiseur `dspy.GEPA`.

## Les maths, simplement

- Un optimiseur maximise un score moyen \( \frac{1}{n}\sum_i m(p, x_i) \) pour un prompt \( p \) et des exemples \( x_i \), où \( m \) est la métrique. Le **budget** se compte en **appels à \( m \)**, donc en appels au modèle : c'est lui qui fait le coût.
- Un candidat A **domine** B s'il est au moins aussi bon sur tous les exemples et meilleur sur un. Le **front de Pareto** est l'ensemble des candidats que personne ne domine. Garder le front plutôt que le meilleur moyen évite de perdre un prompt excellent sur une catégorie d'exemples mais médiocre en moyenne.
- Le risque central est le **sur-apprentissage** : un prompt réglé sur 30 exemples peut les avoir « appris ». D'où trois jeux distincts : exemples d'optimisation, exemples de validation (choix du candidat) et exemples de test que l'optimiseur n'a jamais vus.

## En pratique

- **Quand y aller** : une application LLM en place, une métrique mesurable, quelques dizaines à quelques centaines d'exemples, et un prompt écrit à la main qui plafonne. Avant, une évaluation ([[promptfoo]] ou un autre cadre d'évaluation du dossier) ; sans elle, rien n'est mesurable.
- **Quel outil** (conseils de la documentation de DSPy, lue le 2026-12-20) : environ 10 exemples → `BootstrapFewShot` ; 50 ou plus → `BootstrapFewShotWithRandomSearch` ; optimisation des seules consignes, sans exemples dans le prompt → `MIPROv2` en mode sans démonstration ; longue optimisation (40 essais ou plus) avec 200 exemples ou plus → `MIPROv2` ; un modèle plus petit et plus rapide visé → `BootstrapFinetune`. GEPA est présenté par la documentation comme l'optimiseur qui exploite un **retour textuel** propre au domaine, quand la métrique sait expliquer l'échec et pas seulement donner une note.
- **Déjà en DSPy ?** Utiliser les optimiseurs de [[DSPy]] ; n'ajouter [[gepa]] seule que pour du texte hors DSPy (prompt d'un autre framework, description d'outil, code).
- **Deux modèles** : un qui exécute la tâche, un plus capable qui réfléchit sur les échecs. Sur un site isolé, vérifier que les deux peuvent tourner en local avant de choisir l'outil.
- **Relire le résultat** : le prompt optimisé est un artefact à lire comme du code ; il peut être long, opaque, ou ne tenir que pour le modèle d'optimisation.
- **Versionner** : ranger chaque version avec sa mesure, dans un gestionnaire de prompts (la gestion de prompts versionnés fait partie de [[Langfuse]]) ou dans le dépôt, et rejouer l'évaluation quand le modèle change : un prompt optimisé pour un modèle ne se transporte pas tel quel vers un autre.

## Approches voisines & alternatives

- [[Prompt engineering]] — écrire et structurer un prompt à la main : le point de départ de toute optimisation.
- [[Context engineering]] — décider ce qui entre dans la fenêtre de contexte, au-delà de la formulation.
- [[Chain-of-Thought]] — une technique de formulation que l'optimiseur peut redécouvrir ou conserver.
- [[DSPy]] — le framework qui porte la plupart des optimiseurs cités ici.
- [[Langfuse]] — gestion de prompts versionnés, traçage et évaluation.
- [[Fine-tuning]] — quand ajuster les poids vaut mieux qu'ajuster le texte.

## Pour aller plus loin

- Agrawal et al., *GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning*, arXiv 2507.19457 : https://arxiv.org/abs/2507.19457 — résumé lu le 2026-12-20 ; ICLR 2026 (oral) : https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html. La version 1 donnait d'autres chiffres : citer la version 2.
- Yang et al., *Large Language Models as Optimizers* (OPRO), Google DeepMind, ICLR 2024, arXiv 2309.03409 : https://arxiv.org/abs/2309.03409 — résumé lu : meilleurs prompts jusqu'à 8 % au-dessus de ceux écrits à la main sur GSM8K, jusqu'à 50 % sur Big-Bench Hard.
- Yuksekgonul et al., *TextGrad: Automatic « Differentiation » via Text*, arXiv 2406.07496 : https://arxiv.org/abs/2406.07496 — résumé lu.
- Documentation de DSPy, *Optimizers* : https://dspy.ai/learn/optimization/optimizers/ — liste des optimiseurs et guide de choix, lus le 2026-12-20.
- Dépôt de GEPA : https://github.com/gepa-ai/gepa — les chiffres de production du README (Databricks, 90 fois moins cher) sont ceux du projet, non vérifiés.
