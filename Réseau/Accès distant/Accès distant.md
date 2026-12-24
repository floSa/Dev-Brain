---
role: hub
nom: Accès distant
alias: [vpn]
pitch: Atteindre une machine ou un service depuis un autre réseau, sans ouvrir de port sur le site.
domaines: [infra-ops]
tags: [vpn, networking]
---

# Accès distant

> Atteindre une machine ou un service depuis un autre réseau, sans ouvrir de port sur le site.

## Ce qu'il faut comprendre

- Deux besoins différents : faire entrer des personnes dans un réseau (réseau maillé) ou publier un service précis (tunnel inverse). [[Accès distant derrière un NAT]] en est la notion.

## Choisir

- Quelques machines, une adresse joignable → [[WireGuard]].
- Une équipe ou un parc → [[Headscale]] ou [[NetBird]] ([[Comparatif - Accès distant]]).
- Un seul service à publier → [[frp]].
- Décider qui accède à quoi, et isoler les appareils peu sûrs → [[Segmentation réseau et confiance zéro]].

<!-- AUTO:START -->
### Notions
- [[Accès distant derrière un NAT]] — domaines : infra-ops
- [[Segmentation réseau et confiance zéro]] — domaines : infra-ops

### Briques
- [[frp]] — Tunnel inverse (Apache-2.0) : publier un service placé derrière un NAT à travers un serveur joignable, en TCP, UDP, HTTP ou HTTPS.
- [[Headscale]] — Serveur de contrôle auto-hébergé, libre (BSD-3), pour les clients Tailscale : réseau maillé WireGuard sans compte chez l'éditeur.
- [[NetBird]] — Réseau maillé WireGuard auto-hébergeable avec console web, SSO et règles d'accès ; client BSD-3, serveurs AGPL-3.0.
- [[WireGuard]] — Protocole et outils VPN (GPL-2.0 dans le noyau Linux) : tunnel chiffré sur UDP, une paire de clés par machine, configuration courte, sans distribution de clés.

### Comparatifs
- [[Comparatif - Accès distant]]
<!-- AUTO:END -->
