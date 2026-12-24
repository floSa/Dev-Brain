---
nom: Home
tags: [meta]
---

# DevBrain — Accueil

**Redécouvrir un outil, parcourir par type : [[Explorer]].**

## Domaines migrés en v3

Un dossier par domaine, à la racine ; sa page `role: hub` porte son nom.

- [[Machine Learning]] — 117 briques, 18 sous-domaines : [[Apprentissage profond]], [[Apprentissage par renforcement]], [[Séries temporelles]], [[NLP]], [[Serving]], [[Vision]], [[Suivi d'expériences]], [[Interprétabilité]], [[Tabulaire]], [[Embeddings & encodeurs]], [[Monitoring de modèles]], [[Non supervisé]], [[Détection d'anomalies]], [[Maintenance prédictive]], [[Plateformes data & IA]], [[Recherche d'hyperparamètres]], [[Socle]], [[Évaluation de modèles]]
- [[LLM & IA générative]] — 107 briques, 13 sous-domaines : [[Agents de code]], [[Runtimes]], [[Agents]], [[Fine-tuning]], [[Text-to-SQL]], [[Assistants]], [[Modèles de langage]], [[Mémoire des agents]], [[Observabilité des LLM]], [[Passerelles]], [[RAG & retrieval]], [[Sortie typée]], [[Évaluation]]
- [[Bases de données]] — 72 briques, 6 sous-domaines
- [[Statistiques & inférence]] — 10 briques, 5 sous-domaines
- [[Data & pipelines]] — 90 briques, 10 sous-domaines
- [[Mathématiques]] — 8 briques, 5 sous-domaines
- [[Outils de développement]] — 63 briques, 4 sous-domaines
- [[Signal & audio]] — 3 briques, 1 sous-domaine
- [[Design & diagrammes]] — 12 briques, 1 sous-domaine
- [[Calcul distribué]] — 8 briques
- [[Web & API]] — 10 briques, 1 sous-domaine
- [[Stockage]] — 12 briques
- [[Automatisation no-code]] — 5 briques
- [[Médias]] — 5 briques
- [[Interfaces & apps data]] — 4 briques
- [[Sécurité]] — 25 briques, 3 sous-domaines
- [[Observabilité]] — 13 briques
- [[Réseau]] — 7 briques, 1 sous-domaine : [[Accès distant]]
- [[Documents]] — 2 briques
- [[DevOps]] — 16 briques, 2 sous-domaines

## Métiers — les 6 axes transverses

Le seul axe qui traverse l'arbre technique : il se lit dans le champ `domaines:`.

- [[Data Science]] · [[Data Engineering]] · [[MLOps]] · [[ML Engineering]] · [[AI Engineering]] · [[Infrastructure & Ops]]

> `Infrastructure & Ops` est apparu au lot 4, le 2026-09-05, sans qu'on le décide : `themes.md`
> le déclare depuis le 2026-09-02, mais `build_mocs.py` ne comptait que les pages `Wiki/`, où
> aucune notion ne le portait. Le lot a étendu ce périmètre à l'arbre, et les 3 briques qui le
> portent — [[Sniffnet]], [[croc]], [[osint4all]] — ont matérialisé la page.

## Rangés par `role:` — aucune `categorie:` ne les range

- [[Patterns]] — 10 architectures type, chacune enjambant plusieurs domaines
- [[Rules]] — 14 règles transverses, applicables quelle que soit la stack

## Réunis par `role:` — les comparatifs

- [[Comparatifs]] — 80 comparatifs, groupés par domaine. Eux, une `categorie:` les range :
  chacun reste dans le dossier des briques qu'il départage, et ne déménage pas. Ce hub ne
  contient donc aucune page — il est la seule qui les réunisse toutes.

## Pilotage

- [[brain-index|Index lisible]] — toutes les pages par domaine et par `role:`
- [[liens|Carte des liens]] — tags & liens par page, + sujets à créer
- Gouvernance : `Documentation/general/` (tags, taxonomie, themes)
- Réservoir v1 : [[reservoir-v1|Inventaire v1]] (+ `Archive-v1.zip`)

## Tout est dans l'arbre

La v3 remplace les deux galaxies par un arbre de domaines : la nature d'une page
est portée par `role:`, son domaine par son dossier (cf. `AI/design/brain-v3.md`).
**Le lot 4 est clos depuis le 2026-09-05, et il ne reste rien à côté de l'arbre** :
`Dev/` avait disparu au lot 3, `Wiki/` a suivi — ses 297 notions sont descendues dans
les 20 domaines, ses trois scaffolds vides (`Outils/`, `Workflows/`, `Roadmaps/`) sont
supprimés, et `MOC/` ne porte plus aucune page. Une notion se cherche donc exactement
comme une brique : par le hub de son dossier.

**Plus rien n'est ouvert : la migration v3 est close depuis le 2026-09-06.** Ce qui restait
était du format, pas du rangement — les comparatifs `.base` sont devenus des pages au lot 5,
les 337 fiches sont passées au nouveau gabarit au lot 6, et les dix règles du validateur ont
été durcies ou motivées au lot 8.

## Skills

- `enrichir-brain` — ajouter / compléter un sujet (propose un plan, puis construit)
- `planifier-projet` — cadrer un projet depuis le brain
