---
role: brique
nom: frp
alias: [frp]
pitch: "Tunnel inverse (Apache-2.0) : publier un service placé derrière un NAT à travers un serveur joignable, en TCP, UDP, HTTP ou HTTPS."
categorie: network/acces-distant
famille: plateforme
domaines: [infra-ops]
licence_type: open-source
maturite: production
langage: Go
hosted: [self]
alternatives: ["[[Headscale]]", "[[NetBird]]"]
complements: []
tags: [reverse-proxy, networking, self-hosted]
url_docs: https://github.com/fatedier/frp#readme
url_repo: https://github.com/fatedier/frp
---

# frp

<!-- AUTO:BANDEAU:START -->
> Tunnel inverse (Apache-2.0) : publier un service placé derrière un NAT à travers un serveur joignable, en TCP, UDP, HTTP ou HTTPS.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Plateforme Go | open-source | self-hébergé | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Tunnel inverse : un serveur `frps` sur une machine joignable, un client `frpc` à côté du
service caché, qui ouvre la connexion vers le serveur. Le serveur relaie ensuite TCP, UDP, HTTP
ou HTTPS, au besoin par nom de domaine. Un mode pair à pair (`xtcp`) fait passer les données
directement entre clients, avec un serveur toujours nécessaire à la mise en relation.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Publier un service précis (SSH, interface web) sans ouvrir de port sur le site | Accès de personnes à tout un réseau : c'est le rôle d'un réseau maillé |
| Une petite machine joignable est disponible pour le relais | Aucune machine joignable : le serveur `frps` en exige une |

## Mise en œuvre

- Installation — binaires des releases
- Point d'entrée — `frps -c frps.toml` et `frpc -c frpc.toml`
- Prérequis — une machine joignable pour `frps`
- Exécution — deux processus, serveur et client
- Coût — gratuit, Apache-2.0

## Écosystème

### Alternatives

- [[Headscale]] — Serveur de contrôle auto-hébergé, libre (BSD-3), pour les clients Tailscale : réseau maillé WireGuard sans compte chez l'éditeur.
- [[NetBird]] — Réseau maillé WireGuard auto-hébergeable avec console web, SSO et règles d'accès ; client BSD-3, serveurs AGPL-3.0.

## Ressources

- Documentation — https://github.com/fatedier/frp#readme
- Dépôt — https://github.com/fatedier/frp

## Voir aussi

- [[Accès distant derrière un NAT]] — la notion du sujet
- [[Comparatif - Accès distant]] — ce qui départage les outils
