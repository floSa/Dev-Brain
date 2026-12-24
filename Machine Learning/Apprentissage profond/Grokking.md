---
role: notion
nom: Grokking
alias: [généralisation retardée, delayed generalization]
categorie: ml/apprentissage-profond
domaines: [ml-eng, data-sci]
tags: [deep-learning, regularization]
---

# Grokking

## Aperçu

- Un réseau atteint d'abord une précision parfaite sur ses données d'entraînement en les **mémorisant**, avec une généralisation au niveau du hasard ; bien plus tard, en poursuivant l'entraînement, il se met à **généraliser**, parfois parfaitement.
- Le phénomène a été décrit par Power et al. (2022) sur de petits jeux **algorithmiques** (opérations modulaires, compositions) : il contredit le réflexe « la validation stagne et l'entraînement est à 100 %, il n'y a plus rien à attendre ».

## Concepts clés

### Mémoriser puis généraliser
- Deux solutions expliquent les mêmes données d'entraînement. Celle qui mémorise est trouvée vite ; celle qui généralise est apprise plus lentement.
- Power et al. observent aussi que plus le jeu est petit, plus il faut d'optimisation pour généraliser.

### La transition n'est pas un saut
- Nanda et al. (2023) démontent un petit Transformer entraîné à l'addition modulaire : il calcule avec des transformées de Fourier et des identités trigonométriques. Trois phases se mesurent — **mémorisation**, **formation du circuit**, **nettoyage** des composantes mémorisées. La courbe de test monte d'un coup, le mécanisme, lui, se construit progressivement.

### Explications proposées
- **Efficacité des circuits** (Varma et al., 2023) : la solution générale produit des logits plus grands à norme de poids égale ; la pénalité sur les poids finit par la préférer. Les auteurs observent aussi l'inverse, l'*ungrokking* : un réseau qui reperd sa généralisation.
- **Norme des poids** (Liu et al., Omnigrok, 2022) : le décalage entre les courbes de perte d'entraînement et de test selon la norme des poids ; les auteurs parviennent à provoquer le phénomène sur des images, du texte et des molécules, et à le supprimer sur des données algorithmiques.
- **Passage d'un régime paresseux à un régime riche** (Kumar et al., 2023) : le réseau se comporte d'abord comme une méthode à noyau sur ses variables initiales, puis apprend de nouvelles variables. Le grokking apparaît dans leur cas **sans aucune régularisation**.
- Ces explications ne coïncident pas : la régularisation joue un rôle dans les deux premières, la troisième montre qu'elle n'est pas nécessaire.

## En pratique

- **L'arrêt précoce peut couper avant la généralisation** dans les cadres où le phénomène se produit. Il reste le bon réflexe par défaut : le grokking est surtout documenté sur de petits jeux algorithmiques.
- Leviers cités par la littérature : la pénalité sur les poids ([[Régularisation]], *weight decay*), la taille du jeu d'entraînement, l'échelle de l'initialisation et de la sortie.
- Diagnostiquer : tracer les pertes d'entraînement **et** de validation sur un nombre de pas en échelle logarithmique, avec la norme des poids.
- Ne pas confondre avec la **double descente**, où l'erreur de test redescend quand la capacité ou la durée d'entraînement augmente — [[Double descente et généralisation des grands modèles]].

## Approches voisines & alternatives

- [[Double descente et généralisation des grands modèles]] — l'autre généralisation qui contredit la courbe en U classique.
- [[Régularisation]] — la pénalité sur les poids et l'arrêt précoce, les deux réglages que le phénomène met en jeu.
- [[Perceptron et MLP]] — le réseau où la mémorisation et la généralisation se disputent les mêmes paramètres.
- [[Méthodes à noyau]] — le régime « paresseux » de l'explication de Kumar et al.

## Pour aller plus loin

- Power et al. (2022) — *Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets* : https://arxiv.org/abs/2201.02177
- Liu, Michaud, Tegmark (2022) — *Omnigrok: Grokking Beyond Algorithmic Data* : https://arxiv.org/abs/2210.01117
- Nanda et al. (2023) — *Progress measures for grokking via mechanistic interpretability* : https://arxiv.org/abs/2301.05217
- Varma et al. (2023) — *Explaining grokking through circuit efficiency* : https://arxiv.org/abs/2309.02390
- Kumar et al. (2023) — *Grokking as the Transition from Lazy to Rich Training Dynamics* : https://arxiv.org/abs/2310.06110
