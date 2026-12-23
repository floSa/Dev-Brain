---
role: brique
nom: bubblewrap
alias: [bwrap, containers/bubblewrap]
pitch: "Outil en ligne de commande Linux (`bwrap`, LGPL) qui lance un programme dans un espace isolé construit à la volée — racine vide dont on monte seulement ce qu'on autorise, espaces de noms séparés, sans root ; brique commune de Flatpak et de sandbox-runtime, mais pas une politique : la protection dépend entièrement des arguments qu'on lui passe."
categorie: security/ia
famille: cli
licence_type: open-source
maturite: production
langage: C
alternatives: ["[[gVisor]]"]
complements: ["[[sandbox-runtime]]"]
tags: [sandbox, ai-security, agents]
url_docs: https://github.com/containers/bubblewrap#readme
url_repo: https://github.com/containers/bubblewrap
---

# bubblewrap

<!-- AUTO:BANDEAU:START -->
> Outil en ligne de commande Linux (`bwrap`, LGPL) qui lance un programme dans un espace isolé construit à la volée — racine vide dont on monte seulement ce qu'on autorise, espaces de noms séparés, sans root ; brique commune de Flatpak et de sandbox-runtime, mais pas une politique : la protection dépend entièrement des arguments qu'on lui passe.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI C | open-source | en ligne de commande, rien à héberger | production | à jour · 2026-10-16 |
<!-- AUTO:BANDEAU:END -->

## Définition

Outil en ligne de commande (`bwrap`) qui lance un programme dans un **espace isolé**. Il crée une racine vide, invisible de la machine hôte, puis on y monte à la demande les seuls dossiers voulus (en lecture seule ou non) et on sépare les identifiants de processus, le réseau ou les utilisateurs. Il s'appuie sur les espaces de noms utilisateur du noyau Linux : n'importe quel utilisateur s'en sert, sans root. Pour un agent de code, il sert à confiner un script ou un serveur MCP à un dossier de projet, réseau coupé, sans Docker.

C'est une **brique de construction**, pas un bac à sable prêt à l'emploi. Son README le dit : la protection entre le programme confiné et l'hôte est « entièrement déterminée par les arguments » qu'on lui passe, et le programme qui les compose (Flatpak, un script, [[sandbox-runtime]]) porte le modèle de sécurité. Principe : [[Isolation par politique déclarative]].

Relevé le 2026-12-20 : texte de la licence lu dans `COPYING` (LGPL 2.1), en-tête de `bubblewrap.c` « version 2 ou, à votre choix, toute version ultérieure » ; GitHub ne détecte pas de licence (`NOASSERTION`), d'où cette lecture directe. v0.13.1 publiée le 2026-10-14, dépôt créé en 2016, environ 10 000 étoiles. Le mode setuid d'origine a été retiré : seuls les espaces de noms non privilégiés restent.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Confiner un script, un agent ou un serveur MCP **sur un poste Linux ou WSL2** : une commande, aucun démon, sans root | Une **politique clé en main** est voulue (liste de domaines, filtre réseau, identifiants masqués) → [[sandbox-runtime]], qui compose les arguments et ajoute un proxy |
| Un outil **déjà présent** dans les dépôts de la plupart des distributions Linux (README) | Du code franchement hostile ou multi-locataire : le noyau reste **partagé** → un noyau applicatif ([[gVisor]]) ou une microVM ([[E2B]]) |
| Bâtir son propre harnais : `bwrap` est la couche basse, simple à auditer | macOS ou Windows natif : il repose sur les espaces de noms Linux (sous Windows, passer par WSL2) |

## Mise en œuvre

- Installation — paquet de la distribution ; sinon compilation avec meson (`meson setup`, `meson compile`, `meson install`)
- Point d'entrée — `bwrap --ro-bind /usr /usr --symlink usr/lib64 /lib64 --proc /proc --dev /dev --unshare-pid --new-session bash` (exemple du README, volontairement incomplet) ; options `--bind`, `--unshare-net`, `--unshare-all`
- Prérequis — Linux avec les espaces de noms utilisateur non privilégiés activés ; sur Ubuntu 24.04 et plus, AppArmor peut les restreindre (voir la fiche [[sandbox-runtime]])
- Exécution — en local, un processus enfant ; la racine du bac à sable est un `tmpfs` détruit à la sortie du dernier processus
- Coût — gratuit

## Limites à connaître

- **Aucune politique par défaut.** Un `bwrap` lancé sans montage restrictif n'isole presque rien : le niveau de protection est celui des arguments.
- **`--new-session` est nécessaire** si aucun filtre seccomp ne bloque l'ioctl `TIOCSTI` : sans lui, un programme confiné peut injecter des commandes dans le terminal hôte (CVE-2017-5226, README).
- **Tout ce qui est monté peut servir à escalader.** Un socket D-Bus monté dans le bac à sable permet d'exécuter des commandes via systemd ; le README renvoie vers `xdg-dbus-proxy` pour filtrer.
- **Le réseau se coupe ou s'ouvre**, il ne se filtre pas par domaine : c'est le rôle du proxy de [[sandbox-runtime]].
- Le noyau est partagé avec l'hôte : une faille du noyau passe la frontière.

## Écosystème

### Alternatives

- [[gVisor]] — Noyau applicatif de Google, écrit en Go et exécuté en espace utilisateur (Apache-2.0) — intercepte les appels système d'un conteneur à la place du noyau de l'hôte, via le runtime OCI `runsc` branché sur Docker, containerd ou Kubernetes ; une isolation plus forte qu'un conteneur ordinaire sans machine virtuelle, avec prise en charge des GPU NVIDIA (CUDA) par proxy. — une frontière plus solide au prix d'un runtime à installer ; il propose lui-même une commande `runsc bwrap` qui reprend les options de bubblewrap.

### Compléments

- [[sandbox-runtime]] — Outil en ligne de commande et bibliothèque de bac à sable léger d'Anthropic (Apache-2.0, préversion bêta) — restrictions de fichiers et de réseau au niveau du système d'exploitation, sans conteneur : Seatbelt sur macOS, bubblewrap sur Linux, proxy HTTP et SOCKS5 à liste de domaines ; Windows en alpha. — compose les arguments de `bwrap` à partir d'un fichier de politique et ajoute le filtrage réseau.

## Ressources

- Documentation — https://github.com/containers/bubblewrap#readme
- Dépôt — https://github.com/containers/bubblewrap

## Voir aussi

- [[Isolation par politique déclarative]] — le principe : fichiers, réseau, identifiants, politique par défaut refus
- [[Sandboxing de code généré]] — conteneur, gVisor, microVM : la solidité du mur
- [[Garde-fous hors modèle]] — l'isolation parmi les quatre mécanismes
- [[Comparatif - Isolation d'exécution d'un agent]] — les mises en œuvre côte à côte, sans classement
- [[Systèmes IA]] — le hub du dossier
