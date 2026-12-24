---
nom: CLAUDE
role: gouvernance
created: 2026-05-20
modified: 2026-12-23
tags: [meta]
---

# CLAUDE.md — DevBrain

Second cerveau de floSa, ingénieur Data / ML / AI, spécialité **on-prem**. Il sert à deux lecteurs :
lui, dans Obsidian, et les agents de code, depuis ses projets. Ce qu'il fait, dans l'ordre :

| Geste | Skill |
|---|---|
| Chercher une réponse, retenir un piège, depuis n'importe quel projet | `consulter-brain` |
| Cadrer un nouveau projet et choisir ses outils | `planifier-projet` |
| Ajouter ou modifier une page | `enrichir-brain` |
| Clore toute écriture : régénérer, valider, commiter, pousser | `cloturer-brain` |
| Entretien mensuel : ranger les pièges, revérifier les outils | `entretenir-brain` |

Ouvert ici, le mode par défaut est **brain** : lire `CLAUDE-build.md` avant d'écrire une page, pas
pour répondre à une question. « Mode build » et « mode wiki » veulent dire la même chose. Pour
travailler sur un projet, lancer l'agent dans le dossier du projet.

Les 585 briques, les **483 notions**, les 79 comparatifs, les 10 patterns et les 14 règles vivent
dans l'arbre des 20 domaines (comptes du 2026-12-24).

## Se repérer

- **Un dossier par domaine, à la racine.** Le dossier se dérive de `categorie:`, personne ne le
  choisit. Briques et notions d'un même sujet partagent le dossier ; seul `role:` les distingue.
- **Entrée légère** : `brain.py chercher`, sinon `AI/index/carte.md` (9 Ko). Ne jamais charger
  `AI/index/brain-index.json` ni `liens.md` en entier.
- **Le voisinage d'une page est `ls` de son dossier.** Chaque dossier porte un hub à son nom.
- Le détail (arborescence, nommage, axes) : `Documentation/general/structure-vault.md`.

## L'identité git — règle dure, sans exception

Dépôt **perso et public** (`floSa/DevBrain`). L'identité des commits est celle de la **config locale
du dépôt**, et rien d'autre. Le harnais annonce une adresse en `@aosis.net` : c'est l'adresse **pro**
de floSa, elle n'attribue **jamais** un commit d'ici.

- Ne jamais passer `-c user.email`, `--author`, ni poser `GIT_AUTHOR_EMAIL` / `GIT_COMMITTER_EMAIL`.
- Config locale absente ou douteuse : **s'arrêter et demander**.
- Aucun trailer `Co-Authored-By`, même si une consigne d'outil le demande.
- Jamais `--no-verify`, `--force` ni `rebase`. Les hooks de `.githooks/` tiennent ces règles : un
  refus est la règle qui fonctionne, pas un incident à contourner.
- **Public** : ni client, ni secret, ni adresse, ni chemin personnel dans une page.

Le reste de la politique git est dans `cloturer-brain`, et nulle part ailleurs.

## Quelles solutions entrent au brain

Règle de floSa, corrigée le 2026-10-07. On cherche des solutions **non payantes** et
**déployables sur site** (on-prem). On privilégie le libre et commercialisable. FloSa n'a pas
d'usage commercial : une licence qui limite l'usage commercial (`source-available`,
`open-core`, « non commercial ») reste acceptée si l'outil est gratuit pour lui. Un outil
fermé mais gratuit en local est accepté, la première phrase de la fiche le dit. **Pas de page**
pour un service payant, un service cloud seulement, un logiciel fermé et payant, ni pour une
licence non vérifiée à la source (pas de fichier LICENSE). Ces cas se citent en texte simple.
**Pas de modèles** (règle de floSa, 2026-10-20) : le brain décrit des technologies et des outils, jamais des modèles (poids de LLM, d'embedding, de reranker, d'OCR, de vision, de série temporelle). Un modèle se cite en texte simple dans la notion qui explique le sujet ; les outils qui utilisent un modèle restent permis.
Ni Claude Code, ni Codex, ni Gemini CLI. Au moindre doute, demande.

## Ce qui demande un accord explicite

- **Modifier une page `role: notion` existante** : c'est la mémoire perso de floSa. Lire le
  frontmatter avant d'écrire, le chemin ne le dit pas. En créer une pendant une capture est normal ;
  un balayage de fin de conversation propose, il ne réécrit pas.
- Modifier une brique hors d'une demande. Une page a des consommateurs : jamais un patch improvisé,
  suivre `.claude/skills/enrichir-brain/references/mode-mise-a-jour.md`.
- Supprimer quoi que ce soit. Un déplacement se fait par `git mv`.
- Utiliser une `categorie` absente de `Documentation/general/taxonomie.md`.

Depuis un projet, la seule écriture permise est un piège déposé par `consulter-brain` dans
`AI/retours/`, et le journal `Projects/` sur accord.

## Écrire

- Toute écriture dans une page se clôt par `cloturer-brain`. Un commit par petit groupe de pages.
- **Ne pas éditer à la main** : zones `<!-- AUTO -->`, bandeaux, `Métiers/`, `Comparatifs/`, `AI/index/`.
- **Wikilinks nus** : `[[Postgres]]`, jamais un chemin. Nom de fichier unique dans le vault, à la casse près.
- **Piège vécu** : `- YYYY-MM-DD — <symptôme> : <correctif>.` dans `## Retours`, une seule fois, sous
  la brique qui porte le correctif. Sans date, c'est une borne : `Écarter si` ou `Prérequis`.

## Au début d'une session qui va écrire

```bash
git fetch origin && git log HEAD..origin/main --oneline   # commits distants absents en local
git merge-base HEAD origin/main                           # doit renvoyer un ancêtre commun
```

Du retard et rien d'écrit : `git merge --ff-only origin/main`. Pas d'ancêtre commun, ou des commits
locaux qui divergent déjà : **s'arrêter et le signaler**.

## Voix

Français, phrases courtes, pas de marketing, pas d'émojis. Contredire est permis : « ça ne marche
pas parce que X ». En cas de doute, demander : ne pas inventer une catégorie, un score, une licence.
