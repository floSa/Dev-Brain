---
role: notion
nom: Choisir le plus petit modèle qui suffit
alias: [plus petit modèle qui suffit, choisir un modèle, sélection de modèle LLM, dimensionner un modèle pour une application]
categorie: llm/eval
domaines: [ai-eng, mlops]
tags: [llm-eval, hardware-sizing, benchmark, local-llm]
---

# Choisir le plus petit modèle qui suffit

## Aperçu

- La question n'est pas « quel est le meilleur modèle » mais « quel est le **moins cher** qui passe mes exigences ».
- Quatre étapes, dans cet ordre : **taille**, **qualité**, **charge**, **suivi**. Chacune élimine des candidats avant la suivante, plus coûteuse.
- Le besoin s'écrit **avant** la mesure : note minimale, délai maximal, nombre d'utilisateurs. Fixé après, le seuil s'ajuste au gagnant.

## Concepts clés

### 1. Taille — ce qui tient
- Une machine, un contexte, une quantification : la liste des candidats possibles.
- Se calcule, sans rien télécharger. Le contexte compte autant que les poids → [[Dimensionner la mémoire d'un serveur LLM]].

### 2. Qualité — ce qui suffit
- Un jeu de questions **du métier**, avec réponses attendues, identique pour tous les candidats.
- On teste l'**application entière** (consigne, documents, outils), pas le modèle nu : un bon modèle mal branché échoue.
- Un modèle de référence, plus gros, donne le plafond atteignable. S'il échoue aussi, le problème n'est pas la taille.

### 3. Charge — ce qui sert tout le monde
- Le modèle retenu tient-il le nombre d'utilisateurs simultanés sous le délai fixé ?
- Se mesure sur le vrai serveur, avec des longueurs de texte réalistes → [[Mesurer une latence]].
- **Tester le modèle seul ne dit pas combien de personnes l'application tient.** Une question y déclenche plusieurs appels et bien plus de texte lu. Exemple (banc local, décembre 2026, une machine, 20 questions par palier, 95 % des réponses en 30 s) : au moins 8 demandes simultanées pour chacun des trois modèles seuls (réponses de 200 jetons), 1, 4 et 1 pour l'application entière.

### 4. Suivi — ce qui reste vrai
- Traces, coût et note sur le trafic réel ; chaque échec constaté rejoint le jeu de questions.
- Un nouveau modèle ou une nouvelle consigne repasse par l'étape 2.

### Quel outil à chaque étape

| Étape | Question | Outils |
|---|---|---|
| Taille | Quels modèles tiennent sur cette machine ? | [[llmfit]], [[whichllm]] |
| Taille | Ce fichier GGUF tient-il, à ce contexte ? | [[gguf-parser]] |
| Qualité | L'application répond-elle bien avec ce modèle ? | [[promptfoo]], [[DeepEval]], [[Giskard]] |
| Qualité | La recherche documentaire ou la réponse est-elle en cause ? | [[Ragas]] |
| Qualité | Quel modèle nu l'emporte sur mes questions ? | [[EvalScope]], [[Inspect AI]] |
| Qualité | La quantification a-t-elle dégradé le modèle ? | [[lm-evaluation-harness]] |
| Charge | Combien d'utilisateurs avant de ralentir ? | [[GuideLLM]], [[AIPerf]], [[EvalScope]] |
| Suivi | Que se passe-t-il en production, à quel coût ? | [[Langfuse]], [[MLflow]], [[Opik]] |

## Les maths, simplement

- **Combien de requêtes simultanées ?** Loi de Little : $N = \lambda \times W$, où $\lambda$ est le nombre de demandes par seconde et $W$ la durée d'une réponse. 40 personnes qui posent une question toutes les 2 minutes, avec 12 s par réponse : $N = \frac{40}{120} \times 12 = 4$. Le serveur doit tenir 4 requêtes en parallèle en moyenne, pas 40 ; prévoir une marge pour les pointes.
- **Le petit modèle est-il vraiment aussi bon ?** Comparer question par question : $d_i$ vaut $+1$ si seul le petit réussit, $-1$ si seul le gros réussit, $0$ sinon. L'incertitude sur l'écart moyen est $\pm 1{,}96\,\sqrt{\mathrm{Var}(d)/n}$.
- Exemple : 100 questions, le gros réussit seul 12 fois, le petit seul 8 fois. Écart de 4 points, incertitude de **± 9 points** : ce jeu ne permet pas de conclure. Il faut plus de questions, pas une décimale de plus.
- **Règle de décision** : garder le petit si le **bas** de l'intervalle reste au-dessus de la perte jugée acceptable.

## En pratique

- Partir de deux ou trois tailles éloignées, pas de dix modèles voisins : on cherche le palier où la note cesse de monter.
- Élargir vers le haut seulement si tous échouent, après avoir relu les échecs : une consigne ou une recherche documentaire corrigée coûte moins qu'un modèle deux fois plus gros.
- Répéter chaque question plusieurs fois : une réponse varie d'un essai à l'autre.
- Le juge n'est ni un candidat ni un modèle de la même famille ; l'étalonner d'abord sur des réponses au verdict connu → [[LLM-as-judge]].
- Comparer à **configuration complète** égale : même quantification, même contexte, même serveur que la production. Un modèle essayé par API en pleine précision n'est pas celui qui tournera quantifié sur le poste.
- Un classement public sert à dresser la liste de départ, jamais à trancher → [[Lire un score publié]].
- Compter le coût par **tâche réussie**, essais ratés compris → [[Tarif catalogue contre coût par tâche]].
- Surveiller la licence dès l'étape 1 → [[Licences de modèles open weights]].

## Approches voisines & alternatives

- [[Routing and cascading]] — ne pas choisir : un petit modèle d'abord, un gros si la réponse ne suffit pas.
- [[Small Language Models]] — ce que les petits modèles savent et ne savent pas faire.
- [[Quantification des LLM - GGUF, AWQ, GPTQ]] — réduire le même modèle plutôt qu'en prendre un plus petit.
- [[Fine-tuning]] — spécialiser un petit modèle quand il échoue de peu sur une tâche étroite.
- [[Comparatif - Dimensionnement et charge LLM]] · [[Comparatif - Évaluation LLM]] · [[Comparatif - Observabilité LLM]] — départager les outils de chaque étape.

## Pour aller plus loin

- Miller (2024) — *Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations* — https://arxiv.org/abs/2411.00640
- Little (1961) — *A Proof for the Queuing Formula: L = λW*, Operations Research 9, p. 383-387 — https://doi.org/10.1287/opre.9.3.383
- Chen, Zaharia, Zou (2023) — *FrugalGPT* (cascade de modèles pour réduire le coût) — https://arxiv.org/abs/2305.05176
