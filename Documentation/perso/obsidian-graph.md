---
nom: obsidian-graph
created: 2026-06-04
modified: 2026-06-09
tags: [meta, perso, obsidian]
---

# Explorer le brain dans Obsidian

## 0. L'installation qui marche (2026-12-24, Obsidian 1.16, aucun plugin)

- **Gauche — l'arborescence en couleurs.** Réglages → Apparence → Extraits CSS → activer `roles`. Bleu = outil, vert = wiki, rouge = comparatif, orange = hub, barré = abandonné. La liste est générée par `AI/scripts/build_couleurs.py`.
- **Centre — la page.** Pour redécouvrir : [[Explorer]].
- **Droite — `Autour.base`**, glissé dans le panneau latéral : la liste des pages liées à celle du centre, avec leur résumé. Elle suit la page ouverte. Deux vues : *Pages liées*, *Même dossier*.
- **Droite, dessous — le graphe local** (commande « Ouvrir le graphe local »), à la place du graphe global. Ses groupes de couleurs sont vides au départ : il ne reprend pas ceux du graphe global.

Le graphe global sert à voir la forme du brain, pas à y chercher une page.

But : naviguer du général au précis (domaine → sous-domaine → fiche), et repérer les niveaux à la couleur.

## 1. Code couleur du graphe

Depuis le lot 2 de la migration v3, la couleur se lit sur `role:` — le champ qui porte la
**nature** de la page. `galaxie:` a été supprimé : il ne servait qu'à ça, et il le faisait
moins bien (il ne distinguait ni un hub d'une notion, ni un comparatif d'une brique).

| Élément | `role:` | Requête | Couleur |
|---------|---------|---------|---------|
| **Métiers** transverses (Data Science, ML Eng, AI Eng, MLOps, Data Eng) | `hub` | `path:Métiers/` | 🟡 or |
| **Hubs** — la page d'un dossier, l'aiguillage | `hub` | `["role":"hub"]` | 🟠 orange |
| **Briques** — ce qu'on déploie ou importe | `brique` | `["role":"brique"]` | 🔵 bleu |
| **Notions** — ce qu'il faut comprendre | `notion` | `["role":"notion"]` | 🟢 vert |
| **Comparatifs** — ce qui départage plusieurs briques | `comparatif` | `["role":"comparatif"]` | 🔴 rouge |
| **Patterns** et **Rules** | `pattern`, `rule` | `["role":"pattern"] OR ["role":"rule"]` | ⚪ gris |

Le bleu et le vert sont **exactement** ceux des anciennes galaxies `dev` et `wiki` : ce sont
les mêmes pages, elles ne changent que de nom de champ.

L'ordre des règles compte : `path:Métiers/` passe **avant** la règle `hub`, sinon les cinq
axes métier prendraient l'orange des hubs — ce sont eux aussi des `role: hub`.

**Les six règles colorent, il n'y en a plus une seule en attente.** `hub` est né au lot 3
avec l'arborescence ; `comparatif` est né au **lot 5**, le 2026-09-05, quand les `.base` sont
devenus des pages — la règle posée d'avance a coloré le jour même, sans qu'on y retouche.
La béquille `path:MOC/` de la règle `hub` est **retirée** : `MOC/` n'existe plus depuis la
clôture du lot 4, et un `path:` qui ne désigne rien fait grossir la requête sans rien y
ajouter.

Ce que le rouge des comparatifs rend visible, et qui n'était pas visible avant : un `.base`
n'a **ni frontmatter ni corps**, donc ni couleur ni lien sortant. Les 47 comparatifs étaient
47 nœuds gris en cul-de-sac — 44 cités, aucun ne citant. Une page de comparatif cite ses
membres : le nœud rouge est **relié** au bleu de chaque brique qu'il départage, dans les deux
sens.

> **La couleur rend visible ; elle ne rassemble pas.** Reliés à leurs seuls membres, les 47
> nœuds rouges restaient dispersés dans les treize grappes de domaine — on les repérait un par
> un, on ne les voyait jamais ensemble. C'est ce qu'a corrigé le hub [[Comparatifs]] : il les
> cite tous, chacun le cite en retour, et la grappe existe. Voir §2.

Bloc exact (clé `colorGroups` de `.obsidian/graph.json`) :

```json
"colorGroups": [
  { "query": "path:Comparatifs/",          "color": { "a": 1, "rgb": 15680580 } },
  { "query": "path:Métiers/",              "color": { "a": 1, "rgb": 16766011 } },
  { "query": "[\"role\":\"hub\"]",             "color": { "a": 1, "rgb": 16749099 } },
  { "query": "[\"role\":\"brique\"]",        "color": { "a": 1, "rgb": 4271325 } },
  { "query": "[\"role\":\"notion\"]",        "color": { "a": 1, "rgb": 8042496 } },
  { "query": "[\"role\":\"comparatif\"]",    "color": { "a": 1, "rgb": 15680580 } },
  { "query": "[\"role\":\"pattern\"] OR [\"role\":\"rule\"]", "color": { "a": 1, "rgb": 9741240 } }
]
```

Vérification des entiers : `16766011` = `#FFD43B` (or) · `16749099` = `#FF922B` (orange) ·
`4271325` = `#412CDD` (indigo, ex-`galaxie: dev`) · `8042496` = `#7AB800` (vert olive,
ex-`galaxie: wiki`) · `15680580` = `#EF4444` (rouge) · `9741240` = `#94A3B8` (gris).

**Le hub `Comparatifs/` prend le rouge des comparatifs, pas l'orange des hubs.** La règle
`path:Comparatifs/` est placée **en tête**, avant `["role":"hub"]`, pour cette raison :
il ne s'agit pas d'un aiguillage de dossier parmi d'autres, c'est le point de ralliement
des 47 comparatifs. En orange il se confondait avec les 46 hubs de l'arbre et devenait
introuvable à l'œil — arbitrage du 2026-09-06.

Deux règles de l'ancien bloc ont été **retirées**, et non transposées :

- `path:AI/skills/` — ce dossier n'existe plus, les skills vivent sous `.claude/skills/`.
  Or Obsidian **n'indexe aucun dossier commençant par un point** : la règle ne pouvait pas
  fonctionner sous son nouveau chemin. Son entier valait de surcroît `14701138` = `#E05252`,
  un rouge — il serait entré en collision frontale avec celui des comparatifs.
- `["galaxie":"meta"]` — le champ n'existe plus. Les pages de gouvernance (`Documentation/`,
  `AI/`) sont déjà hors du graphe par `userIgnoreFilters` (cf. lot 0).

Une troisième l'a été au **lot 5** : `path:MOC/`, greffée sur la règle `hub` tant que les
MOC générées tenaient ce rôle. Le dossier est mort à la clôture du lot 4.

> **Un `.base` ne se colore pas, et ce n'est pas un oubli.** Les 47 fichiers `.base` restent
> à côté de leur page comme moteur de tableau. Aucune requête `colorGroups` ne peut les
> atteindre : un `.base` n'a pas de frontmatter, donc pas de `role:`. Ils apparaissent au
> graphe dans la couleur par défaut, tenus par l'unique arête de l'embed `![[X.base]]` de
> leur page. C'est le comportement voulu — la page est le nœud qui compte.

> ⚠️ `.obsidian/graph.json` est **gitignoré** → cette config est **locale par machine**, pas
> versionnée. Ce tableau est donc la **seule** source de vérité des couleurs du graphe : à
> réappliquer à la main sur chaque poste. L'extrait CSS `.obsidian/snippets/roles.css`, lui,
> est versionné — il colore l'explorateur, les onglets et le badge de propriété, pas le graphe.

### Ce que le graphe ne montre pas — le filtre `search` (2026-10-02)

Un nœud sans couleur ou sans lien est un bruit, pas une information. Le graphe global masque donc
tout ce qui n'est pas une page de contenu, par la clé `search` de `.obsidian/graph.json` :

```
-path:AI/ -path:Documentation/ -path:Templates/ -path:Projects/ -path:docs/ -path:.claude/ -path:.base
-file:CHANGELOG -file:INSTALL -file:README -file:CONTRIBUTING -file:CLAUDE -file:Inbox
```

| Masqué | Pourquoi |
|---|---|
| `*.base` (`path:.base`) | Une vue de comparatif n'a **ni frontmatter ni corps** : donc ni rôle, ni couleur, un seul lien (la page du comparatif qui l'embarque). C'est la page `role: comparatif`, en rouge, qui représente le comparatif ; le `.base` n'est que sa vue |
| `Templates/` | Cinq gabarits portent un `role:` (ils colorent) mais n'ont aucun lien : cinq nœuds isolés qui imitent des pages |
| `AI/`, `Documentation/`, `.claude/`, `docs/`, `Projects/` | Gouvernance, migration, journaux de session, rapports : environ 45 pages sans rôle dont 28 sans aucun lien |
| fichiers racine (`CHANGELOG`, `INSTALL`, `README`, `CONTRIBUTING`, `CLAUDE*`, `Inbox`) | Même raison |

**Rien n'est supprimé** : le filtre ne touche que l'affichage. `Home.md` reste visible, c'est la porte
d'entrée (il cite les hubs).

**Gris voulu** : les `Rule - …` (par exemple `Rule - Config typée`) et les `Pattern - …` portent
`role: rule` ou `role: pattern`, qui partagent la dernière règle de couleur (gris). Un nœud gris qui
porte un de ces deux rôles est normal ; un nœud gris qui n'en porte aucun est un défaut à corriger.

**Contrôle** (mesuré le 2026-10-02 sur les 1011 pages de contenu) : aucune page `brique`, `notion`,
`hub`, `comparatif`, `pattern` ou `rule` n'est sans lien entrant, sans lien sortant ou isolée, hors les
cinq gabarits de `Templates/`. `.obsidian/graph.json` est **versionné** depuis le 2026-10-02 (il était ignoré par git, et un `git pull`
ne rapportait donc ni les couleurs ni le filtre sur un autre poste). Après un `git pull`, fermer puis rouvrir
le graphe pour qu'Obsidian relise le fichier. Les clés `scale` et `close` changent à chaque ouverture du graphe :
un `git status` qui montre ce seul fichier modifié n'est pas une régression.

## 2. Hiérarchie de navigation (MOC)

Les pages hub sont générées par `AI/scripts/build_mocs.py` sur 2 étages — il y en avait 3 jusqu'au 2026-09-05 :
- **`Métiers/`** — un par axe métier (`data-sci`…). Pointe vers les **sous-hubs**, pas vers les ~100 feuilles.
- ~~**`MOC/Concepts/`**~~ — **étage mort le 2026-09-05.** Il portait un hub par sous-domaine de concept tant que les notions vivaient sous `Wiki/` ; le lot 4 l'a vidé famille par famille, et la dixième et dernière (`Machine learning (notions)`) est tombée avec les 67 `concept/ml`. `MOC/` ne porte plus aucune page. La navigation vers une notion passe désormais par le hub de son dossier, comme pour une brique.
- **les hubs de l'arbre** — un par dossier de domaine et de sous-domaine (`Bases de données`, `Machine Learning`…), zone `AUTO` remplie depuis le contenu du dossier. Ils ont remplacé `MOC/Categories/`, vide depuis le lot 3.

Résultat : `Data Science` → `Machine Learning` → `Non supervisé` → feuilles. On descend par étages au lieu de noyer l'écran. Il ne reste que **deux** étages depuis le 2026-09-05 — `Métiers/` et les hubs de l'arbre — et c'est l'état visé : le troisième n'existait que parce que les notions vivaient dans une galaxie séparée.

### Les deux hubs qui ne sont pas un étage

Deux pages `role: hub` ne descendent de rien et ne mènent à rien de plus bas : elles
**traversent** l'arbre au lieu de l'ordonner. Ce ne sont pas des étages de navigation, mais
des grappes de graphe, et c'est leur seule raison d'être.

- **`Métiers/`** est le premier, par son champ `domaines:` — il est aussi le premier étage
  ci-dessus, parce qu'il pointe vers les sous-hubs et non vers les feuilles.
- **`Comparatifs/`** est le second, né le 2026-09-06, et son périmètre est un **rôle**. Le
  dossier ne porte que sa page : les 47 comparatifs restent dans le dossier des briques
  qu'ils départagent — c'est ce qui les rend trouvables par `ls`, et la règle de propagation
  en dépend. Le hub cite les 47 ; les 47 le citent en retour, dans leur section
  `## Voir aussi`. **C'est le lien retour qui fait la grappe** : sans lui, le hub serait un
  nœud qui pointe et vers lequel personne ne pointe — la dispersion des rouges resterait
  entière, avec une page de plus.

Ces deux-là n'ont pas de zone AUTO remplie par `zone_hub()`, qui lit un **dossier** : chacun
a sa boucle dans `build_mocs.py`.

## 3. Se balader en profondeur (graphe local)

1. Ouvre une note → clic droit → **« Ouvrir la vue graphique autour du fichier courant »** (= graphe **local**).
2. **Ancre ce panneau à droite** (glisse l'onglet) : page à gauche, graphe à droite. Il **suit la note active**.
3. Roue ⚙️ → curseur **Profondeur** (1 = enfants directs, 2+ = plus loin).
4. Navigation : **clic sur un nœud** = la page s'ouvre à gauche **et** le même graphe se re-centre dessus (on descend). **`Alt+←`** = on remonte.

## 4. Couleurs dans le graphe LOCAL (plugin)

Le graphe **local n'hérite pas** des couleurs du global (config séparée). Solution : plugin communautaire **« Sync Graph Settings »** (xallt).
- Installé + activé.
- Avec un graphe local actif : `Ctrl+P` → **« Sync Graph Groups Settings to Local Graph »** → applique les couleurs du global.
- À relancer pour un nouveau graphe local (assigner un raccourci clavier pour aller vite). Avec le panneau **ancré** (§3), une seule synchro suffit tant qu'il reste ouvert.

## 5. Bruit CRLF (git)

`git config core.autocrlf true` est posé sur le repo → Obsidian peut écrire en CRLF sans que git le voie comme une modification. Évite les faux « fichiers modifiés » qui bloquaient les `git pull`/FF.
