---
role: brique
nom: Headscale
alias: [headscale]
pitch: "Serveur de contrôle auto-hébergé, libre (BSD-3), pour les clients Tailscale : réseau maillé WireGuard sans compte chez l'éditeur."
categorie: network/acces-distant
famille: plateforme
domaines: [infra-ops]
licence_type: open-source
maturite: beta
langage: Go
hosted: [self]
scaling: single-node
alternatives: ["[[NetBird]]", "[[frp]]"]
complements: ["[[WireGuard]]"]
tags: [vpn, networking, self-hosted]
url_docs: https://headscale.net/stable/
url_repo: https://github.com/juanfont/headscale
---

# Headscale

<!-- AUTO:BANDEAU:START -->
> Serveur de contrôle auto-hébergé, libre (BSD-3), pour les clients Tailscale : réseau maillé WireGuard sans compte chez l'éditeur.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Plateforme Go | open-source | self-hébergé · mono-nœud | beta | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Réimplémentation libre du serveur de contrôle de Tailscale : il échange les clés publiques
WireGuard entre les machines, attribue les adresses et annonce les routes. Les machines gardent
les clients Tailscale et se parlent directement quand le NAT le permet, sinon par un relais
DERP. Un seul réseau privé par serveur, pensé pour un usage personnel ou une petite structure.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Réseau maillé chez soi ou dans une petite équipe, sans compte chez un tiers | Plusieurs réseaux isolés sur le même serveur : un seul par instance |
| Clients Tailscale déjà connus des utilisateurs | Interface graphique du client entièrement libre exigée sur Windows, macOS ou iOS : elle est propriétaire |

## Mise en œuvre

- Installation — binaire ou paquet officiel ; le projet ne prend pas en charge le conteneur
- Point d'entrée — `headscale generate config`, puis la commande `headscale`
- Prérequis — une adresse joignable en HTTPS, sans reverse proxy (non pris en charge)
- Exécution — un processus sur une machine ; les relais DERP publics de Tailscale sont utilisés tant que le relais embarqué n'est pas activé seul
- Coût — gratuit, BSD-3-Clause

## Écosystème

### Alternatives

- [[NetBird]] — Réseau maillé WireGuard auto-hébergeable avec console web, SSO et règles d'accès ; client BSD-3, serveurs AGPL-3.0.
- [[frp]] — Tunnel inverse (Apache-2.0) : publier un service placé derrière un NAT à travers un serveur joignable, en TCP, UDP, HTTP ou HTTPS.

### Compléments

- [[WireGuard]] — Protocole et outils VPN (GPL-2.0 dans le noyau Linux) : tunnel chiffré sur UDP, une paire de clés par machine, configuration courte, sans distribution de clés.

## Ressources

- Documentation — https://headscale.net/stable/
- Dépôt — https://github.com/juanfont/headscale

## Voir aussi

- [[Accès distant derrière un NAT]] — la notion du sujet
- [[Comparatif - Accès distant]] — ce qui départage les outils
- [[Segmentation réseau et confiance zéro]] — à quoi chacun a droit une fois connecté
