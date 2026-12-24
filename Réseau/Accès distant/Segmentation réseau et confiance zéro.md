---
role: notion
nom: Segmentation réseau et confiance zéro
alias: [segmentation du réseau, segmentation réseau, cloisonnement réseau, VLAN, microsegmentation, confiance zéro, zero trust, ZTNA]
categorie: network/acces-distant
domaines: [infra-ops]
tags: [networking, vpn, self-hosted]
---

# Segmentation réseau et confiance zéro

## Aperçu

- **Segmenter**, c'est couper un réseau en zones et contrôler ce qui passe de l'une à l'autre. Un appareil piraté reste alors enfermé dans sa zone.
- La **confiance zéro** (*zero trust*) va plus loin : être « à l'intérieur » du réseau ne donne aucun droit. Chaque accès se vérifie, selon la personne et l'appareil.
- Les deux se complètent : la première limite les dégâts, la seconde décide qui entre.

## Concepts clés

### Le problème : le réseau plat
Dans un réseau **plat**, toutes les machines peuvent se joindre. C'est le cas par défaut derrière une box. Une ampoule connectée mal protégée peut alors servir de porte d'entrée vers le serveur de fichiers. Passer ainsi d'une machine à l'autre s'appelle le **mouvement latéral**.

### Les VLAN : des réseaux séparés sur le même câblage
- Un **VLAN** (*réseau local virtuel*) découpe un réseau physique en plusieurs réseaux logiques. Les machines de deux VLAN ne se voient plus directement, même branchées sur le même boîtier.
- Il faut un matériel qui sait le faire. À défaut, le réseau Wi-Fi « invité » de certaines box est une version simplifiée de la même idée.

### Le pare-feu entre les zones
- Le VLAN sépare, le **pare-feu** décide. Il laisse passer ou bloque selon l'origine, la destination et le port, c'est-à-dire le numéro qui désigne un service.
- La règle de base : tout est interdit, sauf ce qu'on autorise. Le [NCSC néo-zélandais](https://www.ncsc.govt.nz/protect-your-organisation/network-separation-and-segmentation/) le dit nettement : la séparation ne marche que si le trafic est bloqué par défaut.
- Des VLAN reliés par un pare-feu qui laisse tout passer ne protègent de rien.

### L'accès par identité
- Le [NIST](https://csrc.nist.gov/pubs/sp/800/207/final), l'institut américain des normes, pose le principe : aucune confiance accordée du seul fait de l'emplacement sur le réseau. L'accès se donne ressource par ressource, avec le moins de droits possible.
- Concrètement, la règle ne dit plus « l'adresse 192.168.1.20 peut joindre le serveur ». Elle dit « Alice, depuis son portable à jour, peut joindre ce service ».
- La **microsegmentation** pousse le découpage jusqu'à de très petites zones, parfois une seule application. La [CISA](https://www.cisa.gov/resources-tools/resources/microsegmentation-zero-trust-part-one-introduction-and-planning), l'agence américaine de cybersécurité, la présente comme une pièce de la confiance zéro.

## En pratique

### Cas d'une maison avec un serveur et des objets connectés
La [NSA](https://media.defense.gov/2023/Feb/22/2003165170/-1/-1/0/CSI_BEST_PRACTICS_FOR_SECURING_YOUR_HOME_NETWORK.PDF) conseille au minimum trois réseaux Wi-Fi : principal, invités, objets connectés. Avec un serveur, une quatrième zone est utile. L'exemple suivant est un point de départ, à adapter :

| Zone | Contient | Peut joindre |
|---|---|---|
| **Personnelle** | ordinateurs, téléphones | le serveur, les objets, Internet |
| **Serveur** | services hébergés chez soi | Internet pour ses mises à jour, les objets qu'il pilote |
| **Objets** | caméras, ampoules, télé | Internet si l'objet en a besoin, rien d'autre |
| **Invités** | appareils de passage | Internet seulement |

- Le sens compte : le téléphone peut appeler la caméra, la caméra ne peut pas appeler le téléphone. Elle a seulement le droit de répondre.
- Piège courant : une application ne trouve plus la télé ou l'enceinte. Ces appareils s'annoncent souvent par **mDNS**, un protocole [limité au réseau local](https://www.rfc-editor.org/rfc/rfc6762.html), donc à leur zone. Il faut un relais entre les deux zones, ou saisir l'adresse à la main.
- Depuis l'extérieur : passer par un réseau privé avec des règles par personne, comme [[NetBird]] ou [[Headscale]], plutôt que d'ouvrir des ports.
- Avec [[NetBird]], supprimer la règle d'origine : elle laisse [toutes les machines se joindre](https://docs.netbird.io/how-to/manage-network-access).

### Par où commencer
1. Lister les appareils et ce que chacun doit joindre. Une [[Analyse du trafic réseau]] montre les échanges réels.
2. Isoler d'abord ce qui est le moins sûr : objets connectés et invités.
3. Ajouter les autres zones une par une, et vérifier depuis chacune que l'interdit est bien bloqué.

### Limites
- Chaque zone ajoute des règles à tenir. Deux zones bien réglées valent mieux que huit oubliées.
- La confiance zéro n'est pas un produit à acheter. Le NIST la décrit comme un ensemble de principes, que la plupart des organisations mêleront longtemps à l'ancien modèle.
- Un compte volé garde les droits de son propriétaire. D'où l'intérêt de droits réduits et d'une double authentification.

## Approches voisines & alternatives

- [[Accès distant derrière un NAT]] — comment joindre le réseau de l'extérieur ; cette page dit à quoi on a droit une fois entré.
- [[Comparatif - Accès distant]] — les outils pour le faire.
- [[Comparatif - Fournisseurs d'identité]] — prouver qui se connecte : [[Authentik]], [[Authelia]], [[Keycloak]].
- [[Reverse proxy et TLS]] — un point d'entrée unique devant des applications web.
- [[Détection d'intrusion]] — repérer ce qui a franchi les barrières.

## Pour aller plus loin

- NIST SP 800-207, *Zero Trust Architecture*, 2020 : https://csrc.nist.gov/pubs/sp/800/207/final
- CISA, *Microsegmentation in Zero Trust, Part One*, 2025 : https://www.cisa.gov/resources-tools/resources/microsegmentation-zero-trust-part-one-introduction-and-planning
- MITRE ATT&CK, *Network Segmentation* (M1030) : https://attack.mitre.org/mitigations/M1030/
