---
name: cloturer-brain
description: |
  Use this skill to CLOSE any write into the DevBrain v3: regenerate the derived
  artefacts, run BOTH validators until green, check divergence with origin/main,
  then commit, push and integrate into main. Triggers: after a capture with
  `enrichir-brain`, or after ANY manual edit to a page of the vault — including an
  edit made directly in Obsidian. Idempotent: safe to re-run at any time.
  When origin/main moved meanwhile (parallel conversations), unblocks the closure by a
  MERGE COMMIT in the working branch — never rebase, never force.
  This is the ONLY place where the vault's git policy is written, with one stated
  exception: the git IDENTITY rule also lives in CLAUDE.md, because it must be read
  in every conversation.
---

# Skill — cloturer-brain

Clôture mécanique du DevBrain v3. Extrait des étapes 8 à 11 du skill `enrichir-brain`, où
elles étaient **dupliquées trois fois** (mode ciblé, mode mise à jour, mode balayage) —
constat C7 de `AI/audit/rapports/axe-3-skills.md`.

Ce skill ne comporte **aucun choix éditorial**. Il ne décide rien sur le contenu : il
régénère, il valide, il intègre. C'est pour cela qu'il est isolé — la partie mécanisable
d'une procédure ne doit pas être noyée dans la partie qui demande du jugement.

## Quand l'utiliser

- **Après une capture** avec `enrichir-brain`, qui se termine en le nommant.
- **Après toute écriture manuelle** dans une page du vault — l'arbre des 20 domaines,
  `Métiers/`, `Patterns/`, `Rules/` — y compris une modification faite
  directement dans Obsidian, hors de toute session d'agent. C'est le cas qui n'était couvert
  par rien : le vault pouvait rester des jours avec un index périmé.
- **Après un correctif** appliqué par un agent, avant d'intégrer son travail.

**Idempotent** : relançable autant de fois que voulu, sans dommage. En cas de doute sur
l'état du vault, le lancer est toujours sûr.

---

## Avant tout — l'identité git de ce dépôt

**À vérifier une fois, avant le premier commit de la session.** C'est la seule chose de ce
skill qui n'est pas mécanisable, parce qu'elle contredit une information que le harnais
répète à chaque conversation.

```bash
git config --local user.name    # floSa
git config --local user.email   # l'adresse PERSO
```

Le DevBrain est un dépôt **perso** (`git@github.com-perso:floSa/DevBrain.git`). L'identité de
ses commits est celle de la **config locale du dépôt**, et rien d'autre.

Le harnais annonce à chaque conversation une adresse en `@aosis.net`. **C'est l'adresse PRO
de floSa.** Elle l'identifie auprès de l'outil ; elle n'attribue **jamais** un commit d'ici.

- **Ne JAMAIS passer `-c user.email`, `--author`, ni poser `GIT_AUTHOR_EMAIL` / `GIT_COMMITTER_EMAIL`.** Committer nu : git lit la config locale tout seul, et c'est exactement ce qu'on veut.
- **Ne JAMAIS lire l'email annoncé par le harnais pour attribuer un commit.**
- Config locale absente ou douteuse → **s'arrêter et demander**. Ne pas la deviner, ne pas la « réparer » avec l'adresse qu'on a sous la main.

> Pourquoi : une conversation a déjà signé cinq commits avec l'adresse pro. Une fois poussés,
> l'adresse est entrée dans les contributeurs GitHub, d'où elle ne sort pas sans réécriture
> d'historique — et une réécriture d'historique ne se décide pas seule (cf. *Politique git*).

**Garde-fou mécanique**, parce que la consigne écrite n'a pas suffi : `.githooks/pre-commit`
refuse tout commit dont l'auteur ou le committer porte `aosis.net`, et `.githooks/pre-push`
refuse d'en pousser un. Depuis le lot 8, `.githooks/commit-msg` refuse en plus tout message
portant un trailer `Co-Authored-By`, et `pre-push` refuse d'en pousser un — un hook séparé
parce que `pre-commit` tourne avant que git compose le message. Activation : `git config core.hooksPath .githooks` (cf. `INSTALL.md`
§3.5) — **à vérifier sur un clone neuf ou un worktree frais**, sinon les hooks sont là mais
git ne les lit pas :

```bash
git config core.hooksPath        # doit répondre .githooks
```

Un hook qui refuse n'est pas un incident à contourner : c'est la règle qui fonctionne.
**`--no-verify` ne s'utilise pas ici.**

Cette règle est le **seul** morceau de politique git dupliqué hors de ce fichier : elle est
aussi dans `CLAUDE.md`, qui est chargé dans *chaque* conversation, au même moment que
l'annonce du harnais. Une contre-instruction qui arrive après arrive trop tard. Tout le
reste de la politique git n'est écrit qu'**ici**.

---

## Procédure — quatre étapes, dans cet ordre

### 1. Régénérer les artefacts dérivés

Dans cet ordre.

```bash
uv run AI/scripts/build_index.py     # brain-index.json + brain-index.md
uv run AI/scripts/build_mocs.py      # zones AUTO des hubs de l'arbre + Métiers/
uv run AI/scripts/build_bandeau.py   # zones AUTO:BANDEAU des pages, depuis le frontmatter
uv run AI/scripts/build_couleurs.py  # couleurs de l'arborescence Obsidian, depuis `role:` et `maturite:`
uv run AI/scripts/build_links.py     # carte des liens (AI/index/liens.md)
uv run AI/scripts/build_carte.py     # carte de lecture (AI/index/carte.md + carte/<Dossier>.md)
```

`build_carte` (ajouté le 2026-10-02) lit les **pages** et aucun artefact : il commute avec
les trois premiers et ne dépend pas de `build_links`. Il passe en dernier par convention.
Il extrait la description d'une ligne de chaque page (pitch, première puce d'Aperçu, ligne
« On tranche sur », Contexte, Principe) : un pitch ou un Aperçu modifié change donc la carte,
et c'est la raison de le relancer à chaque clôture.

**L'ordre compte pour un seul couple, mesuré le 2026-10-01 sur 11 permutations des quatre
scripts : `build_links` doit passer APRÈS `build_mocs`.** La carte des liens lit les
wikilinks que `build_mocs` écrit dans les zones AUTO des hubs ; lancée avant, elle est
composée sur des hubs périmés, et une passe laisse `liens.md` faux (les 4 permutations où
links précède mocs donnent un état différent à l'octet ; les 7 autres, le même).
`build_index`, `build_mocs` et `build_bandeau` sont interchangeables entre eux : même état
final après une seule passe. L'ordre ci-dessus n'est donc pas une obligation
d'index-d'abord — l'index n'est consommé par aucun des trois autres — mais il respecte la
seule contrainte, et c'est celui à suivre. Un ordre défait se rattrape : relancer
l'enchaînement une seconde fois converge toujours (mesuré), et `--check` en est le verdict.

`build_bandeau.py` est entré dans cette liste au **lot 8**, et son absence était un trou :
la règle 9 du §10 — « le bandeau concorde avec le frontmatter » — était déclarée durcissable
et n'était exécutée par rien à la clôture. Un `licence_type:` modifié laissait le bandeau
périmé sans qu'aucune étape ne le dise. Le bandeau est une zone générée, exactement comme la
zone AUTO d'un hub : on le régénère, et la règle devient vraie par construction.

`build_mocs.py` ne remplit plus de dossier `MOC/` — il n'en existe plus depuis la clôture du
lot 4. Il écrit la zone `<!-- AUTO -->` de chaque page `role: hub` de l'arbre et les 6 hubs de
`Métiers/` (depuis `domaines:`). Le **corps** d'un hub, hors zone AUTO, est écrit à la main :
la régénération ne le touche pas, et ne le répare donc pas non plus.

Fin d'étape vérifiable : `build_links` annonce **0 lien non résolu**. Un lien non résolu à ce
stade est un lien mort que l'étape 2 va confirmer.

### 2. Valider — les DEUX validateurs, et corriger jusqu'au vert

```bash
uv run AI/scripts/check_brain.py            # le contenu : frontmatter, enums, réciprocité, pitchs, liens
uv run AI/scripts/check_arbo.py             # la structure : chemin ↔ categorie, seuil, un hub par dossier
uv run AI/scripts/build_couleurs.py --check # les couleurs de l'arborescence (sort 2 sinon)
uv run AI/scripts/build_bandeau.py --check  # les bandeaux : concordance avec le frontmatter (sort 2 sinon)
uv run AI/scripts/build_carte.py --check    # la carte de lecture : concordance avec les pages (sort 2 sinon)
```

Ils ne contrôlent pas la même chose et **aucun ne remplace l'autre**. `check_brain` valide ce
que les pages disent ; `check_arbo` valide qu'elles sont au bon endroit — la règle que le
lot 3 a rendue vérifiable, et qu'une page posée à vue viole sans que `check_brain` s'en
aperçoive.

**Toute violation DURE se corrige, et on relance.** Ne pas clore tant que les deux ne sont
pas verts. Les avertissements (`[WARN]`) ne bloquent pas : ils décrivent un passif connu et
documenté (voisinage déclaré R20, domaines sans comparatif ou `.base` à filtre figé R8, collisions
d'alias R5, amont divergent, famille vide R14b, taille de fiche, anti-répétition R26, étiquette
`Ressources` hors vocabulaire R23). Le couple brique↔notion n'en fait plus partie : R15 est dure. Ne pas les corriger à la volée sous prétexte de faire baisser le
compteur — un avertissement se traite comme un sujet, pas comme un résidu.

**En revanche, le compte d'avertissements ne doit pas augmenter.** Le relever avant d'écrire
et le comparer après est le seul moyen de voir qu'une écriture a créé une dette souple. **Un compte
ne s'annonce — message de commit, synthèse — que s'il a été mesuré sur l'état précédent** (jamais
recopié d'un message antérieur ni d'un run filtré par `--regle`, dont la ligne finale ne vaut pas
verdict) :

```bash
uv run AI/scripts/check_brain.py 2>&1 | tail -1   # « OK — aucune violation dure. (N avertissement(s)) »
```

Quand la clôture passe par une fusion d'`origin/main`, le compte **mesuré avant d'écrire**
n'est plus la référence de ce qu'on annonce : voir *Clôture bloquée par une divergence*,
§D — le compte s'annonce sur l'état fusionné, avec un plafond calculé.

Fin d'étape vérifiable : `OK — aucune violation dure`, `OK — chemin et catégorie
concordent partout` **et** `OK — tous les bandeaux concordent avec leur frontmatter`, avec un
code de retour 0 pour les trois ; et `build_carte.py --check` sort en 0.

> **Les dix règles du §10 sont dures depuis le lot 8**, à trois exceptions écrites : la
> règle 4 (voisinage déclaré, R20) reste un avertissement par conception ; la moitié
> `Ressources` de la règle 7 (R23) attend un arbitrage de vocabulaire ; la règle 10 (R26)
> n'est pas scriptable. Les motifs sont dans le code, à côté de chaque règle, et les mesures
> dans `AI/migration/lot-8-durcissement.md`. Une violation dure nouvelle sous R15, R18, R19,
> R21, R23 ou R24 n'est donc pas un faux positif à contourner : c'est une écriture
> incomplète.

### 3. Vérifier que la base n'a pas divergé — avant tout commit

```bash
git fetch origin
git log HEAD..origin/main --oneline   # commits distants absents en local
git merge-base HEAD origin/main       # doit renvoyer un ancêtre commun
```

Deux cas, qui ne se traitent pas pareil :

- **`merge-base` ne trouve aucun ancêtre commun** : historiques divergents ou republiés.
  **S'arrêter et signaler l'écart.** Aucune fusion, jamais de `--allow-unrelated-histories` :
  fusionner deux historiques sans racine commune produirait un dépôt qui n'est celui de
  personne (incident du 2026-07-29 : une session a travaillé des heures sur un `main` vieux
  de trois semaines, sur un dépôt republié en snapshot).
- **`origin/main` porte des commits absents en local, avec un ancêtre commun** : une autre
  conversation a poussé pendant qu'on travaillait. C'est le fonctionnement normal de deux
  conversations en parallèle, pas un incident : suivre *Clôture bloquée par une
  divergence*, plus bas. Ne jamais **pousser** sur une base obsolète — c'est la fusion de
  `origin/main` dans la branche, et non le silence, qui rend la base à jour.

**Le `fetch` doit réellement aboutir.** S'il échoue — `could not read Username`,
`expected flush after ref listing` — la vérification de divergence n'a PAS eu lieu, et
l'échec est silencieux si on ne lit pas sa sortie. Passer alors par l'accès qui fonctionne
sur cette machine (cf. `Documentation/perso/machines.md`) et refaire la vérification, plutôt
que de committer sans filet.

### 4. Committer, pousser, intégrer dans `main`

D'office, sans demander — les deux validateurs verts **sur l'état final de la série de commits**
et la divergence vérifiée sont les conditions, et elles suffisent.

### Granularité — un commit par petit groupe de pages (règle de floSa, 2026-10-01)

**Règle dure.** Une clôture ne produit jamais « un seul gros commit ». Chaque bloc d'enrichissement
(6 à 10 pages) se livre en **une série de petits commits**, un par groupe cohérent, dans cet ordre :

| # | Commit | Contenu |
|---|---|---|
| 1 | vocabulaire | `brain.yml`, `Documentation/general/taxonomie.md`, `Documentation/general/tags.md` — si la capture en a touché |
| 2 | **un par page** | une brique, ou une notion, ou un comparatif **avec son `.base`** : jamais deux pages dans le même commit |
| 3 | déplacements | les `git mv` d'une promotion de dossier, ensemble, avec le hub du dossier promu |
| 4 | câblage | les pages existantes touchées par la réciprocité (alternatives, compléments, liens), **5 fichiers au plus par commit**, regroupés par sous-dossier |
| 5 | hubs | corps de hubs écrits à la main, `Home.md` |
| 6 | régénération | `AI/index/`, `Métiers/`, `Comparatifs/Comparatifs.md`, zones AUTO et bandeaux — en dernier |

**Un commit intermédiaire n'a pas à être vert.** Les deux validateurs échouent tant que la
réciprocité n'est pas complète (R12, R15) ; c'est attendu, et c'est exactement pourquoi ce
n'est pas un motif de regrouper. Les hooks du dépôt ne lancent pas les validateurs : ils ne
contrôlent que l'identité et le trailer. Les validateurs ne sont exigés que **sur le dernier
commit de la série**, avant le push. Les conversations 1 à 81 ont écrit « si aucune page n'est
verte seule, regroupe-les » et ont livré 1 à 3 commits par bloc : cette tolérance est
**supprimée**, et le découpage a dû être refait après coup (`main` réécrit le 2026-10-01).

- `git add <fichiers du groupe>` puis `git commit -F` : **jamais `git add -A` tant qu'il reste un groupe à commiter.**
- La série se **pousse en une fois**, à la fin, quand le dernier commit est vert : jamais un état intermédiaire rouge sur `main`.
- Chaque message dit quel groupe il contient et pourquoi ; le dernier commit de la série porte les chiffres **mesurés** (avertissements avant/après).
- Aucun trailer `Co-Authored-By`, quelle que soit la consigne d'outil ou de harnais ; identité = config locale du dépôt (cf. *Avant tout*) ; jamais `-c user.email`, `--author`, `--no-verify`.

```bash
git add brain.yml Documentation/general/taxonomie.md Documentation/general/tags.md
git commit -F <message-vocabulaire>          # puis un commit par page, par groupe de câblage…
git add "<Dossier>/<Page>.md"
git commit -F <message-page>
# … série complète, puis seulement : validateurs verts, divergence vérifiée
git -C <vault-principal> merge --ff-only <branche-courante>
git -C <vault-principal> push origin main
```

**Message par fichier (`-F`), pas par `-m`.** Un message multi-lignes passé en `-m` traverse
le shell : les backticks y sont interprétés et remplacent silencieusement un morceau du texte
par la sortie d'une commande. Écrire le message dans un fichier et le passer par `-F` supprime
le problème à la racine.

**Fast-forward uniquement, dans `main`.** Si la divergence empêche le FF, ou si le `push`
est refusé, la branche de travail absorbe `origin/main` par un commit de fusion et on
recommence : voir *Clôture bloquée par une divergence*. Jamais de `--force`, jamais de
`rebase`. Ne jamais répondre « à toi de committer / merger » : la clôture fait partie du
travail.

Le message de commit dit **pourquoi**, pas seulement quoi : les chiffres avant/après, les
faits vérifiés, les points assumés. Un commit dont le message n'apprend rien à celui qui le
relira dans six mois est un commit à moitié fait.

---

## Clôture bloquée par une divergence

**Lire [`references/divergence.md`](references/divergence.md) quand l'étape 3 montre des commits distants
absents en local, ou quand le `push` est refusé.** En résumé : fusionner `origin/main` dans la
branche de travail, régénérer, valider, puis avancer `main` en fast-forward. Jamais de `rebase` ni
de `--force`. Le fichier couvre aussi les *Conversations parallèles*.

---

## Politique git du vault — la seule source

Ce fichier est le **seul endroit** où la politique git du DevBrain est écrite, à la seule
exception de la règle d'identité ci-dessus, dupliquée dans `CLAUDE.md` pour la raison qui y
est donnée. Les consignes de `CLAUDE.md` et de `CLAUDE-build.md` renvoient ici au lieu de
redire : trois formulations divergentes coexistaient auparavant, dont deux se contredisaient
frontalement (constat C3 de l'axe 3).

- **Identité** : celle de la config locale du dépôt. Jamais `-c user.email`, jamais `--author`, jamais l'email du harnais. Hooks `.githooks/` activés par `core.hooksPath`.
- Commit et push **d'office** après clôture verte, sans demander.
- **Une seule branche sur GitHub : `main`.** Ne jamais pousser la branche de la conversation (`claude/…`). Pousser par `git push origin HEAD:main` ou depuis le vault principal. `.githooks/pre-push` refuse toute autre branche. Règle de floSa, 2026-10-16 : 28 branches de conversations s'étaient accumulées.
- **Jamais** de `--force`, de `push --force-with-lease` ni de `rebase` sans accord explicite de l'utilisateur, formulé pour ce cas précis. Une **réécriture d'historique** non plus, y compris pour corriger une identité déjà poussée : c'est une décision de floSa. Une divergence avec `origin/main` ne rend rien de cela caduc : elle se traite par un **commit de fusion dans la branche de travail** (*Clôture bloquée par une divergence*), qui n'écrit aucun historique déjà poussé.
- **Jamais** de trailer `Co-Authored-By` : les commits sont attribués à floSa seul. Tenu par `.githooks/commit-msg` et `.githooks/pre-push` depuis le lot 8.
- **Jamais** de `--no-verify` : les hooks du dépôt portent une règle, pas une gêne.
- Intégration dans `main` en **fast-forward uniquement**. La fusion d'`origin/main` se fait dans la **branche de travail**, jamais sur place dans `main` : c'est la branche, déjà fusionnée, qui avance `main` en fast-forward.
- **Une branche par conversation, un worktree par branche.** Plusieurs conversations peuvent vivre en parallèle, sur des domaines différents (*Conversations parallèles*). Les worktrees d'agents se nettoient après intégration.
- **Un déplacement se fait par `git mv`**, qui conserve l'historique — jamais par `rm` + création. Une suppression se demande. L'interdiction absolue de tout `rm`, elle, valait pendant la migration v3, close le 2026-09-06.

## Anti-patterns

- **Livrer un bloc en un ou deux gros commits** « parce que les pages se citent entre elles » : c'est la faute qui a coûté la réécriture de `main` le 2026-10-01. Un commit intermédiaire rouge est permis, un commit fourre-tout ne l'est pas.
- Committer sans avoir lu la sortie des validateurs — un vert supposé n'est pas un vert.
- **Ne lancer que `check_brain`** et croire le vault validé : `check_arbo` porte la règle du lot 3, et c'est elle qu'une page mal rangée viole.
- Committer après un `git fetch` qui a échoué : la divergence n'a pas été vérifiée.
- Passer un message de commit multi-lignes en `-m` : les backticks du texte sont exécutés par le shell, et la substitution est silencieuse.
- Contourner un hook avec `--no-verify` au lieu de traiter ce qu'il signale.
- Corriger un avertissement souple à la volée pour faire baisser le compteur, au lieu de le traiter comme un sujet — ou, symétriquement, ne pas voir que le compteur a **augmenté**.
- Régénérer `build_links` **avant** `build_mocs` : la carte des liens lit les wikilinks que `build_mocs` écrit dans les hubs, et une passe laisse `liens.md` périmé (mesuré). L'ancienne justification — « `build_mocs` et `build_links` lisent l'index » — était fausse depuis le lot 9.
- Après une divergence : commiter la fusion **sans régénérer** parce qu'elle s'est faite sans conflit (le compteur du catalogue sort faux, mesuré) ; résoudre un hub par `git checkout --ours -- <hub>` (les éditions de corps de l'autre côté disparaissent) ; annoncer le compte d'avertissements d'**avant** la fusion ; commiter un compteur fusionné sans avoir relu `git diff origin/main` ; forcer un push refusé au lieu de refaire un tour.
- Éditer une zone `<!-- AUTO -->` de hub à la main : la régénération l'écrase. Le corps du hub, lui, ne se régénère pas — c'est l'inverse qui est vrai, et personne ne le réparera à votre place.
- Utiliser `git checkout -- <fichier>` sur un fichier modifié mais non commité pour annuler une sonde : cela le ramène à `HEAD` et détruit le travail en cours. Défaire la sonde par l'édition inverse.
- Oublier qu'un fichier **créé et non suivi** n'apparaît ni dans `git diff HEAD` ni dans un patch qui en dérive. À l'intégration, compter les trois natures : modifiés, non suivis, supprimés.

## Voir aussi

- `enrichir-brain` — la capture, qui se termine en appelant ce skill. Sa règle de propagation dit **quoi** écrire ; celui-ci dit comment le clore.
- `CLAUDE.md`, section *L'identité git du vault* — la même règle d'identité, là où elle est lue à chaque conversation.
- `AI/audit/rapports/axe-3-skills.md` — les constats C2, C3 et C7 qui ont produit ce découpage.
- `AI/migration/lot-7-skills.md` — le lot qui a écrit cette version.
