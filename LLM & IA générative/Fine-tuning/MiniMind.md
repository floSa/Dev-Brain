---
role: brique
nom: MiniMind
alias: [minimind, jingyaogong minimind]
pitch: "Dépôt pédagogique qui réécrit en PyTorch toute la chaîne d'un LLM d'environ 64 millions de paramètres, du tokenizer au RL, entraînable sur une seule carte 24 Go en quelques heures ; Apache 2.0."
categorie: llm/finetuning
famille: cli
licence_type: open-source
maturite: beta
langage: Python
alternatives: []
complements: []
tags: [fine-tuning, llm, transformers, education]
url_docs: https://jingyaogong.github.io/minimind
url_repo: https://github.com/jingyaogong/minimind
---

# MiniMind

<!-- AUTO:BANDEAU:START -->
<!-- AUTO:BANDEAU:END -->

## Définition

Code **à lire et à relancer** pour comprendre comment un modèle de langage se fabrique : un
Transformer d'environ 64 millions de paramètres, son tokenizer, des jeux de données publiés, puis
le pré-entraînement, l'affinage supervisé, LoRA, DPO, le renforcement (PPO, GRPO) et la
distillation. Les algorithmes sont écrits en PyTorch natif, sans les abstractions des
bibliothèques de fine-tuning. La durée annoncée par l'auteur, environ 2 heures, vaut pour une
époque d'affinage sur une RTX 3090. Le modèle obtenu est un objet d'étude, pas un assistant.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Comprendre chaque étape de l'entraînement d'un LLM en lisant et modifiant le code | Besoin d'un modèle utilisable : à cette taille, prendre un modèle publié → [[Small Language Models]] |
| Essayer une variante d'architecture ou de RL à petit budget | Affiner un modèle existant pour un produit → [[TRL]], [[Unsloth]] ou [[Axolotl]] |
| Suivre un parcours complet, données comprises | Documentation surtout en chinois ; une version anglaise du README existe |

## Mise en œuvre

- Installation — `git clone`, puis les dépendances de `requirements.txt`, dans un environnement à part
- Point d'entrée — les scripts du dossier `trainer/` : `train_pretrain.py`, `train_full_sft.py`, `train_lora.py`, `train_dpo.py`
- Prérequis — un GPU CUDA pour l'entraînement ; l'auteur travaille avec des RTX 3090 de 24 Go et Python 3.10 ; données à télécharger à part
- Exécution — sur une machine, mono ou multi-GPU (`torchrun`) ; poids exportables au format Transformers, servis ensuite par llama.cpp, vLLM ou Ollama
- Coût — gratuit (Apache 2.0) ; l'auteur chiffre à environ 3 yuans la location d'un GPU pour une époque

## Écosystème

## Ressources

- Documentation — https://jingyaogong.github.io/minimind
- Dépôt — https://github.com/jingyaogong/minimind

## Voir aussi

- [[Fine-tuning]] — le hub du dossier
- [[SFT]] — la notion : l'affinage supervisé qu'il implémente
- [[Comparatif - Fine-tuning LLM]] — ce qui départage les outils du dossier
- [[Small Language Models]] — la famille de modèles compacts
