# cloturer-brain — quand origin/main a avancé

> Suite de `../SKILL.md`, à lire seulement dans ce cas. Texte déplacé tel quel le 2026-12-23.

## Clôture bloquée par une divergence

**Cas** : à l'étape 3, `git log HEAD..origin/main` n'est pas vide, avec un ancêtre commun.
Une autre conversation a clos avant celle-ci. Le fast-forward est impossible tant que la
branche ne contient pas les commits distants ; on les **intègre dans la branche de travail
par un commit de fusion**, puis `main` avance en fast-forward comme d'habitude. L'historique
déjà poussé n'est jamais réécrit.

**Interdits, ici comme partout** : `rebase`, `--force`, `--force-with-lease`, `--no-verify`,
`-c user.email`, `--author`, un trailer `Co-Authored-By`. La fusion se fait **dans la branche
de travail**, jamais dans le `main` du vault principal — sauf travail fait directement sur `main` :
`main` est alors la branche de travail, on y fusionne, et §E se réduit à `git push origin main`. Les hooks (`pre-commit`,
`commit-msg`) tournent sur un commit de fusion comme sur un autre — constaté par trace —
et `pre-push` ne lit que les commits réellement poussés : aucun n'a besoin d'être
contourné, et un refus se traite.

Quand il faut s'arrêter pendant une fusion en cours, la sortie est toujours la même :
`git merge --abort` (la branche retrouve **exactement** son état d'avant, vérifié par SHA),
puis dire où on s'est arrêté et pourquoi. Jamais `git reset --hard`, jamais
`git checkout -- .` pour « repartir de zéro ». Une fusion déjà commitée à un tour
précédent reste dans la branche : elle est de l'histoire locale non poussée, pas un état à défaire.

### A. Constater, et se mettre en état

```bash
git fetch origin                        # doit aboutir : lire la sortie (cf. étape 3)
git log HEAD..origin/main --oneline     # ce que l'autre conversation a poussé
git merge-base HEAD origin/main         # doit renvoyer un SHA — sinon, arrêt (étape 3)
git status --short                      # doit être vide
```

Arbre non propre : **committer d'abord le travail de la conversation** (étape 4, sans
intégrer). Les validateurs sont déjà verts à ce stade, et un commit *local* sur une base
obsolète ne fait aucun dommage : c'est le push qui en ferait.

### B. Fusionner sans commiter

```bash
git merge --no-commit --no-ff origin/main
git -c core.quotepath=off diff --name-only --diff-filter=U     # les fichiers en conflit
git status --short | grep -E '^(DU|UD|AA|AU|UA|DD)'            # conflits de suppression/ajout
```

- `--no-commit` : la régénération part dans **le même** commit de fusion. `--no-ff` : pas de fast-forward silencieux.
- `-c core.quotepath=off` : sans lui, les noms accentués sortent échappés (`"R\303\251seau/…"`) et aucun script ne les ouvre.
- Un conflit de suppression ou d'ajout (`DU`, `UD`, `AA`, `AU`, `UA`) : **arrêt**. Une page supprimée ou renommée d'un côté est une décision éditoriale.
- **Sans conflit non plus, on ne commite pas avant l'étape D.** Une fusion textuellement propre d'un fichier généré peut être fausse : mesuré, `brain-index.json` est sorti « sans conflit » avec `"count": 970` pour 971 pages, les deux côtés ayant écrit la même ligne (970).

### C. Résoudre, famille par famille

Le critère n'est pas « ce qui a l'air facile », c'est **qui écrit le fichier** :

| Famille | Fichiers | Qui l'écrit | Résolution |
|---|---|---|---|
| Entièrement générés | `AI/index/brain-index.json`, `brain-index.md`, `liens.md`, `carte.md`, `carte/*.md` | `build_index`, `build_links`, `build_carte` | garder un côté (`git checkout --ours -- <fichier>`), **puis régénérer** |
| Zones générées d'un fichier écrit à la main | zone `<!-- AUTO -->` des hubs (hub de chaque dossier, `Métiers/*`, `Comparatifs/Comparatifs.md`) ; zone `<!-- AUTO:BANDEAU -->` des briques ; zone `/* AUTO */` de `.obsidian/snippets/roles.css` | `build_mocs`, `build_bandeau`, `build_couleurs` | **si tous les marqueurs tombent entre les balises** : garder un côté des seuls blocs en conflit, **puis régénérer**. Un marqueur hors balises = corps écrit à la main → dernière ligne du tableau |
| Vocabulaire et compteurs, écrits à la main | `brain.yml`, `Documentation/general/taxonomie.md`, `Documentation/general/tags.md`, `Home.md` | personne d'autre que les conversations | **garder les ajouts des deux côtés**, selon les règles ci-dessous |
| Tout le reste, écrit à la main | corps d'un hub (hors zone), briques, notions, patterns, règles, tout autre fichier de `Documentation/`, `AI/index/fraicheur.json` (écrit par `sonder_amont.py`, hors clôture : rien ne le régénère ici) | — | **s'arrêter et demander** : `git merge --abort` |

**Distinguer zone et corps** — à lancer sur chaque fichier de la deuxième ligne, avant de toucher à quoi que ce soit :

```bash
awk -v F="$f" '/(<!--|\/\*) AUTO(:BANDEAU)?:START/{z=1} /(<!--|\/\*) AUTO(:BANDEAU)?:END/{z=0}
  /^(<<<<<<<|=======|>>>>>>>)/{print F": ligne "FNR": "(z?"zone":"HORS ZONE")}' "$f"
```

Un seul `HORS ZONE` suffit à ranger le fichier dans la dernière ligne du tableau.

**Garder un côté des seuls blocs en conflit** (côté `HEAD`, la branche) :

```bash
keep_ours() { awk '/^<<<<<<< /{s=1;next} s==1&&/^=======$/{s=2;next} s==2&&/^>>>>>>> /{s=0;next} s!=2{print}' "$1" > "$1.tmp" && mv "$1.tmp" "$1"; }
```

> **Ne pas résoudre un hub par `git checkout --ours -- <hub>`.** Il restitue le fichier
> entier de la branche, et jette au passage les éditions de corps de l'autre côté que git
> avait fusionnées sans conflit (mesuré : une ligne de corps ajoutée par l'autre conversation
> disparaît). Pour les fichiers entièrement générés, c'est sans conséquence ; pour un
> hub, ça ne l'est pas. `keep_ours` ne retire que les blocs en conflit.

**Vocabulaire et compteurs — les cinq pièges mesurés :**

1. **Deux ajouts au même endroit** (deux lignes de tableau dans `tags.md` ou `taxonomie.md`, deux blocs YAML sous la même clé dans `brain.yml`) : garder les deux. L'ordre est sans importance.
2. **La ligne « Démarrage » de `tags.md`** est un paragraphe unique de plus de 15 000 caractères : un ajout de chaque côté donne un conflit sur la ligne **entière**, et en garder « les deux côtés » la dupliquerait. Prendre la ligne côté `origin/main`, puis y insérer à la main le segment propre à la branche (`git diff $(git merge-base HEAD origin/main) HEAD -- Documentation/general/tags.md` le donne).
3. **`Home.md` : les lignes `— N briques` sont adjacentes.** Deux conversations sur deux domaines voisins conflictent sur un bloc de deux lignes, bien qu'aucune ne touche la ligne de l'autre. Pour **chaque ligne**, prendre la version du côté qui l'a modifiée. Une même ligne modifiée des deux côtés : recompter depuis le hub du domaine, pas deviner.
4. **Un compteur modifié des deux côtés fusionne sans conflit, et faux.** Les deux côtés ont écrit « 111 » : git y voit un changement identique et garde 111, quand la bonne valeur est base + 2 = 112. Concerne `valeurs_declarees` et `valeurs_portees` (`brain.yml`, bloc `mesure:`), l'en-tête de `taxonomie.md` (« N valeurs sous le bloc `domaine` ») et les compteurs de `Home.md`.
5. **Aucun validateur ne contrôle ces compteurs** : mesuré, une valeur fausse a été commitée avec les trois validateurs verts, et `brainkit mesurer` ne les lit pas. Le contrôle est humain, et il tient en une commande :

   ```bash
   git diff origin/main -- brain.yml Documentation/general/ Home.md
   ```

   **Ce diff ne doit montrer que les ajouts de cette branche**, ligne par ligne : chaque compteur passe de la valeur d'`origin/main` à cette valeur + les incréments propres à la branche, et rien d'autre. Une ligne qui appartient à l'autre conversation, ou un compteur qui n'a pas bougé de la bonne quantité, est une erreur. **Relire ce diff avant de commiter** ; une correction au `sed` qui écrit `\1` suivi d'un chiffre (`\112`) lit `\11` suivi de `2`, et a écrit `12` au lieu de `112` pendant un test — le diff le montrait.

### D. Régénérer, valider, commiter la fusion

```bash
uv run AI/scripts/build_index.py ; uv run AI/scripts/build_mocs.py        # dans l'ordre de l'étape 1 : links après mocs
uv run AI/scripts/build_bandeau.py ; uv run AI/scripts/build_couleurs.py
uv run AI/scripts/build_links.py ; uv run AI/scripts/build_carte.py
git grep -nE '^(<<<<<<<|>>>>>>>) ' -- ':!*.base'                           # aucun marqueur de conflit restant
git add -A
uv run AI/scripts/check_brain.py 2>&1 | tail -1
uv run AI/scripts/check_arbo.py 2>&1 | tail -1
uv run AI/scripts/build_bandeau.py --check 2>&1 | tail -1
uv run AI/scripts/build_mocs.py --check ; uv run AI/scripts/build_couleurs.py --check ; uv run AI/scripts/build_carte.py --check   # tous verts, comme à l'étape 2
```

On **régénère toujours après la fusion**, conflit ou non (§B). Les zones générées d'un fichier
sorti en conflit sont réécrites par le script : c'est lui qui rend la résolution vraie, pas
le choix du côté gardé.

**Verts sur chacun des deux parents, rouge sur la fusion = conflit sémantique.** Un
validateur qui échoue après la fusion alors que la branche et `origin/main` passaient
chacun seuls signale une interaction entre les deux apports, que la régénération ne répare pas.
Mesuré : deux conversations ajoutent chacune une brique dans `network/analyse`, qui passe de
3 à 5 pages — le seuil de promotion — sans `libelle` déclaré, d'où `[FAIL]` sur
`check_arbo` et `check_brain`. Choisir de promouvoir le sous-dossier est une décision
éditoriale : **`git merge --abort`, arrêt, demander.**

**Le compte d'avertissements se mesure sur l'état fusionné, et seulement là.** Le compte
de la branche avant fusion décrit un état qui n'existera jamais sur `main` ; l'annoncer
serait annoncer un état faux. Quatre relevés, aucun recopié d'un message de commit :

| | Où | Comment |
|---|---|---|
| `N_base` | la base de la branche, avant d'écrire | déjà relevé au début du travail (étape 2) |
| `N_branche` | la branche, après ses écritures, **avant** la fusion | déjà relevé à l'étape 2 |
| `N_origin` | `origin/main` | checkout jetable : `d=$(mktemp -d)/base ; git worktree add --detach "$d" origin/main`, lancer `check_brain.py` dedans, puis `git worktree remove "$d"` (27 s mesurés) |
| `N_fusion` | l'état fusionné, **après** régénération | `uv run AI/scripts/check_brain.py 2>&1 \| tail -1`, **c'est le seul compte qui s'annonce** |

Verdict : `N_fusion ≤ N_origin + (N_branche − N_base)`. Mesuré : base 152, A seul 154, B
seul 155, fusion 157 ; base 157, 159 et 159, fusion 161 — l'égalité, sur des domaines
différents. **Au-dessus de ce plafond** : les deux apports interagissent (collision d'alias,
voisinage déclaré…) — le dire, **ne pas corriger à la volée**, et traiter comme un sujet. Le
message de fusion porte `N_fusion` et le détail du plafond.

Commiter la fusion — message par fichier, relu en entier :

```bash
git commit -F <fichier-message>        # pas de --no-edit : git composerait son propre message
```

Le message dit : quels fichiers ont conflité, comment chacun a été résolu, les comptes
mesurés. Pas de trailer, identité de la config locale (cf. *Avant tout*).

### E. Intégrer et pousser — la boucle

```bash
git fetch origin ; git log HEAD..origin/main --oneline    # doit être VIDE
git -C <vault-principal> merge --ff-only <branche-courante>
git -C <vault-principal> push origin main
```

- **`git log HEAD..origin/main` non vide** : une autre conversation a poussé pendant la résolution. Un **tour de plus** : retour à B, sur `origin/main` tel qu'il est maintenant. Mesuré : B résout, C pousse, B voit le log non vide et refait B-D, puis intègre.
- **Le `push` est refusé** (`non-fast-forward`) : quelqu'un a poussé entre le `fetch` et le `push`, depuis un autre clone, donc sans que le `main` local du vault bouge. Le `--ff-only` local a déjà avancé `main` : il est alors **devant** `origin/main` de nos commits et **derrière** de ceux de l'autre (« 2 devant, 1 derrière » mesuré). Ce n'est pas à réparer à la main : un tour de plus (B-D) rend la branche descendante de `origin/main` **et** du `main` local, le `--ff-only` suivant passe, le `push` aussi. Jamais `--force`, jamais `git reset` sur le `main` du vault.
- **`--ff-only` refusé alors que `HEAD..origin/main` est vide** : le `main` local du vault porte des commits que ni la branche ni `origin/main` n'ont. Rien à fusionner côté branche : **arrêt, demander.**
- **Au plus trois tours.** Un tour = fetch, fusion, régénération, validation, tentative d'intégration. Si `origin/main` a encore bougé après le troisième : **arrêt, demander.** Rien n'est poussé, la branche porte ses fusions, et le fait que trois conversations poussent en rafale est une information pour floSa, pas une raison d'insister.

### Conversations parallèles

Deux conversations d'enrichissement peuvent clore à quelques minutes d'écart si chacune :

1. **travaille dans son propre worktree**, sur sa propre branche ;
2. **sur un domaine différent de l'autre** — ce qui garde les conflits dans les familles ci-dessus ; deux conversations dans le même dossier se disputent son hub, le voisinage de leurs briques et le seuil de promotion de leurs sous-domaines, et le conflit sémantique de §D n'est alors plus l'exception ;
3. **fait le `git fetch` et la vérification d'ancêtre commun au début** (protocole de session de `CLAUDE.md`) ;
4. **clôt dès qu'elle a terminé, sans attendre l'autre** : l'ordre de clôture ne compte pas, c'est la boucle qui rattrape. Attendre ne réduit pas les conflits, il retarde seulement un travail terminé.

> **Ce que le protocole a été mesuré à tenir** (clone jetable, remote nu local, hooks actifs,
> le 2026-10-01) : deux briques dans deux domaines (seul `liens.md` conflite) ; deux valeurs de
> catégorie et deux tags dans les trois fichiers de vocabulaire (7 fichiers conflictent) ;
> deux éditions du corps d'un même hub (arrêt) ; une troisième branche qui pousse pendant la
> résolution (deux tours) ; deux compteurs adjacents de `Home.md` ; une fusion qui rend
> rouge deux parents verts (arrêt) ; un push refusé après un `--ff-only` réussi (un tour de
> plus). Ce qui n'a **pas** été testé : trois tours sans issue (l'arrêt au troisième),
> un refus de `commit-msg` sur un commit de fusion portant un trailer.
