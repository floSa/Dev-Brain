# enrichir-brain — modifier une page existante

> Suite de `../SKILL.md`, à lire seulement dans ce cas. Texte déplacé tel quel le 2026-12-23.

## Procédure — mode mise à jour

Déclencheurs : « enrichis la fiche X depuis cet article », « le pitch de X a changé »,
« X est abandonné », « reclasse X en `<catégorie>` », un renommage, une suppression — et
l'étape 2 de la procédure ciblée quand la page existe déjà. `CLAUDE-build.md` (workflow
général, point 5) renvoie ici.

**Règle d'or** : une modification de champ n'est pas finie quand la page est enregistrée.
Elle est finie quand ses **consommateurs** sont à jour et que la **commande de vérification**
de la table ci-dessous ne renvoie plus aucun écart. Une page qui existe a des consommateurs ;
une page qu'on crée n'en a pas. C'est toute la différence avec la procédure ciblée.

**La règle de propagation s'applique ici aussi, et elle borne le travail** : un champ modifié
se propage **au dossier de la page**, pas au vault entier. Le rayon est le même — P1 à P6 —
et la colonne *Rayon* de la table dit, champ par champ, laquelle de ces lignes bouge. Un seul
champ fait exception et sort du dossier : `categorie:`, qui **déplace la page** et lui fait
donc changer de rayon.

1. **Relever l'état avant**, avant toute écriture. Le chemin se lit dans l'index, il ne se
   suppose pas :
   ```bash
   uv run AI/scripts/query_index.py --name "<X>" --fields nom,path   # le chemin réel
   sed -n '/^---$/,/^---$/p' "<chemin>" | tee /tmp/avant-X.txt
   ```
   Fin d'étape vérifiable : le fichier contient la valeur d'origine de chaque champ.

2. **Déclarer les champs qui changent**, un par un, sous la forme `champ : avant → après`.
   Fin d'étape vérifiable : une liste explicite. Un champ absent de cette liste n'a pas le
   droit de bouger — l'étape 5 le contrôle.

3. **Dresser la liste nominative des consommateurs** : pour chaque champ déclaré, lire sa
   ligne dans la *table des effets de bord* et lancer sa **commande d'inventaire**. Fin
   d'étape vérifiable : une liste de **chemins de fichiers**, pas une intention. « Les
   citeurs de X » n'est pas une liste ; `Bases de données/Vectoriel/Milvus.md, …/Weaviate.md`
   en est une.

4. **Vérifier les faits sur le web (d'office)** si un champ factuel change (`maturite`,
   `licence_type`, `langage`, `url_docs`, `url_repo`). Fin d'étape vérifiable :
   source citée, ou champ laissé vide — jamais deviné.

5. **Patcher la page, section par section** — jamais de réécriture intégrale. Fin d'étape
   vérifiable :
   ```bash
   git diff --stat -- "<chemin>"   # un seul fichier, delta borné
   git diff -- "<chemin>"          # aucun champ hors de la liste de l'étape 2
   ```

6. **Propager chaque consommateur `[M]`** de la liste de l'étape 3. Le pitch se **copie**
   depuis la cible, il ne se retape pas. Fin d'étape vérifiable : chaque fichier de la liste
   de l'étape 3 apparaît dans `git diff --name-only`. Un fichier de la liste absent du diff =
   propagation oubliée.

7. **Lancer la commande de vérification de chaque champ modifié** (colonne *Vérification*
   de la table). Fin d'étape vérifiable : **0 écart** sur chacune. Ne pas passer à l'étape 8
   avec un écart restant — c'est exactement ainsi que naissent les pitchs périmés.

8. **Régénérer, puis contrôler que la régénération a bien pris** — ne pas la croire sur
   parole :
   ```bash
   uv run AI/scripts/build_index.py && uv run AI/scripts/build_mocs.py && uv run AI/scripts/build_bandeau.py && uv run AI/scripts/build_links.py && uv run AI/scripts/build_carte.py   # l'ordre de cloturer-brain
   uv run AI/scripts/query_index.py --name "<X>" --fields nom,path,pitch,categorie,famille,role,maturite
   grep -rlnF "<X>" --include="*.md" --exclude-dir=.git --exclude-dir=.claude --exclude-dir=AI .   # dont les hubs qui la citent
   ```
   Fin d'étape vérifiable : l'index renvoie les valeurs **après**, et la page apparaît dans
   les hubs attendus — et plus dans ceux qu'elle a quittés.

9. **Contrôle final, identique à l'étape 8 du mode ciblé** : `git status --porcelain`
   confronté au `ls` du dossier de la page. Le diff doit contenir exactement : la page, les
   fichiers de l'étape 3, les artefacts générés. Rien d'autre. Un fichier inattendu dans ce
   diff est une erreur, pas une surprise.

10. **Clôturer** : invoquer `cloturer-brain`. Il est idempotent, donc relancer la
    régénération ne coûte rien, et c'est lui qui porte la validation finale, la
    vérification de divergence et l'intégration.

### Table des effets de bord — champ modifié → consommateurs → vérification

Les `grep` excluent `.claude/` (copies complètes du vault dans `worktrees/`, exemples des skills) et
`AI/` (artefacts générés, historique des migrations, qui ne se réécrit pas) : sans cela, « 0 ligne »
est impossible à atteindre.

Conventions de la colonne *Consommateurs* : **[M]** propagation manuelle obligatoire (rien
ne la fera à votre place) · **[G]** corrigé par relance d'un générateur · **[D]** déjà
couvert par une règle dure de `check_brain` ou `check_arbo` · **[!]** dérive silencieuse,
aucun contrôle n'existe encore. La colonne *Rayon* renvoie aux lignes P1→P6 de la règle de
propagation : c'est elle qui borne le travail.

| Champ modifié | Rayon | Consommateurs à repropager | Inventaire | Vérification (0 écart attendu) |
|---|---|---|---|---|
| `pitch:` | P5, P6 | **[M]** puces `### Alternatives` / `### Compléments` des pages qui citent la cible · **[G]** zones AUTO des hubs · **[G]** `brain-index.json/.md` · vues `.base` : lecture directe, rien à faire | modifier le `pitch:`, puis `uv run AI/scripts/check_brain.py --regle reinjection_du_resume \| grep "<X>"` : chaque `[FAIL]` est une puce à recopier, et elles seules — un `grep` sur le nom ratisse trop large (corps et `## Voir aussi` compris) | la même commande ne renvoie **rien** (voir *Vérifier la réinjection du pitch*) |
| `nom:` ou renommage du fichier | P1→P6 | **[M]** nom du fichier et champ `nom:` · **[D]** wikilinks du corps (R2) · **[D]** wikilinks du **frontmatter** `alternatives:` / `complements:` (une cible absente de l'index sort en dur, R12·R18) · **[!]** les autres champs à wikilinks · **[M]** libellés des puces `## Alternatives` · **[!]** listes de noms codées en dur dans les `.base` · **[M]** garder l'ancien nom dans `alias:` · **[M]** champ `brique:` des `AI/retours/` en attente · **[G]** index, hubs, liens | `grep -rn "<Ancien nom>" --include="*.md" --include="*.base" --exclude-dir=.git --exclude-dir=.claude --exclude-dir=AI .` | plus aucun lien ni filtre vers l'ancien nom (voir *Ancien nom : ce qui doit disparaître*) ; `grep -l "<Ancien nom>" AI/retours/*` vide ; les deux validateurs |
| `categorie:` | **change de rayon** | **[D]** valeur déclarée dans `brain.yml` (`axes.rangement.prefixes[].sous`, R14) — et, à la main, dans `taxonomie.md` · **[D]** le chemin doit suivre : la page **déménage**, par `git mv` (jamais un copier-supprimer : l'historique se perd) · **[!]** entrée/sortie des comparatifs `.base` filtrés par catégorie · **[G]** hub quitté et hub d'accueil · **[M]** jeu d'alternatives pertinentes : les pairs de la **nouvelle** catégorie, et le retrait chez ceux de l'ancienne | `uv run .claude/skills/enrichir-brain/ou.py "<ancienne>" --role <role>` puis `"<nouvelle>"` — les deux dossiers, donc les deux rayons (la page comptait dans l'ancienne : lire les deux lignes `issue`, un départ peut faire redescendre une valeur sous le seuil) ; `grep -rl --exclude-dir=.claude 'categorie == "<ancienne>"' --include="*.base" .` | `uv run AI/scripts/check_arbo.py` (concordance chemin ↔ catégorie, **dure**) ; `check_brain.py` valide l'appartenance au vocabulaire — les valeurs légales viennent de `brain.yml`, ni de `taxonomie.md` ni d'un `grep` de ses puces ; le comparatif quitté garde **≥ 2 membres** (0 ou 1 = comparatif à vider ou refiltrer, `[WARN] R8b`) |
| `famille:` | — | **[D]** valeur ∈ énumération fermée de `brain.yml` (`axes.nature`, R14) · **[D]** conditionne `hosted:` et `scaling:` (R16) : les retirer si la famille cesse d'être `plateforme` / `saas` / `application` · **[D]** champ indexé, un consommateur machine filtre dessus | `uv run AI/scripts/query_index.py --famille <valeur> --fields nom,path` | `check_brain.py` ; la famille doit être **dérivée** de l'arbre F1→F9 (première réponse positive gagne), pas choisie — si deux branches conviennent, une règle de départage R1-R6 tranche ; si aucune ne tranche, laisser vide et demander |
| `tags:` | — | **[D]** tags présents dans `tags.md` · **[!]** entrée/sortie des comparatifs `.base` filtrés par tag · **[G]** index des tags de `liens.md` | `grep -rl --exclude-dir=.claude '"<tag>"' --include="*.base" .` | `grep -c "<tag>" Documentation/general/tags.md` → ≥ 1 ; `check_brain.py` |
| `role:` | P1→P6 | **[D]** enum fermée, **six** valeurs (`brique`, `notion`, `comparatif`, `pattern`, `rule`, `hub`) · **[D]** il choisit le **gabarit** que le validateur applique : changer `role:` change la liste des champs autorisés · **[D]** `pattern` et `rule` n'ont **pas** de `categorie:` et vivent dans `Patterns/` et `Rules/` — changer de rôle peut donc déménager la page · **[G]** index, hubs, liens, couleur du graphe | `uv run AI/scripts/query_index.py --role brique --categorie <cat>` | les deux validateurs — un champ hors gabarit sort en dur (R3) |
| `maturite:` | P3 | **[D]** enum fermée · **[!]** plusieurs `.base` filtrent `maturite != "deprecated"` ou `== "production"` — une page qui bascule sort de la vue sans bruit · **[D]** **indexé**, et c'est le SEUL critère éliminatoire depuis la suppression de `status:` : `planifier-projet` n'ouvre pas la fiche · **[M]** si `deprecated` : renseigner `alternatives:` (c'est lui qui dit quoi proposer à la place) **et** nommer le successeur dans le corps, pour le lecteur humain · **[!]** les pages qui la recommandent encore (puce du comparatif, `## Choisir` du hub, cellules `Écarter si`) | `grep -rlE --exclude-dir=.claude 'maturite *(!=\|==)' --include="*.base" .` ; `grep -rn "\[\[<X>" --include="*.md" --exclude-dir=.claude --exclude-dir=AI .` | `sed -n '/^maturite:/p;/^alternatives:/p' "<chemin>"` → une brique `deprecated` nomme ses successeurs ; relire chaque ligne rendue par le second `grep` |
| `complements:` | P5 | **[D]** réciprocité, comme `alternatives:` : si A cite B, B cite A · **[M]** la section `### Compléments` (sous `## Écosystème`) liste les mêmes cibles, avec le pitch courant de chacune (R1·R22, dure) — `### Alternatives` ne le couvre pas · **[G]** index | `grep -rn "complements:" --include="*.md" --exclude-dir=.git --exclude-dir=.claude --exclude-dir=AI .` | `check_brain.py` |
| `alias:` | — | **[!]** résolution des liens `[[alias]]` · **[!]** détection d'existence à l'étape 1 de la procédure ciblée · **[D]** unicité du nom de fichier (dure) · **[!]** collisions d'alias : avertissement R5 (`collision_alias`), compte à lire dans `check_brain`, pas ici | `uv run AI/scripts/query_index.py --name "<alias>" --fields nom,path` | la même commande, après `build_index`, renvoie `"count": 1` |
| `domaines:` | P2 | **[G]** les 6 hubs de `Métiers/`, générés depuis ce champ · **[!]** appartenance au vocabulaire `themes.md` | `grep -c "<valeur>" Documentation/general/themes.md` | cette commande renvoie ≥ 1 ; `grep -rl "<X>" "Métiers/"` après `build_mocs` |
| `alternatives:` | P5, P6 | **[D]** réciprocité — si A cite B, B cite A (R12) · **[M]** la section `### Alternatives` liste les mêmes cibles (R11) · **[M]** la puce de chaque cible suit la convention de réinjection (R1·R22, dure) | `grep -n "alternatives:" "<chemin>"` | `check_brain.py` (réciprocité **et** réinjection : les deux sont dures) |
| `licence_type:`, `hosted:`, `scaling:`, `langage:` | — | **[D]** enums fermées, sauf `langage` · **[D]** `hosted:` et `scaling:` sont **conditionnels à `famille:`** : ils n'existent que pour `plateforme`, `saas`, `application` — les poser ailleurs sort en dur (R16) · **[!]** `hosted:` est une **liste** (`[self]`, `[managed]`, `[self, managed]`), jamais un scalaire · lus en direct par les vues `.base`, rien à propager | — | `check_brain.py` |
| `url_docs:`, `url_repo:` | — | **[!]** joignabilité, aucun contrôle en place | — | `curl -sS -o /dev/null -w '%{http_code}\n' -L --max-time 10 "<url>"` → 2xx/3xx ; 403 et 429 tolérés, 404 et NXDOMAIN non |
| **Suppression d'une page** | P1→P6 | **[D]** liens morts dans le corps des citeurs (R2) · **[!]** liens morts en **frontmatter** · **[D]** cible d'alternative absente de l'index → échec explicite (R12) · **[!]** un `.base` peut tomber à 0 membre · **[G]** index, hubs, liens | `grep -rn "<X>" --include="*.md" --include="*.base" --exclude-dir=.git --exclude-dir=.claude --exclude-dir=AI .` | plus aucun lien ni filtre vers la page (voir *Ancien nom : ce qui doit disparaître*) ; le `.base` du dossier garde **≥ 2 membres** ; les deux validateurs. **Une suppression de page se demande** ; un déplacement passe par `git mv` |

### Ancien nom : ce qui doit disparaître (renommage, suppression)

```bash
grep -rnE '\[\[<Ancien nom>(\]|\||#)|file\.name == "<Ancien nom>"' --include="*.md" --include="*.base" --exclude-dir=.git --exclude-dir=.claude --exclude-dir=AI .   # vide
```

Les mentions en texte simple qui restent se relisent une à une, sans les remplacer d'office : un
éditeur peut porter le même nom que son outil, et un nouveau nom peut contenir l'ancien.

### Vérifier la réinjection du pitch — la règle `reinjection_du_resume` (ex-`[V1]`)

Le script `[V1]` de ce skill est **retiré**. Il cherchait `## Alternatives` (niveau 2) alors que
ces sections sont des `### Alternatives` sous `## Écosystème` depuis le lot 6 : il ne trouvait
aucune section, répondait « 0 ligne à traiter » sur tout le vault **quel que soit l'état des
pitchs**, et cette réponse valait vérification dans la table. (Corrigé pour lire le niveau 3, il
signale 23 lignes, toutes des puces d'explication « Aucune alternative déclarée : … » que le
validateur exempte à raison : il ne valait plus la peine d'être maintenu.)

Le contrôle est **dur et dans le kit** : R1·R22, règle `reinjection_du_resume`. Il lit les
sections `Alternatives` et `Compléments`, et toute puce dont l'entrée est une cible du champ
`alternatives:` / `complements:` doit **commencer par** le `pitch:` courant de cette cible
(`**` et espaces normalisés, suffixe libre). Une puce dont l'entrée n'est pas une cible du
champ est exemptée. Sortie non nulle (code 1) s'il reste une puce à traiter.

```bash
uv run AI/scripts/check_brain.py --regle reinjection_du_resume | grep "<Cible>"   # vide = tout est à jour
```

- **`--regle` filtre l'affichage, pas le verdict à retenir.** La ligne finale d'un run filtré peut dire `OK — aucune violation dure` alors qu'une autre règle échoue (mesuré : une page au frontmatter illisible, hors de la règle demandée). `--regle` sert à **lire** un sous-ensemble ; le verdict est celui du run complet de `cloturer-brain`.
- **Vérifié sur une copie jetable du vault** : ajouter `, MODIFIE` à la fin du `pitch:` de Qdrant fait sortir `[FAIL] reinjection_du_resume` pour Milvus, Pinecone, Weaviate, pgvector (`### Alternatives`) et FastEmbed (`### Compléments`), avec le code de retour 1. La liste des `[FAIL]` **est** l'inventaire des puces à recopier — c'est ce que `[V1] <X>` donnait *avant* l'édition, et qu'on obtient maintenant *après*.
- La règle est à **0 violation** depuis le lot 8 : il n'y a plus de compte de référence à ne pas dépasser, le seuil est zéro.

### Cas particulier — retour d'expérience daté

Un bug rencontré n'est pas une modification de champ : il s'écrit dans la section
`## Retours` de la fiche concernée — **créée à cette occasion si elle n'existe pas** — et
**ne déclenche aucune propagation** — rayon nul. La section `## Pièges` qui l'accueillait a été
dissoute au lot 6 : elle ne contenait aucun retour, rien que des bornes de conception.

- **Format** : `- YYYY-MM-DD — <symptôme> : <correctif>.` La date est ce qui distingue le
  vécu du piège documenté.
- **Imputation d'un incident né entre deux briques** : il s'inscrit **sous la brique qui a
  porté le correctif**, une seule fois, les autres briques nommées en clair dans la ligne.
  **La fiche de l'autre brique ne le mentionne pas** — une entrée dupliquée devient une
  seconde chose à synchroniser, c'est-à-dire le défaut même que cette procédure corrige. Le
  nom en clair suffit à la retrouver par `grep`.
- **Vérification** : `grep -n '^- [0-9]\{4\}-' "<chemin>"` renvoie l'entrée, et
  `check_brain.py` reste vert — la fiche ne doit pas franchir le seuil d'avertissement de
  taille.
