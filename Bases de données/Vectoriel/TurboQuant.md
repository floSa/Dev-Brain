---
role: notion
nom: TurboQuant
alias: [turboquant, turbo quantization, quantification TurboQuant]
categorie: database/vecteur
domaines: [data-eng, ai-eng]
tags: [quantization, embeddings, vector-db, ann]
---

# TurboQuant

## Aperçu

- Méthode de **quantification vectorielle** publiée par Google Research et ses coauteurs (Zandieh, Daliri, Hadian, Mirrokni ; arXiv 2025, présentée à ICLR 2026) : coder chaque coordonnée d'un vecteur sur quelques bits au lieu de 32.
- Elle est **sans apprentissage** : aucun dictionnaire n'est calculé sur les données, un vecteur se code dès qu'il arrive. Deux usages visés par les auteurs : la recherche vectorielle et la compression du cache KV d'un LLM.

## Concepts clés

### Rotation aléatoire, puis quantification scalaire
- Le vecteur est d'abord tourné par une rotation aléatoire. L'information se répartit alors entre les coordonnées, qui suivent toutes à peu près la même loi, connue d'avance.
- Un même quantificateur scalaire, optimisé une fois pour cette loi, s'applique ensuite à chaque coordonnée.

### Corriger le biais
- Un quantificateur qui minimise l'erreur de reconstruction **biaise** l'estimation du produit scalaire.
- L'article ajoute une seconde étape : le résidu est codé sur 1 bit (transformation de Johnson-Lindenstrauss quantifiée, QJL), ce qui rend l'estimateur non biaisé.

### Face à la quantification de produit (PQ)
- La PQ apprend ses dictionnaires sur un échantillon (voir [[Index ANN — internes]]) ; TurboQuant non, d'où un temps d'indexation presque nul selon l'article.

## Les maths, simplement

- Avec $b$ bits par coordonnée, un vecteur de dimension $d$ passe de $32d$ bits en `float32` à environ $bd$ bits : facteur $32/b$, soit 8 pour $b = 4$, hors quelques valeurs annexes par vecteur.
- Le résultat théorique annoncé : une distorsion à un petit facteur constant de la borne inférieure, pour toute dimension et tout nombre de bits.

## En pratique

- [[Qdrant]] l'implémente depuis la 1.18 (configuration `turbo`) : 4 bits par défaut, de 8 à 1 bit (8 bits depuis la 1.20), seuls les vecteurs stockés étant compressés, la requête restant en pleine précision. Sa documentation dit étendre l'algorithme pour les embeddings réels, et recommande la quantification scalaire avec la distance de Manhattan.
- Toujours mesurer le rappel sur ses propres embeddings : selon Qdrant, le 4 bits peut faire un peu mieux ou un peu moins bien que la quantification scalaire.
- **Résultats contestés.** Une note de 2026 des auteurs de RaBitQ, méthode antérieure et proche, rapporte que TurboQuant fait moins bien que RaBitQ dans la plupart de leurs tests et que certaines mesures de vitesse et de rappel de l'article n'ont pas pu être reproduites. C'est la partie concurrente qui parle ; rien n'est tranché ici.

## Approches voisines & alternatives

- [[Index ANN — internes]] — PQ et OPQ, les compressions qui apprennent sur les données.
- [[Bases de données vectorielles]] — le concept englobant.
- [[Qdrant]] — la base qui la propose.
- [[Quantification des LLM - GGUF, AWQ, GPTQ]] — quantifier les **poids** d'un modèle, un autre objet que les vecteurs.
- [[ScaNN]] — quantification anisotrope, apprise elle aussi.

## Pour aller plus loin

- Zandieh et al. — *TurboQuant: Online Vector Quantization with Near-optimal Distortion Rate* : https://arxiv.org/abs/2504.19874
- Google Research, billet du 2026-03-24 : https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/
- Qdrant — quantification : https://qdrant.tech/documentation/manage-data/quantization/
- Gao et al. — *Revisiting RaBitQ and TurboQuant* : https://arxiv.org/abs/2604.19528
