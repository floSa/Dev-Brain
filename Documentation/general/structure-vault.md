---
nom: structure-vault
created: 2026-12-23
modified: 2026-12-23
tags: [meta]
---

# Structure du vault et conventions de nommage — le détail

> Sorti de `CLAUDE.md` le 2026-12-23, mot pour mot, pour ne plus être chargé à chaque session.
> `CLAUDE.md` en garde les règles. À lire quand on déplace, renomme ou range des pages.

## Les pages `role: notion` — la mémoire perso de floSa

Ce n'est plus un mode, et **ce n'est plus un dossier non plus** : depuis la clôture du lot 4,
aucun chemin ne dit qu'une page est une notion. Elle est rangée par son domaine, à côté des
briques qui l'implémentent, et `ls` d'un dossier ne les distingue pas. **La frontière est
portée par le champ `role:`, et par lui seul** — c'est la seule chose à lire avant d'écrire
dans une page. Une `role: notion` est ce que floSa a compris et écrit pour lui-même. On y
ajoute volontiers ; on n'y réécrit pas sans qu'il l'ait demandé.

> Conséquence pratique : avant toute modification d'une page de l'arbre, **lire son
> frontmatter**. Une page voisine d'une brique, dans le même dossier, sous le même hub, peut
> être une notion — la règle change, l'emplacement ne le dit pas.

- **Créer** une notion : normal, dès qu'une capture en a besoin. `enrichir-brain` écrit la brique et sa notion du même geste — c'est la ligne « la notion du dossier » de sa table de propagation, pas une incursion.
- **Modifier** une notion existante : sur demande explicite. Sinon, **proposer** la modification et attendre. Un balayage de fin de conversation propose, il ne réécrit pas.
- **Supprimer** une notion : jamais sans accord, comme toute page du vault.

État actuel : les **438** notions (mesuré le 2026-10-19) sont rangées, réparties comme les briques par leur domaine —
« Machine Learning/ » (207), « LLM & IA générative/ » (98), « Statistiques & inférence/ » (46),
« Mathématiques/ » (40), « Data & pipelines/ » (21), « Bases de données/ » (17), « Sécurité/ » (14),
« Signal & audio/ » (6), « DevOps/ » (3), « Observabilité/ » (3), « Outils de développement/ » (18),
« Stockage/ » (1), « Web & API/ » (3). Il n'y a plus de lieu d'attente,
plus de vocabulaire de galaxie, et plus d'exception à « le dossier porte le domaine ».

> Une nuance de méthode qui vaut d'être gardée : cinq notions ont d'abord été **remontées**
> plutôt que déplacées, parce qu'elles appelaient un domaine hors du périmètre du lot qui
> rangeait leur famille. Elles sont descendues dans un second passage, pris **par domaine
> d'accueil**. La règle tient toujours : une page qui appelle un sous-domaine hors périmètre
> se remonte, elle ne se déplace pas — mais le résidu se ferme par un passage dédié, pas en
> laissant une valeur morte traîner dans le vocabulaire.

Écrire une notion :
1. Gabarit `Templates/Concept-Wiki.md`, frontmatter complet (`role: notion`, `categorie:` prise dans le vocabulaire des domaines — le **même** que pour une brique, cf. taxonomie).
2. **Aucun dossier à choisir** : le rangement d'une notion se dérive de sa `categorie:`, comme pour une brique (le kit `AI/scripts/brainkit/` le calcule — `AI/scripts/arbo.py` n'en est que le pont —, `check_arbo.py` le vérifie ; libellés des sous-dossiers et seuil sont dans `brain.yml`). Une nouvelle famille se pose dans `Documentation/general/taxonomie.md`, pas dans l'arborescence.
3. La notion se câble à ses briques dans les deux sens — c'est la règle de propagation, pas une politesse.

Voir `AI/design/brain-v3.md` §2, §3 et §7 pour l'axe rôle / domaine, et `AI/design/brain-v2.md` §5.2 et §6 pour la philosophie d'ensemble des notions.

## Structure du vault (rappel)

**Un dossier par domaine, à la racine, et c'est tout.** Le domaine se dérive de
`categorie:` — personne ne choisit un dossier (le kit `AI/scripts/brainkit/` porte la dérivation — `AI/scripts/arbo.py` n'en est que le pont —,
`check_arbo.py` la vérifie, et depuis le 2026-09-05 **aucune page n'échappe à ce
contrôle** ; libellés des sous-dossiers et seuil sont dans `brain.yml`). Un sous-dossier apparaît dès qu'un sous-domaine
atteint 5 pages, sauf s'il ne laisserait aucune page au niveau du domaine. Tout dossier
porte une page à son nom, `role: hub`, dont la zone `<!-- AUTO -->` est générée depuis le
contenu du dossier.

**Briques et notions cohabitent dans le même dossier.** C'est le point d'arrivée de la v3 :
le dossier porte le **domaine**, `role:` porte ce que la page **est**. Rien dans un chemin
ne dit plus si on lit une brique ou une notion.

```
<20 dossiers de domaine>/    ← l'arbre : Bases de données/, Machine Learning/,
│                              LLM & IA générative/, Data & pipelines/, Stockage/…
├── <Domaine>.md              (role: hub — l'aiguillage du dossier)
├── <Sous-domaine>/           (promu à 5 pages : Vectoriel/, Apprentissage profond/…)
│   ├── <Sous-domaine>.md     (role: hub)
│   ├── <Brique>.md           (role: brique)   <Notion>.md   (role: notion)
│   └── Comparatif - <thème>.md   (role: comparatif)  + Comparatif - <thème>.base (la vue)
├── <Brique>.md               (role: brique)   <Notion>.md   (role: notion)
└── Comparatif - <thème>.md   (role: comparatif)  + Comparatif - <thème>.base (la vue)

Métiers/                     ← 6 hubs transverses, générés depuis `domaines:`
                               (Data Science, Data Engineering, MLOps, ML Engineering,
                               AI Engineering, Infrastructure & Ops) — seul axe qui
                               traverse l'arbre technique

Patterns/                    ← Patterns.md (hub) + Pattern - <nom>.md   (role: pattern)
Rules/                       ← Rules.md    (hub) + Rule - <nom>.md      (role: rule)
                               groupés par `role:` — aucune `categorie:` ne les range

Comparatifs/                 ← Comparatifs.md (hub) et RIEN d'autre : les 79 pages
                               `role: comparatif` restent dans le dossier des briques
                               qu'elles départagent. Ce hub les réunit, il ne les range
                               pas — zone AUTO générée depuis `role:`, lien retour dans
                               le `## Voir aussi` de chaque comparatif

Documentation/               ← gouvernance (tags, taxonomie, thèmes, conventions perso)
├── general/                  (réutilisable : tags.md, taxonomie.md, themes.md, questions-projet.md)
└── perso/                    (conventions.md, archetypes.md, machines.md, obsidian-graph.md, reservoir-v1.md)

Templates/                   ← gabarits (Service-Dev, Outil-Dev, Concept-Wiki, Pattern, Rule)
                               NB : `Dev` et `Wiki` dans ces noms sont un reliquat v2 —
                               les dossiers correspondants n'existent plus
Projects/                    ← log des projets en cours (scaffold, vide pour l'instant)
Home.md                      ← porte d'entrée du vault : l'arbre, les métiers, le reste
Explorer.md + Explorer.base  ← vues pour parcourir : outils au hasard, par rayon, wiki, comparatifs
Autour.base                  ← panneau de droite d'Obsidian : les pages liées à celle qui est ouverte

AI/                          ← TON espace agent
├── design/brain-v3.md        (spec de référence ; brain-v2.md pour ce qui reste vrai)
├── design/v3-arborescence.md (l'arbre page par page, annoté au fil des lots)
├── migration/                (un fichier par lot, avec ses Remontées)
├── index/                    (brain-index.json/.md, liens.md — générés, ne pas éditer à la main)
├── sessions/                 (résumés auto par hook Stop)
├── scripts/                  (scripts Python/uv + PowerShell d'index et d'hygiène)
└── backlog.md / backlog-enrichissement-brain.md

.claude/skills/               ← skills custom réels
├── enrichir-brain/            (capture brique + notion, et la règle de propagation)
├── cloturer-brain/            (clôture : régénère, valide, commit — après TOUTE écriture)
└── planifier-projet/          (cadrage projet — mode projet)
```

**Frontières fermes** — la première se lit sur un **chemin**, la seconde sur un **champ** :
- **L'arbre des domaines**, `Patterns/`, `Rules/`, `Comparatifs/` → modifiables en mode brain seulement (selon `CLAUDE-build.md`). Depuis un projet, **aucune écriture**.
- **Les pages `role: notion`** → création libre en mode brain ; **modification d'une notion existante sur demande explicite** (cf. section dédiée). **Aucun dossier ne les rassemble** : elles sont dispersées dans l'arbre, mêlées aux briques. Cette frontière ne se déduit donc jamais d'un chemin — elle se lit dans le frontmatter, page par page, avant d'écrire.
- **Les zones `<!-- AUTO -->` des hubs**, `Métiers/`, `Comparatifs/`, `AI/index/` → générés par script, ne pas éditer à la main (relancer `AI/scripts/build_index.py`, `build_mocs.py`, `build_bandeau.py`, `build_couleurs.py` puis `build_links.py`). Le **corps** d'un hub, hors zone AUTO, s'écrit à la main.
- `AI/` (hors index/) → ton espace, tu peux y écrire librement.
- `Documentation/` → modifiable en mode brain, toujours avec prudence (c'est la gouvernance du brain).
- `Inbox.md` → modifiable dans les deux modes (écriture par l'utilisateur seulement)

## Conventions de nommage

Le chemin n'est plus à choisir : il se **dérive** de `categorie:`, et `<Dossier>` ci-dessous
désigne le dossier que la dérivation donne (domaine, ou sous-domaine s'il est promu).

| Type | Format |
|------|--------|
| Brique (`role: brique`) | `<Dossier>/<Nom>.md` |
| Hub (`role: hub`) | `<Dossier>/<Dossier>.md` — la page porte le nom de son dossier |
| Comparatif (`role: comparatif`) | `<Dossier>/Comparatif - <thème>.md`, **plus** `<Dossier>/Comparatif - <thème>.base` à côté — la page embarque la vue par `![[Comparatif - <thème>.base]]`. Le dossier se dérive de la `categorie:` de la page, celle qui rassemble le plus de ses membres. La page se clôt par un `## Voir aussi` citant `[[Comparatifs]]` : c'est ce lien retour, et lui seul, qui donne aux 47 une grappe dans le graphe |
| Pattern (`role: pattern`) | `Patterns/Pattern - <nom>.md` |
| Règle (`role: rule`) | `Rules/Rule - <nom>.md` |
| Notion (`role: notion`) | `<Dossier>/<Nom>.md` — **exactement** comme une brique : même dossier, même dérivation. Seul `role:` les distingue |
| **Entrée d'expérience datée** (dans `## Retours` de la fiche concernée, section qui n'existe **que** dans ce cas) | `- YYYY-MM-DD — <symptôme> : <correctif>.` — la date distingue le vécu du piège documenté ; sans date, ce n'est pas un retour mais une borne, qui va en `Écarter si` ou en `Prérequis` |
| **Incident né entre deux briques** | s'inscrit **sous la brique qui a porté le correctif**, une seule fois, les autres briques nommées **en clair** dans la ligne ; la fiche de l'autre brique **ne le mentionne pas** (une entrée dupliquée serait une seconde chose à synchroniser) |

Ces deux dernières conventions remplacent la ligne « Entrée REX » retirée avec le pilier REX (cf. `CLAUDE-build.md`, *Corps de la fiche Service/Outil*).

**Deux axes de rangement, pas un.** Une brique porte `categorie:` (le **domaine** — de
quoi ça parle, 121 valeurs en 20 préfixes, plus 6 sous `skill/*`) *et* `famille:` (la **nature** — ce que c'est, 9
valeurs fermées : `paquet`, `plateforme`, `application`, `cli`, `saas`, `extension`,
`specification`, `modele`, `annuaire`). Ne jamais choisir ces deux valeurs à l'intuition :
`Documentation/general/taxonomie.md` porte un arbre de décision déterministe, questions
fermées en ordre strict. Les deux champs sont des règles dures du validateur et sont indexés.

**Un troisième champ, `role:`**, porte ce que la page **est** : `brique`, `notion`,
`pattern`, `rule`, `hub` et `comparatif` — le dernier né au lot 5, clos le 2026-09-06.
Il a remplacé
`galaxie:` et `type:` au lot 2 de la migration v3 (cf. `AI/design/brain-v3.md` §3) : le
premier ne servait qu'à la couleur du graphe, le second ne décrivait que le dossier d'accueil.
`famille:` reste la nature **technique** d'une brique (est-ce un paquet ou une plateforme ?) ;
`role:` est la nature **éditoriale** de la page (est-ce une brique ou une notion ?). Les deux
ne se recouvrent pas.

Un `role: hub` ne porte **pas** de `categorie:` : un hub ne se range pas, il *est* le
rangement — son domaine est son chemin. `role: pattern` et `role: rule` n'en portent pas
non plus, et c'est délibéré : un pattern enjambe plusieurs domaines par construction, une
règle est transverse par définition. C'est `role:` qui les groupe, dans `Patterns/` et
`Rules/`.

`hosted:` et `scaling:` n'existent que si `famille:` vaut `plateforme`, `saas` ou
`application` — une bibliothèque ne s'héberge pas. `hosted:` est une **liste**
(`[self]`, `[managed]`, `[self, managed]`), jamais un scalaire. `complements:` est le
symétrique d'`alternatives:` : ce qui s'utilise **avec** la brique, quand `alternatives:`
dit ce qui s'utilise **à sa place**.

**Le voisinage d'une page est `ls` de son dossier.** C'est ce que l'arbre achète
(`brain-v3.md` §10) : insérer une brique met à jour le hub du dossier et ses hubs parents
(générés), puis le comparatif, la notion et les briques pairs **du dossier** — plus rien à
deviner à partir des tags.

**Mise à jour d'une page existante** : jamais un patch improvisé. Un champ modifié a des consommateurs (lignes `## Alternatives` des citeurs, la vue `.base` **et** la section « Ce qui départage » de la page de comparatif, zones AUTO des hubs, index) → suivre la *Procédure — mode mise à jour* de `.claude/skills/enrichir-brain/SKILL.md`, qui donne pour chaque champ la liste des consommateurs et la commande de vérification.

**Convention wikilinks** — **nus**, jamais qualifiés par chemin :
- `[[Postgres]]` → la fiche, quel que soit son dossier.
- `[[Postgres|la base]]` → le pipe ne sert qu'à changer le **texte affiché**, jamais à
  porter un chemin.

La convention qualifiée d'avant le lot 3 visait des collisions de nom entre v1 et v2 qui
n'existent plus : le réservoir v1 est hors du vault, et la dernière collision interne —
la brique `hdbscan` contre la notion `HDBSCAN`, que le système de fichiers Windows ne
distingue même pas — est tombée avec le renommage de la notion en
`Clustering hiérarchique par densité`. Obsidian résout un lien nu par nom de fichier.

La raison de tenir le nu : un lien qualifié porte un chemin, donc casse au déplacement.
Le lot 3 a déplacé 682 fichiers sans toucher un seul lien ; les lots 4 à 6 en déplaceront
encore. **Avant de créer une page, vérifier que son nom de fichier est unique dans le
vault, à la casse près** — c'est la seule contrainte que le nu impose, et elle vaut aussi
pour le nom de chaque hub à créer.
