---
role: comparatif
nom: Comparatif - Évaluation LLM
categorie: llm/eval
tags: [llm-eval, rag-eval, llm-as-judge]
---

# Comparatif - Évaluation LLM

> On tranche sur : ce qu'on note — la sortie finale ou les étapes internes —, et où ça tourne : une suite de tests en CI, un fichier YAML déclaratif, une app instrumentée, ou un cadre de tâches pour agents. Et d'abord **quoi** : une application entière ([[promptfoo]], [[DeepEval]], [[Giskard]], [[TruLens]]), un RAG ([[Ragas]]), ou un modèle nu ([[EvalScope]], [[lm-evaluation-harness]], [[Inspect AI]]). Deux membres n'ont pas la forme d'un cadre de test : [[ARES]] et [[RAGChecker]] sont des méthodes de mesure de RAG — l'une calibre ses juges par PPI, l'autre attribue l'erreur au niveau claim. Un juge ouvert comme Prometheus-Eval est un modèle, sans fiche ici.

![[Comparatif - Évaluation LLM.base]]

## Ce qui départage

- [[Ragas]] — le spécialiste du **RAG**, et le seul à séparer explicitement la qualité du retrieval de celle de la génération (*context precision/recall* d'un côté, *faithfulness* de l'autre). Ses métriques sont **sans référence** et il génère les jeux de tests depuis les documents : on démarre sans dataset annoté. API 0.x remaniée — épingler la version.
- [[DeepEval]] — le « **pytest des LLM** » : des assertions dans le framework de test Python, donc une régression bloquée avant le merge. C'est aussi le plus large catalogue — 50+ métriques couvrant RAG, agents, tool-use, conversation et sécurité, plus *G-Eval* pour un critère écrit en langage naturel. Juge OpenAI par défaut, remplaçable par un modèle local. Sans compte, pas d'écran de comparaison : des fichiers JSON.
- [[promptfoo]] — **déclaratif** : prompts, fournisseurs, cas et assertions dans un YAML versionné, et `promptfoo eval` rend une matrice de comparaison côte à côte. Il interroge aussi une application entière par HTTP. Son volet **red-teaming** est le plus fourni du lot (injection, jailbreak, fuite), mais hors ligne il ne reste que 25 familles d'attaques sur les 142 fabriquées à la demande. Racheté par OpenAI en mars 2026, licence MIT annoncée maintenue.
- [[TruLens]] — évalue **en instrumentant** : il capture les traces de l'app puis y attache des *feedback functions* qui notent chaque étape interne, pas seulement la sortie. C'est le socle de Snowflake AI Observability ; il trace, mais n'est pas une plateforme de monitoring multi-équipes hébergée.

- [[Inspect AI]] — un cadre de **tâches composables** (dataset, solver, scorer) pensé pour évaluer des modèles et des **agents** : les agents externes comme Claude Code s'y branchent, et le code généré s'exécute dans un sandbox. Il embarque 200+ évaluations prêtes à lancer. Versionnage 0.x — épingler.

- [[EvalScope]] — le seul du lot à mesurer **qualité et charge**, et à organiser des duels de modèles (arène). Il vise un modèle servi : une application derrière sa propre route demande une passerelle ou un adaptateur.
- [[lm-evaluation-harness]] — l'**examen public à l'identique** : le même protocole que tout le monde, donc un score comparable. L'outil pour vérifier une quantification ou refaire un score annoncé, pas pour choisir un modèle métier.
- [[Giskard]] — des **conversations à plusieurs tours** contre n'importe quelle fonction Python, et deux scans qui fabriquent seuls leurs attaques et leurs questions RAG. v3 réécrite en 2026 : ignorer les tutoriels v2 ; Python 3.12 au minimum.

- [[ARES]] — **entraîne ses juges** : de petits modèles affinés sur données synthétiques, puis une correction statistique (PPI) qui donne un **intervalle de confiance**. Le prix est un jeu annoté à la main, au moins 50 exemples. Dernière release PyPI en juillet 2024.
- [[RAGChecker]] — **attribue la faute** : il découpe la réponse en claims et vérifie chacun par entailment, ce qui sépare le retriever (claim recall, context precision) du générateur (fidélité, hallucination, sensibilité au bruit). Il exige une réponse de référence par question. Dernière release PyPI en septembre 2024.

### Ce que les essais ont montré

Banc local, décembre 2026 : 60 questions à réponse chiffrée, un même juge local (Gemma 4 26B quantifié), des verdicts connus.

- **À correcteur égal, l'outil ne change pas le score** : [[promptfoo]], [[DeepEval]], [[EvalScope]], [[Langfuse]] et [[MLflow]] retrouvent les 240 verdicts. On choisit donc sur la façon de travailler.
- **Un juge privé de la bonne réponse ne vaut pas grand-chose** : il laisse passer 7 erreurs sur 14 avec [[Langfuse]], 11 avec [[DeepEval]], 12 avec [[promptfoo]].
- **Sa consigne compte autant que le modèle** : sur les mêmes 120 réponses, 38,3 % puis 92,5 % d'accord avec [[DeepEval]].
- **Pour un chiffre ou une donnée secrète, une règle en code est plus sûre** : un juge a validé cinq fuites d'un numéro de téléphone qu'une ligne `not-contains` a vues.
- **Aucun des trois ([[promptfoo]], [[DeepEval]], [[EvalScope]]) n'envoie seul ses notes vers [[MLflow]]** : un petit script les importe.

## Voir aussi

- [[Choisir le plus petit modèle qui suffit]] — où l'éval se place dans le choix d'un modèle
- [[Comparatif - Dimensionnement et charge LLM]] — taille et charge, ce que l'éval ne mesure pas
- [[Comparatifs]] — le hub qui réunit tous les comparatifs du brain, groupés par domaine.
