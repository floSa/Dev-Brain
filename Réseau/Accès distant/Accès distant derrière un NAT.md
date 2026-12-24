---
role: notion
nom: Accès distant derrière un NAT
alias: [accès distant, traversée de NAT, VPN maillé, tunnel inverse]
categorie: network/acces-distant
domaines: [infra-ops]
tags: [vpn, networking, self-hosted]
---

# Accès distant derrière un NAT

## Aperçu

- Atteindre une machine placée derrière une box ou un pare-feu, qui refuse les connexions entrantes.
- Trois réponses : ouvrir un port, faire se joindre les deux côtés par un réseau privé, ou faire sortir la machine vers un serveur joignable qui relaie.

## Concepts clés

### Traversée de NAT
- Chaque côté découvre son adresse publique auprès d'un serveur STUN (RFC 8489), puis essaie les chemins possibles (ICE, RFC 8445).
- Quand aucun chemin direct ne passe, le trafic transite par un relais (TURN, RFC 8656, ou relais propre à l'outil).

### Réseau maillé
- Un serveur de contrôle distribue les clés et les règles ; les données vont de machine à machine, chiffrées par WireGuard.

### Tunnel inverse
- La machine cachée ouvre elle-même une connexion sortante vers un serveur joignable, qui lui renvoie les demandes. Le service devient visible de qui atteint ce serveur.

## En pratique

- Accès de personnes à des machines : réseau maillé ([[Headscale]], [[NetBird]]).
- Publication d'un service précis : tunnel inverse (frp), avec authentification devant le service.
- Un tunnel chiffré n'est pas un contrôle d'accès : restreindre qui joint quoi.

## Approches voisines & alternatives

- [[WireGuard]] — le tunnel chiffré sous les réseaux maillés.
- [[Headscale]], [[NetBird]] — le plan de contrôle autour de ce tunnel.
- [[Reverse proxy et TLS]] — exposer une application au public, un autre besoin.

## Pour aller plus loin

- Donenfeld, *WireGuard: Next Generation Kernel Network Tunnel*, NDSS 2017 : https://www.wireguard.com/papers/wireguard.pdf
- RFC 8445 (ICE) : https://www.rfc-editor.org/rfc/rfc8445
- RFC 8489 (STUN) : https://www.rfc-editor.org/rfc/rfc8489
- Tailscale, *How NAT traversal works* : https://tailscale.com/blog/how-nat-traversal-works
