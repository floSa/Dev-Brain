---
role: brique
nom: NetBird
alias: [netbird]
pitch: "Réseau maillé WireGuard auto-hébergeable avec console web, SSO et règles d'accès ; client BSD-3, serveurs AGPL-3.0."
categorie: network/acces-distant
famille: plateforme
domaines: [infra-ops]
licence_type: open-source
maturite: production
langage: Go
hosted: [self, managed]
alternatives: ["[[Headscale]]", "[[frp]]"]
complements: ["[[WireGuard]]"]
tags: [vpn, networking, self-hosted, sso]
url_docs: https://docs.netbird.io/
url_repo: https://github.com/netbirdio/netbird
---

# NetBird

<!-- AUTO:BANDEAU:START -->
> Réseau maillé WireGuard auto-hébergeable avec console web, SSO et règles d'accès ; client BSD-3, serveurs AGPL-3.0.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Plateforme Go | open-source | self-hébergé ou managé | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Réseau privé maillé construit sur WireGuard : un service de gestion tient l'état du réseau et
les règles d'accès, un service de signalisation met les machines en relation (ICE, STUN), et un
service de relais achemine le trafic quand la connexion directe échoue. La console web gère les utilisateurs,
les groupes et le SSO.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Accès d'une équipe avec règles par groupe et SSO | Serveur sans adresse publique ni nom de domaine : les deux sont demandés |
| Console web souhaitée, serveur chez soi | AGPL-3.0 refusée : les serveurs de gestion, de signalisation et de relais en relèvent |

## Mise en œuvre

- Installation — script officiel avec Docker Compose
- Point d'entrée — la console web, puis le client `netbird`
- Prérequis — une VM d'au moins 1 CPU et 2 Go, joignable en TCP 443 et en UDP 3478, avec un domaine public ; le port TCP 80 doit seulement être libre sur la VM
- Exécution — serveurs auto-hébergés ; une offre hébergée existe
- Coût — gratuit en auto-hébergement

## Écosystème

### Alternatives

- [[Headscale]] — Serveur de contrôle auto-hébergé, libre (BSD-3), pour les clients Tailscale : réseau maillé WireGuard sans compte chez l'éditeur.
- [[frp]] — Tunnel inverse (Apache-2.0) : publier un service placé derrière un NAT à travers un serveur joignable, en TCP, UDP, HTTP ou HTTPS.

### Compléments

- [[WireGuard]] — Protocole et outils VPN (GPL-2.0 dans le noyau Linux) : tunnel chiffré sur UDP, une paire de clés par machine, configuration courte, sans distribution de clés.

## Ressources

- Documentation — https://docs.netbird.io/
- Dépôt — https://github.com/netbirdio/netbird

## Voir aussi

- [[Accès distant derrière un NAT]] — la notion du sujet
- [[Comparatif - Accès distant]] — ce qui départage les outils
- [[Segmentation réseau et confiance zéro]] — à quoi chacun a droit une fois connecté
