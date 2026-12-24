---
nom: INSTALL
role: gouvernance
created: 2026-05-20
modified: 2026-12-24
tags: [meta]
---

# Guide d'installation — DevBrain

Le DevBrain sert à deux lecteurs : **tes agents de code**, qui l'interrogent en ligne de commande, et
**toi**, dans Obsidian. Aucun plugin, aucune clé, aucun serveur à lancer.

| Étape | Pour qui | Obligatoire |
|---|---|---|
| [1. Pré-requis](#1-pré-requis) | tous | oui |
| [2. Cloner le dépôt](#2-cloner-le-dépôt) | tous | oui |
| [3. Brancher tes agents](#3-brancher-tes-agents) | agents | oui |
| [3.5. Activer les hooks git](#35-activer-les-hooks-git--obligatoire) | tous | oui |
| [4. Ouvrir dans Obsidian](#4-ouvrir-dans-obsidian) | toi | non |
| [5. Vérifier](#5-vérifier) | tous | oui |
| [6. Dépannage](#6-dépannage) | tous | au besoin |

---

## 1. Pré-requis

| Outil | Vérification | Sert à |
|---|---|---|
| [Git](https://git-scm.com/downloads) | `git --version` | récupérer et mettre à jour le dépôt |
| [`uv`](https://docs.astral.sh/uv/getting-started/installation/) | `uv --version` | installer Python et lancer les scripts de contrôle |
| Un agent de code | — | Claude Code, Antigravity, OpenCode, ou tout agent qui lance une commande |
| [Obsidian](https://obsidian.md/download) 1.10 ou plus | ouvrir l'application | lire le vault, facultatif |

Python n'est pas à installer à part : `uv python install` s'en charge.

---

## 2. Cloner le dépôt

```bash
git clone https://github.com/floSa/Dev-Brain.git ~/mes_projets/Productivite/Dev-Brain
```

Cet emplacement est trouvé tout seul par les skills. Ailleurs, déclarer le chemin :
`export DEVBRAIN_PATH=/chemin/vers/Dev-Brain`.

---

## 3. Brancher tes agents

Les skills sont dans `.claude/skills/`. Lancé dans le vault, Claude Code les charge seul. Pour les
avoir **dans tous tes projets**, les rendre visibles depuis le dossier de skills de chaque agent :

| Agent | Dossier de skills | Mode |
|---|---|---|
| Claude Code | `~/.claude/skills` | lien : un `git pull` suffit |
| Antigravity | `~/.gemini/config/skills` | copie : à refaire après une mise à jour |
| OpenCode | `~/.config/opencode/skills` | copie : à refaire après une mise à jour |

```bash
cd ~/mes_projets/Productivite/Dev-Brain
mkdir -p ~/.claude/skills && ln -sfn "$PWD"/.claude/skills/* ~/.claude/skills/
```

```bash
mkdir -p ~/.config/opencode/skills && cp -r .claude/skills/* ~/.config/opencode/skills/
```

Un agent sans skills peut lancer la commande lui-même :

```bash
python3 .claude/skills/consulter-brain/scripts/brain.py chercher "chunking RAG"
```

Ce que fait chaque skill : [README](README.md#comment-on-lalimente-comment-on-lutilise).

---

## 3.5. Activer les hooks git — **obligatoire**

À faire **une fois par clone**, juste après le `git clone`, et avant le premier commit.

```bash
git config core.hooksPath .githooks
```

Vérifier que c'est pris :

```bash
git config core.hooksPath        # doit répondre : .githooks
```

### À quoi ça sert

DevBrain est un dépôt **personnel**. Claude Code annonce à chaque conversation l'adresse
e-mail qui identifie l'utilisateur auprès de l'outil — et cette adresse peut être une adresse
**professionnelle**. Une conversation a déjà signé cinq commits du vault avec l'adresse pro.
Une fois poussés, ces commits font entrer l'adresse dans les **contributeurs GitHub** du dépôt,
d'où elle ne se retire pas sans réécriture d'historique.

La consigne écrite existait déjà dans `CLAUDE.md`. Elle n'a pas suffi. **Trois** hooks,
versionnés dans `.githooks/`, la tiennent désormais mécaniquement — deux sur l'identité, un
sur le message :

| Hook | Ce qu'il fait |
|---|---|
| `pre-commit` | refuse un commit dont l'**auteur** ou le **committer** contient `aosis.net`. Lit l'identité effective (`git var`), donc couvre aussi `-c user.email=…`, `--author=…` et `GIT_AUTHOR_EMAIL=…`. Refuse en plus de committer si `commit-msg` **n'est pas installé** sous le `core.hooksPath` actif — une installation partielle ne doit pas faire disparaître le garde-fou en silence |
| `commit-msg` | refuse un message portant un trailer **`Co-Authored-By`** : les commits du vault sont à floSa seul. Insensible à la casse ; un trailer **commenté** (`# Co-Authored-By: …`) passe, puisque git le retirera |
| `pre-push` | refuse de **pousser** un commit fautif — identité **ou** trailer —, quelle que soit son origine : `--no-verify`, un `rebase` qui rejoue une identité, un commit importé d'un autre clone ou d'un worktree où les hooks n'étaient pas actifs |

**Pourquoi le trailer a son propre hook, et pas une ligne dans `pre-commit`** : git exécute
`pre-commit` **avant** de composer le message. À cet instant, `COMMIT_EDITMSG` porte encore le
message du commit *précédent* — un test placé là ne verrait rien, et une règle qui ne trouve
jamais rien ressemble à une règle satisfaite. `commit-msg` est le seul hook à recevoir le
message (en `$1`). C'est ce trou qui a laissé passer **cinq commits** du lot 6 — 859cc55,
2b6dde7, f23d72f, aaeda03, b18a4e3 : les hooks cherchaient une adresse dans l'identité, et
personne ne lisait le message. Ces cinq-là sont déjà poussés ; les hooks garantissent qu'il n'y
en aura pas un sixième.

**Git ne lit `.githooks/` qu'après la commande ci-dessus.** Sans elle, les hooks sont bien dans
le dépôt mais ne s'exécutent pas — et c'est pire qu'aucun garde-fou, parce qu'on le croit actif.
Un **worktree** frais hérite de la config du dépôt principal, mais un **clone** neuf, non :
refaire la commande.

### Poser l'identité du dépôt

Les hooks vérifient ; ils ne configurent rien. L'identité, elle, se pose une fois :

```bash
git config --local user.name  "floSa"
git config --local user.email "<ton adresse perso>"
```

`--local` est important : la config **du dépôt** prime sur la config globale de la machine,
qui peut très bien porter une adresse pro pour d'autres projets.

### Si un hook refuse

Ce n'est pas un incident à contourner, c'est la règle qui fonctionne. Le message dit quelle
identité a été refusée et laquelle est attendue. **Ne pas utiliser `--no-verify`** : corriger
l'identité, puis recommencer.

```bash
git commit --amend --reset-author --no-edit   # ré-attribue le dernier commit
```

Pour plusieurs commits déjà faits, en parler à floSa avant de réécrire quoi que ce soit — une
réécriture d'historique ne se décide pas seule (cf.
`.claude/skills/cloturer-brain/SKILL.md`, *Politique git du vault*).

---

## 4. Ouvrir dans Obsidian

1. Lancer Obsidian, puis **Ouvrir un dossier comme coffre** et choisir le dossier `Dev-Brain`.

   ![Sélecteur de coffre Obsidian](docs/install/img/02-welcome-vault-picker.png)

2. **Laisser le mode restreint activé** : aucun plugin n'est nécessaire.
3. Activer les couleurs : **Réglages → Apparence → Extraits CSS → `roles`**.

   ![Extrait CSS roles activé](docs/install/img/27-snippet-roles-active.png)

4. Placer la liste des pages liées et le petit graphe à droite :
   [Remettre la fenêtre en place](docs/guide-obsidian.md#remettre-la-fenêtre-en-place).

Le résultat, et comment s'en servir : [Se repérer dans Obsidian](docs/guide-obsidian.md).

![Les trois zones de la fenêtre](docs/img/obsidian/trois-zones.png)

Les couleurs du grand graphe sont déjà dans le dépôt, il n'y a rien à saisir. Leur détail est dans
[obsidian-graph.md](Documentation/perso/obsidian-graph.md).

---

## 5. Vérifier

**La recherche répond** (premier résultat attendu : une page sur le chunking) :

```bash
python3 .claude/skills/consulter-brain/scripts/brain.py chercher "chunking RAG" --max 3
```

**L'agent s'en sert** : dans un autre projet, demander « que dit le brain sur le chunking ? ». Il doit
lancer `consulter-brain` et citer une page.

**Le vault est sain** :

```bash
uv run AI/scripts/check_brain.py
```

Attendu : `OK — aucune violation dure`.

**Obsidian affiche les tableaux** : ouvrir la page `Explorer`. Une liste d'outils doit apparaître.

---

## 6. Dépannage

### L'agent répond « DevBrain introuvable »

Le dépôt n'est pas à un emplacement connu : définir `DEVBRAIN_PATH` (étape 2).

### L'agent ne consulte pas le brain de lui-même

Vérifier que `consulter-brain` est dans son dossier de skills (étape 3). Sinon, le nommer dans la
demande : « consulte le brain ».

### L'arborescence n'est pas colorée

L'extrait `roles` n'est pas activé (étape 4). S'il l'est, recharger avec `Ctrl+R`.

### Une liste apparaît comme du texte brut

Obsidian est trop ancien : les tableaux demandent la version 1.10 ou plus.

### Un commit est refusé : « identité professionnelle sur un dépôt personnel »

C'est le hook `pre-commit` (§3.5), et il fait son travail. Le message nomme l'adresse refusée et
celle attendue. Pose l'identité locale du dépôt puis recommence — **pas de `--no-verify`** :

```bash
git config --local user.email "<ton adresse perso>"
git commit --amend --reset-author --no-edit
```

### Les hooks ne se déclenchent jamais

`git config core.hooksPath` ne répond rien : la commande de §3.5 n'a pas été passée sur ce
clone. Les hooks sont dans le dépôt, mais git ne regarde pas `.githooks/` par défaut.

```bash
git config core.hooksPath .githooks
```

Sous Windows, vérifie aussi que les fichiers de `.githooks/` sont bien en **LF** et non en CRLF : un
`#!/bin/sh` suivi d'un CR fait chercher un interpréteur `/bin/sh
` qui n'existe pas.
`.gitattributes` épingle `.githooks/** text eol=lf` pour l'éviter ; si le fichier a été édité
hors de git, `git checkout -- .githooks/` le remet d'aplomb.
