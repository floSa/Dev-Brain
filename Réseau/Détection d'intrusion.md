---
role: notion
nom: Détection d'intrusion
alias: [IDS, IPS, NIDS, HIDS, IDPS, système de détection d'intrusion, détection d'intrusions]
categorie: network/analyse
domaines: [infra-ops]
tags: [networking, traffic-analysis, anomaly-detection]
---

# Détection d'intrusion

## Aperçu

- Un système de **détection d'intrusion** (IDS) surveille un réseau ou une machine et prévient quand quelque chose ressemble à une attaque. C'est une alarme, pas une serrure.
- S'il peut aussi bloquer, on parle de **prévention** (IPS). Le gain est réel, le risque aussi : une erreur coupe alors un usage légitime.

## Concepts clés

### Réseau ou machine
Deux points d'observation, qui se complètent :

| | Sur le réseau (NIDS) | Sur la machine (HIDS) |
|---|---|---|
| Regarde | les échanges qui passent par un point | les journaux, programmes et fichiers d'une machine |
| Voit bien | un appareil qui essaie de joindre tous les autres | un fichier système modifié, un programme inconnu |
| Voit mal | le contenu chiffré, le trafic qui passe ailleurs | les machines où rien n'est installé |
| Installation | un capteur pour beaucoup de machines | un agent par machine |

Exemples libres et auto-hébergeables, hors brain : [Suricata](https://docs.suricata.io/en/latest/what-is-suricata.html) pour le réseau, [Wazuh](https://documentation.wazuh.com/current/getting-started/index.html) pour les machines.

### Signatures ou comportement
- **Par signatures** : on compare ce qui passe à une liste de motifs d'attaques connues. C'est précis et facile à expliquer. Mais une attaque nouvelle, ou une ancienne un peu modifiée, passe au travers.
- **Par comportement** : on apprend ce qui est normal, puis on signale les écarts. Cela peut révéler de l'inédit. Mais un usage normal et rare inquiète aussi : une sauvegarde mensuelle, si l'outil ne l'a jamais vue, déclenche une alerte.
- Ces forces et ces faiblesses sont décrites par le [NIST](https://csrc.nist.gov/pubs/sp/800/94/final), l'institut américain des normes. En pratique, on combine les deux.

### Les fausses alertes
- Le NIST est clair : on ne peut pas supprimer à la fois toutes les fausses alertes et tous les oublis. Réduire les unes augmente en général les autres.
- Une alarme qui sonne tout le temps finit ignorée. Régler l'outil est donc l'essentiel du travail, pas un détail d'installation.

## Les maths, simplement

Les attaques sont rares, et cela change tout. Prenons un exemple inventé : un million d'événements par jour, dont 20 malveillants. Le détecteur repère les 20, et ne se trompe que sur 0,1 % des événements normaux.

$$
P(\text{attaque} \mid \text{alerte}) = \frac{20}{20 + 0{,}001 \times 999\,980} \approx 2\,\%
$$

Il produit environ 1 000 fausses alertes pour 20 vraies : **98 % des alertes sont fausses**, alors que le détecteur semblait excellent. [Axelsson](https://doi.org/10.1145/357830.357849) l'a montré en 2000 : le taux de fausses alertes est ce qui limite le plus un détecteur d'intrusion. Le même piège existe pour toute classe rare, voir [[Score et seuil d'alerte]].

## En pratique

### Ce que ça ne voit pas
- **Le contenu chiffré**, pour un capteur réseau. Il garde les adresses, les volumes et les horaires, voir [[Analyse du trafic réseau]].
- **L'intrus qui a le bon mot de passe.** Un [compte volé](https://attack.mitre.org/techniques/T1078/) ressemble à son propriétaire.
- **Ce qui passe hors du point d'écoute** : deux machines qui se parlent directement, un appareil sur un autre réseau.
- **Ce que personne ne lit.** Une alerte sans destinataire ne sert à rien.

### Mettre en place sans se noyer
1. Commencer par le simple : mises à jour, sauvegardes, zones séparées ([[Segmentation réseau et confiance zéro]]). La détection vient après.
2. Lancer l'outil en alerte seule, sans blocage, le temps de le régler.
3. Couper les règles qui ne concernent aucun équipement présent.
4. Décider d'avance qui reçoit l'alerte et quoi faire : isoler la machine, changer les mots de passe.

Sur un petit réseau, des [[Honeytokens]] (de faux secrets que personne ne doit toucher) donnent peu d'alertes, mais presque toutes utiles.

## Approches voisines & alternatives

- [[Wireshark]] et [[Sniffnet]] — regarder le trafic soi-même ; Wireshark n'alerte pas, Sniffnet prévient sur un seuil ou une liste noire.
- [[Honeytokens]] — détecter par le leurre plutôt que par la surveillance.
- [[Détection d'anomalies]] — les méthodes générales derrière la détection par comportement.
- [[Test d'intrusion]] — chercher les failles avant l'attaquant ; il permet aussi de vérifier que la détection réagit.

## Pour aller plus loin

- NIST SP 800-94, *Guide to Intrusion Detection and Prevention Systems*, 2007 : https://csrc.nist.gov/pubs/sp/800/94/final. Les principes tiennent, les outils ont changé ; la révision commencée en 2012 n'a jamais abouti.
- Axelsson, *The Base-Rate Fallacy and the Difficulty of Intrusion Detection*, 2000 : https://doi.org/10.1145/357830.357849
- Sommer et Paxson, *Outside the Closed World*, 2010 (pourquoi l'apprentissage automatique peine ici) : https://ieeexplore.ieee.org/document/5504793
