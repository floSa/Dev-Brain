---
role: brique
nom: gVisor
alias: [runsc, google/gvisor, application kernel]
pitch: "Noyau applicatif de Google, écrit en Go et exécuté en espace utilisateur (Apache-2.0) — intercepte les appels système d'un conteneur à la place du noyau de l'hôte, via le runtime OCI `runsc` branché sur Docker, containerd ou Kubernetes ; une isolation plus forte qu'un conteneur ordinaire sans machine virtuelle, avec prise en charge des GPU NVIDIA (CUDA) par proxy."
categorie: security/ia
famille: plateforme
licence_type: open-source
maturite: production
langage: Go
hosted: [self]
scaling: single-node
alternatives: ["[[bubblewrap]]"]
complements: []
tags: [sandbox, ai-security, container]
url_docs: https://gvisor.dev/docs/
url_repo: https://github.com/google/gvisor
---

# gVisor

<!-- AUTO:BANDEAU:START -->
> Noyau applicatif de Google, écrit en Go et exécuté en espace utilisateur (Apache-2.0) — intercepte les appels système d'un conteneur à la place du noyau de l'hôte, via le runtime OCI `runsc` branché sur Docker, containerd ou Kubernetes ; une isolation plus forte qu'un conteneur ordinaire sans machine virtuelle, avec prise en charge des GPU NVIDIA (CUDA) par proxy.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Plateforme Go | open-source | self-hébergé · mono-nœud | production | à jour · 2026-12-23 |
<!-- AUTO:BANDEAU:END -->

## Définition

Noyau applicatif (*application kernel*) écrit en Go, qui tourne en espace utilisateur. Un conteneur lancé avec gVisor ne parle pas au noyau Linux de la machine : ses appels système sont traités par ce noyau intermédiaire. Le README précise que ce n'est ni un filtre d'appels système, ni une machine virtuelle. Il se branche comme runtime OCI (`runsc`) sur Docker, containerd, CRI-O et Kubernetes : l'image reste la même, seule l'option `--runtime=runsc` change.

Place dans l'échelle d'isolation : au-dessus d'un conteneur ordinaire, qui partage tout le noyau, et en dessous d'une microVM, qui a son propre noyau et son matériel virtuel ([[E2B]]). Pour un agent qui exécute du code généré, c'est le compromis décrit dans [[Sandboxing de code généré]].

Relevé le 2026-12-20 : licence Apache-2.0 lue dans le fichier `LICENSE` ; version `release-20261214.0` du 2026-12-16 ; environ 20 000 étoiles.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Du code **non fiable ou généré** doit tourner sur des conteneurs déjà en place (Docker, Kubernetes) et un noyau partagé paraît trop exposé | Un **processus local** à confiner, sur un poste, sans Docker → [[bubblewrap]] ou [[sandbox-runtime]] |
| Le **multi-locataire** sur une même machine : plusieurs utilisateurs ou agents, sans microVM | Un **noyau dédié** par exécution est exigé → microVM ([[E2B]]) |
| Une charge qui n'a pas besoin de tous les appels système Linux | Une charge qui dépend d'appels système ou de fonctions du noyau non pris en charge : à tester avant |
| Des GPU NVIDIA à exposer à un conteneur isolé (option `--nvproxy`) | Des performances d'entrées-sorties maximales : l'interception a un coût, à mesurer sur sa charge |

## Mise en œuvre

- Installation — dépôt apt du projet : `apt-get install runsc` configure Docker ; sinon `sudo runsc install` puis redémarrage du démon Docker
- Point d'entrée — `docker run --runtime=runsc <image>` ; sous Kubernetes, une `RuntimeClass` pointant vers `runsc`
- Prérequis — Linux 5.9 ou plus, x86_64 ou ARM64 ; plateformes d'interception au choix (KVM, systrap, ptrace)
- Exécution — sur la machine hôte, un processus `runsc` par bac à sable ; mode sans root documenté
- Coût — gratuit

## Limites à connaître

- **Compatibilité partielle.** Tous les appels système Linux ne sont pas implémentés : une application peut échouer sous `runsc` alors qu'elle passe sous `runc`. Tester avant de généraliser.
- **Surcoût d'interception** sur les charges riches en appels système et en entrées-sorties ; à mesurer sur sa propre charge.
- **GPU : versions de pilote présélectionnées.** La prise en charge (`nvproxy`) vise le pilote NVIDIA ouvert, sur des versions précises ; vérifier la table de compatibilité du projet avant de compter dessus pour de l'entraînement ou de l'inférence.
- **Ne remplace pas la politique.** gVisor durcit la frontière du conteneur ; les fichiers, le réseau et les identifiants exposés restent à restreindre ([[Isolation par politique déclarative]]).

## Écosystème

### Alternatives

- [[bubblewrap]] — Outil en ligne de commande Linux (`bwrap`, LGPL) qui lance un programme dans un espace isolé construit à la volée — racine vide dont on monte seulement ce qu'on autorise, espaces de noms séparés, sans root ; brique commune de Flatpak et de sandbox-runtime, mais pas une politique : la protection dépend entièrement des arguments qu'on lui passe. — un processus local, sans démon ni image de conteneur, mais le noyau de l'hôte reste partagé.

## Ressources

- Documentation — https://gvisor.dev/docs/
- Dépôt — https://github.com/google/gvisor

## Voir aussi

- [[Sandboxing de code généré]] — conteneur, gVisor, microVM : la solidité du mur
- [[Isolation par politique déclarative]] — ce que gVisor ne règle pas : fichiers, réseau, identifiants
- [[Comparatif - Isolation d'exécution d'un agent]] — les mises en œuvre côte à côte, sans classement
- [[Systèmes IA]] — le hub du dossier
