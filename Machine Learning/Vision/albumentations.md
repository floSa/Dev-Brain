---
role: brique
nom: albumentations
alias: [albu, albumentations-team]
pitch: "Bibliothèque d'augmentation d'images rapide — 70+ transformations gérant nativement boîtes, masques et keypoints (détection, segmentation), au-dessus d'OpenCV ; dépôt MIT archivé, la suite est AlbumentationsX (AGPL-3.0 ou licence commerciale)."
categorie: ml/vision
famille: paquet
licence_type: open-source
maturite: deprecated
langage: Python
alternatives: ["[[torchvision]]", "[[Kornia]]"]
complements: ["[[OpenCV]]"]
tags: [computer-vision, data-augmentation, object-detection, segmentation, deep-learning]
url_docs: https://albumentations.ai/docs/
url_repo: https://github.com/albumentations-team/albumentations
---

# albumentations

<!-- AUTO:BANDEAU:START -->
> Bibliothèque d'augmentation d'images rapide — 70+ transformations gérant nativement boîtes, masques et keypoints (détection, segmentation), au-dessus d'OpenCV ; dépôt MIT archivé, la suite est AlbumentationsX (AGPL-3.0 ou licence commerciale).

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Librairie Python | open-source | en bibliothèque, rien à héberger | deprecated | dépôt archivé · 2026-12-07 |
<!-- AUTO:BANDEAU:END -->

## Définition

Bibliothèque d'augmentation d'images, longtemps le défaut de l'écosystème Python :
70+ transformations géométriques et photométriques, déclarées comme un pipeline
(`A.Compose([...])`) avec une probabilité par opération. Sa force distinctive est qu'elle
propage **cohéremment** la transformation aux **cibles** — boîtes englobantes, masques de
segmentation, keypoints — ce qui en fait le défaut pour la détection et la segmentation, pas
seulement pour la classification. Bâtie sur OpenCV et NumPy, elle travaille sur des tableaux
HWC, en CPU et hors du graphe d'autograd.

**Dépôt archivé** : le paquet historique sous licence MIT n'est plus maintenu, et le
développement continue dans **AlbumentationsX**, sous AGPL-3.0 ou licence commerciale.
**Où aller** : [[torchvision]] (`transforms.v2` propage aussi boîtes et masques) ou [[Kornia]]
sur GPU, tous deux sous licence permissive ; AlbumentationsX si l'AGPL-3.0 convient ou si la
licence commerciale est acquise.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Garder un pipeline existant, version épinglée, le temps de migrer | **Tout nouveau projet** : dépôt archivé, plus de correctif → [[torchvision]] ou [[Kornia]] |
| Augmenter un dataset de détection ou de segmentation en gardant boîtes et masques alignés | Le format des boîtes est à déclarer explicitement dans `bbox_params` (`pascal_voc`, `coco`, `yolo`) — un mauvais format décale silencieusement les annotations |
| Pipeline d'augmentation CPU performant dans un `Dataset`/`DataLoader` PyTorch | Le successeur `AlbumentationsX` porte les **mêmes imports** que le paquet historique, sous une licence opposée : la confusion est facile |
| Large catalogue de transformations — météo, distorsions, dropout spatial — déclaré de façon lisible | Rester dans l'écosystème officiel, sans dépendance supplémentaire → [[torchvision]] |
| | Augmenter autre chose que de l'image (texte, audio, tabulaire) : hors périmètre |
| | Augmentation **sur GPU** et **différentiable**, dans le graphe d'autograd → [[Kornia]] |

## Mise en œuvre

- Installation — `uv add albumentations`
- Point d'entrée — un pipeline `A.Compose([...])`, terminé par `ToTensorV2` pour sortir un tenseur PyTorch
- Prérequis — Python, NumPy et OpenCV ; le format des boîtes déclaré dans `bbox_params`
- Exécution — CPU, single-node, dans le `DataLoader` ; rien à héberger
- Coût — MIT pour le paquet `albumentations` historique, qui n'est plus maintenu ; son successeur `AlbumentationsX` est en double licence AGPL-3.0 / commerciale

## Écosystème

### Alternatives

- [[torchvision]] — Bibliothèque vision officielle de PyTorch — datasets, modèles pré-entraînés (backbones CNN et ViT) et transformations d'images (transforms.v2) intégrés au tenseur ; le point de départ d'un projet vision PyTorch.
- [[Kornia]] — Bibliothèque de vision par ordinateur différentiable pour PyTorch — opérations classiques (filtres, géométrie) et augmentations rendues différentiables sur GPU, intégrables dans le graphe d'autograd ; la CV qui se branche dans l'entraînement.

### Compléments

- [[OpenCV]] — Bibliothèque de vision par ordinateur classique de référence — traitement d'images, géométrie, calibration, détection de features et vidéo, cœur C++ optimisé exposé en Python ; le couteau suisse de la CV hors deep learning. — le moteur d'image sur lequel albumentations est bâtie

## Ressources

- Documentation — https://albumentations.ai/docs/
- Dépôt — https://github.com/albumentations-team/albumentations (archivé)
- Dépôt — le successeur : https://github.com/albumentations-team/AlbumentationsX

## Voir aussi

- [[Augmentation d'images]] — la notion qu'albumentations met en œuvre
- [[Comparatif - Détection & segmentation]] — ce qui départage les briques du dossier
- [[Détection d'objets]], [[Segmentation]] — les tâches où la propagation aux cibles compte
- [[PyTorch]] — l'intégration `Dataset` / `DataLoader`
