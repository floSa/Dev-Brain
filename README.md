# DevBrain

**Ma mémoire technique personnelle : un vault Obsidian versionné, lisible par moi comme par un agent IA, pour ne plus jamais rechoisir un outil ou refaire une erreur déjà loguée.**

![Obsidian](https://img.shields.io/badge/Obsidian-vault-7C3AED?logo=obsidian&logoColor=white) ![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white) ![uv](https://img.shields.io/badge/uv-package_manager-DE5FE9?logo=uv&logoColor=white) ![Claude Code](https://img.shields.io/badge/Claude_Code-agent-D97757) 

<p align="center">
  <img src="docs/img/obsidian_graph_optimized.gif" alt="Vue du graphe Obsidian DevBrain" width="100%" />
</p>

DevBrain est ma mémoire technique personnelle pour mes projets de dev (data science, data engineering, MLOps, ML/AI engineering). C'est un vault Obsidian versionné dans ce repo : des fiches structurées sur les outils, frameworks, patterns et retours d'expérience que j'utilise, écrites pour être lues aussi bien par moi que par un agent IA. Le but : ne plus jamais rechoisir une base vectorielle ou refaire une erreur déjà loguée — le brain garde la mémoire, le projet suivant en profite directement.

Il est fait pour être utilisé avec [Claude Code](https://docs.claude.com/en/docs/claude-code), qui le lit et l'enrichit à travers cinq skills : `consulter-brain` pour chercher et retenir un piège, `planifier-projet` pour cadrer un projet, `enrichir-brain` pour ajouter une page, `cloturer-brain` pour clore une écriture, `entretenir-brain` pour l'entretien mensuel.

## Installer

Deux choses, pas plus :

1. **Le vault** : cloner ce repo et l'ouvrir comme coffre Obsidian (+ 4 plugins : Local REST API, Templater, Dataview, File Hider).
2. **Les skills** : rien à faire dans le vault, ils sont dans `.claude/skills/`. Pour les avoir dans tous les projets et tous les agents (Claude Code, Antigravity, OpenCode) : « mets à jour mes projets ».

```bash
git clone https://github.com/floSa/DevBrain.git ~/DevBrain
```

**Guide pas à pas complet (avec captures d'écran) :** [INSTALL.md](INSTALL.md).

**Une fois installé**, trois guides d'usage :

| Guide | Pour quoi |
|---|---|
| [Manuel d'utilisateur](docs/manuel-utilisateur.md) | ce que tu as sous les yeux : les six rôles, la dérivation du chemin, comment lire une fiche et un comparatif |
| [Se repérer dans Obsidian](docs/guide-obsidian.md) | les trois zones de la fenêtre, les couleurs, comment retrouver un outil oublié |
| [Enrichir le brain](docs/guide-enrichissement.md) | ajouter une techno, et ce que ça déclenche autour — une page ne s'ajoute jamais seule |
| [S'en servir depuis un projet](docs/guide-projet.md) | contraindre l'IA qui code avec ce que tu as déjà évalué |

Pré-requis : Obsidian, Git, Node.js ≥ 18, Python ≥ 3.10, [`uv`](https://docs.astral.sh/uv/), Claude Code.

## Comment on l'alimente, comment on l'utilise

| | |
|---|---|
| **L'alimenter** | "ajoute Qdrant au brain", "documente le concept RAG" → le skill `enrichir-brain` crée/complète la page dans le dossier que sa `categorie:` donne — brique et notion du même sujet y vivent côte à côte —, câble les liens, régénère l'index. |
| **L'utiliser depuis un projet** | "que dit le brain sur le chunking ?" → `consulter-brain`. Nouveau projet → `planifier-projet`. Projet existant : copier le bloc de `CLAUDE-project.md` |
| **Retenir un piège** | "note ce piège" → `consulter-brain` le dépose dans `AI/retours/` ; `entretenir-brain` le range dans la section `## Retours` de la fiche |
| **L'entretenir** | "entretiens le brain", une fois par mois → `entretenir-brain` : pièges rangés, outils revérifiés, fiches périmées signalées |

## Ce que contient le brain

| | |
|---|---|
| **L'arbre** | 20 dossiers de domaine à la racine — 570 briques, 477 notions, 79 comparatifs, et une page hub par dossier |
| **Hors de l'arbre** | `Métiers/` (6 hubs transverses, générés depuis `domaines:`), `Patterns/` et `Rules/`, groupés par `role:` — aucune `categorie:` ne les range. Plus `Comparatifs/`, qui ne porte **que son hub** : il réunit les 47 comparatifs restés, eux, dans l'arbre |
| **Skills** | `enrichir-brain` (capture), `cloturer-brain` (clôture + politique git), `planifier-projet` (cadrage) |
| **Rangement** | trois axes : `role:` ce que la page **est**, `categorie:` son **domaine** (qui donne son dossier), `famille:` la **nature technique** d'une brique — arbres de décision dans `Documentation/general/taxonomie.md` |
| **Garde-fous** | `check_brain.py` (le contenu) et `check_arbo.py` (le rangement), tous deux à passer au vert avant tout commit |

## Structure

```
DevBrain/
├── CLAUDE.md, CLAUDE-build.md, CLAUDE-project.md   ← contexte Claude Code (routeur + modes)
├── INSTALL.md / CONTRIBUTING.md / CHANGELOG.md      ← docs méta
│
├── <20 dossiers de domaine>/     ← l'arbre : Bases de données/, Machine Learning/,
│   │                               LLM & IA générative/, Data & pipelines/, Stockage/…
│   ├── <Domaine>.md              (role: hub — zone <!-- AUTO --> générée)
│   ├── <Sous-domaine>/           (promu à 5 pages, avec son propre hub)
│   ├── <Brique>.md               (role: brique)  <Notion>.md  (role: notion)
│   └── Comparatif - <thème>.base
│
├── Métiers/                      ← 6 hubs transverses, générés depuis `domaines:`
├── Patterns/                     ← Pattern - <nom>.md   (role: pattern)
├── Rules/                        ← Rule - <nom>.md      (role: rule)
├── Comparatifs/                  ← Comparatifs.md (role: hub) et rien d'autre :
│                                   il réunit les 47 comparatifs de l'arbre
├── Documentation/                ← gouvernance (tags, taxonomie, conventions perso)
├── Templates/                    ← gabarits Templater
├── Projects/                     ← log des projets en cours (scaffold, vide)
├── AI/                           ← espace agent (design, index généré, sessions, scripts)
└── .claude/skills/               ← consulter-, planifier-projet, enrichir-, cloturer-, entretenir-brain
```

## Conventions clés

- **Wikilinks nus, jamais qualifiés par chemin** : `[[Postgres]]`. Un lien qualifié casse au déplacement — le lot 3 a déplacé 682 fichiers sans en toucher un seul. Le pipe ne sert qu'à changer le texte affiché (`[[Postgres|la base]]`).
- **Frontmatter dense sur chaque brique** (`role`, `pitch`, `categorie`, `famille`, `licence_type`, `maturite`, `alternatives`, `complements`, `tags`…) — sert d'index plat pour Claude, sans avoir à charger le contenu.
- **Trois niveaux de règle** : `must` (bloquant), `should` (par défaut, écarts signalés), `nice-to-have` (si possible).

## Contribution

Dépôt public : rien de privé dans une page. Voir [CONTRIBUTING.md](CONTRIBUTING.md) pour l'anatomie du repo et les règles de modification par dossier.

## Licence

MIT — voir `LICENSE`.

## Crédits

- [Andrej Karpathy — LLM Wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
- [Steph Ango (kepano) — Obsidian Skills](https://github.com/kepano/obsidian-skills)
- Ian Sinnott, MarkusPfundstein, et la communauté Obsidian + Claude Code
