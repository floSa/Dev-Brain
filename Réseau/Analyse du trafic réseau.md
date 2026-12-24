---
role: notion
nom: Analyse du trafic réseau
alias: [analyse de trafic, capture de paquets, analyse de flux, NetFlow, IPFIX, sniffing, pcap]
categorie: network/analyse
domaines: [infra-ops]
tags: [networking, traffic-analysis, tls]
---

# Analyse du trafic réseau

## Aperçu

- Observer ce qui circule entre des machines pour répondre à trois questions : **qui parle à qui, quand, et combien**.
- Usages : comprendre une lenteur, vérifier qu'un service « local » n'appelle personne dehors, repérer un appareil qui se comporte mal.

## Concepts clés

### Paquets ou flux
Les données voyagent découpées en petits morceaux, les **paquets**. Un **flux** est le résumé d'un groupe de paquets qui vont ensemble, par exemple tous ceux d'une même connexion. La norme [RFC 7011](https://www.rfc-editor.org/rfc/rfc7011.html) (IPFIX) définit ce résumé et la façon de l'envoyer à un collecteur ; NetFlow, de Cisco, est son ancêtre.

| | Capture de paquets | Relevé de flux |
|---|---|---|
| Ce qu'on garde | tout, contenu compris | une ligne : adresses, ports, durée, volume |
| Comparaison | l'enregistrement d'un appel | la facture détaillée du téléphone |
| Taille | énorme, quelques minutes ou heures | faible, des semaines ou des mois |
| Répond à | « que s'est-il dit exactement ? » | « qui a parlé à qui, et combien ? » |

Le réflexe : les flux pour repérer, les paquets pour comprendre un cas précis.

### Ce que le chiffrement laisse voir
**TLS** est le chiffrement derrière le « s » de HTTPS. Il cache le contenu des échanges, pas leur existence. Restent visibles :

- les adresses des deux machines, les ports, l'heure, la durée et le volume ;
- souvent le **nom du site** : dans TLS 1.3, il part encore en clair au début de la connexion. La [RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html) (mars 2026) permet de le chiffrer, si le navigateur et le site le font tous les deux ;
- les **requêtes DNS**, qui traduisent un nom de site en adresse, sauf si elles sont chiffrées à leur tour.

Ces traces suffisent souvent. Une caméra qui envoie 2 Go chaque nuit vers une adresse inconnue se remarque sans rien déchiffrer.

### Où écouter
Le point d'écoute décide de ce qu'on voit. Un **commutateur** (*switch*, le boîtier qui relie les machines par câble) n'envoie à chacune que ce qui lui est destiné. Lancer une capture sur son poste ne montre donc pas le trafic des voisins, comme l'explique la [documentation de Wireshark](https://wiki.wireshark.org/CaptureSetup/Ethernet).

- **Sur la machine étudiée** : le plus simple, et on peut savoir quel programme parle.
- **Sur le routeur ou le pare-feu** : tout ce qui entre et sort du réseau, mais pas les échanges internes qui ne passent pas par lui.
- **Sur un port miroir** : une prise du commutateur, à configurer, qui reçoit une copie du trafic. Elle peut perdre des paquets quand la charge est forte.

## En pratique

- Partir d'une question précise. Capturer « pour voir » produit des gigaoctets que personne ne lit.
- Relever d'abord une semaine normale. Sans cette référence, rien ne permet de dire qu'un volume est étrange.
- Pour un data scientist, un relevé de flux est un tableau : une ligne par flux, des colonnes, une heure. Les méthodes de [[Détection d'anomalies]] s'y appliquent, avec leurs fausses alertes.
- Un fichier de capture peut contenir des mots de passe et des données personnelles. Le garder peu de temps, et le nettoyer avant de le partager.
- **Cadre légal** : en France, intercepter de mauvaise foi les échanges d'autrui est un délit ([code pénal](https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070719), article 226-15) ; on n'écoute que son propre réseau, ou avec un accord écrit. En entreprise, la [CNIL](https://www.cnil.fr/fr/securite-proteger-le-reseau-informatique) demande d'informer les utilisateurs quand un système analyse le trafic, après consultation des représentants du personnel.

## Approches voisines & alternatives

- [[Sniffnet]] — voir en direct qui parle à qui, depuis son poste.
- [[Wireshark]] — ouvrir les paquets un par un.
- [Zeek](https://docs.zeek.org/en/master/about/what.html) (libre, hors brain) — écouter un réseau en continu et en tirer des journaux détaillés.
- [[Détection d'intrusion]] — la même écoute, avec des alertes au bout.
- [[Segmentation réseau et confiance zéro]] — le trafic observé dit quelles règles écrire entre les zones.
- [[Métriques, logs et traces]] — surveiller une application de l'intérieur, plutôt que par le réseau.

## Pour aller plus loin

- RFC 7011, *Specification of the IPFIX Protocol* : https://www.rfc-editor.org/rfc/rfc7011.html
- RFC 9849, *TLS Encrypted Client Hello* : https://www.rfc-editor.org/rfc/rfc9849.html
- Wireshark, *Ethernet capture setup* : https://wiki.wireshark.org/CaptureSetup/Ethernet
