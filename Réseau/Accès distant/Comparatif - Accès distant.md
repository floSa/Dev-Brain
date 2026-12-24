---
role: comparatif
nom: Comparatif - Accès distant
categorie: network/acces-distant
tags: [vpn]
---

# Comparatif - Accès distant

> On tranche sur : qui joint quoi, qui distribue les clés, et ce qu'il faut exposer sur Internet.

![[Comparatif - Accès distant.base]]

## Ce qui départage

- [[WireGuard]] — le tunnel seul : aucune gestion des clés ni traversée de NAT, et rien d'autre à exploiter.
- [[Headscale]] — garde les clients Tailscale et ne remplace que le serveur de contrôle ; un seul réseau par instance.
- [[NetBird]] — console web, groupes et SSO livrés avec ; en échange, un serveur (gestion, signalisation et relais), une console et un proxy inverse à héberger.

## Voir aussi

- [[Comparatifs]] — le hub qui réunit tous les comparatifs du brain, groupés par domaine.
- [[Segmentation réseau et confiance zéro]] — découper le réseau et décider qui accède à quoi.
