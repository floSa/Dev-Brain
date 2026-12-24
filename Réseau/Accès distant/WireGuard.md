---
role: brique
nom: WireGuard
alias: [wireguard]
pitch: "Protocole et outils VPN (GPL-2.0 dans le noyau Linux) : tunnel chiffré sur UDP, une paire de clés par machine, configuration courte, sans distribution de clés."
categorie: network/acces-distant
famille: cli
domaines: [infra-ops]
licence_type: open-source
maturite: production
langage: C
os: "Linux, Windows, macOS, BSD, iOS, Android"
alternatives: []
complements: ["[[Headscale]]", "[[NetBird]]"]
tags: [vpn, networking, cryptography, self-hosted]
url_docs: https://www.wireguard.com/
url_repo: https://git.zx2c4.com/wireguard-linux
---

# WireGuard

<!-- AUTO:BANDEAU:START -->
> Protocole et outils VPN (GPL-2.0 dans le noyau Linux) : tunnel chiffré sur UDP, une paire de clés par machine, configuration courte, sans distribution de clés.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI C | open-source | en ligne de commande, rien à héberger | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Protocole de VPN qui encapsule des paquets IP dans UDP. Chaque machine a une paire de clés ;
chaque clé publique est liée à la liste des adresses qu'elle peut utiliser dans le tunnel, qui
sert à la fois de table de routage et de filtre d'entrée. La distribution des clés et de la
configuration est hors du protocole : elles s'échangent à la main, comme des clés SSH.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Relier quelques machines ou deux sites, avec une configuration lisible | Dizaines de postes à enrôler et à retirer : aucune gestion centrale des clés |
| Une des machines a une adresse joignable | Aucune machine joignable et NAT des deux côtés : pas de traversée de NAT intégrée |

## Mise en œuvre

- Installation — paquet `wireguard-tools` de la distribution, ou installeur officiel
- Point d'entrée — commandes `wg` et `wg-quick`
- Prérequis — échange préalable des clés publiques ; `PersistentKeepalive` pour une machine derrière un NAT
- Exécution — dans le noyau sous Linux, Windows, FreeBSD et OpenBSD ; en espace utilisateur ailleurs (`wireguard-go`)
- Coût — gratuit ; noyau en GPL-2.0, autres implémentations sous licences libres diverses

## Écosystème

### Compléments

- [[Headscale]] — Serveur de contrôle auto-hébergé, libre (BSD-3), pour les clients Tailscale : réseau maillé WireGuard sans compte chez l'éditeur.
- [[NetBird]] — Réseau maillé WireGuard auto-hébergeable avec console web, SSO et règles d'accès ; client BSD-3, serveurs AGPL-3.0.

## Ressources

- Documentation — https://www.wireguard.com/
- Dépôt — https://git.zx2c4.com/wireguard-linux

## Voir aussi

- [[Accès distant derrière un NAT]] — la notion du sujet
- [[Comparatif - Accès distant]] — ce qui départage les outils
