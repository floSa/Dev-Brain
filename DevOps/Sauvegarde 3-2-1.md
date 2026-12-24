---
role: notion
nom: Sauvegarde 3-2-1
alias: [règle 3-2-1, sauvegarde, sauvegardes, backup, 3-2-1-1-0, copie hors ligne, test de restauration]
categorie: devops/sauvegarde
domaines: [infra-ops]
tags: [self-hosted]
---

# Sauvegarde 3-2-1

## Aperçu

- La règle **3-2-1** : garder **3** copies des données (l'original et deux sauvegardes), sur **2** types de supports différents, dont **1** copie ailleurs.
- Chaque chiffre couvre un risque : la panne d'un disque, le défaut commun à un type de matériel, l'incendie ou le vol.

## Concepts clés

### D'où vient la règle, et ses variantes
- Le photographe Peter Krogh l'a popularisée dans un livre de 2009, repris par une [note de l'US-CERT](https://www.yorkcounty.gov/DocumentCenter/View/11337/Data-Backup-Options), l'ancienne équipe américaine de réponse aux incidents.
- Le « 1 » a changé de sens. La note demande une copie **hors site**, c'est-à-dire dans un autre lieu. L'[ANSSI](https://messervices.cyber.gouv.fr/documents-guides/anssi_fondamentaux_sauvegarde_systemes_dinformation_v1.1.pdf), l'agence française de cybersécurité, demande une copie **hors ligne**, c'est-à-dire débranchée de tout réseau.
- Le mieux est d'avoir les deux : un disque débranché, rangé ailleurs. On croise aussi « 3-2-1-1-0 » (une copie hors ligne et zéro erreur au test en plus), une formule sans source officielle trouvée.

### Synchroniser n'est pas sauvegarder
- Un dossier synchronisé copie aussi les erreurs : un fichier effacé ici disparaît là-bas. Deux disques en miroir (**RAID 1**) font de même.
- Une sauvegarde garde des **versions** : l'état d'hier, de la semaine dernière, du mois dernier. L'ANSSI donne un exemple : 15 jours de copies quotidiennes, un an de mensuelles, cinq ans d'annuelles.
- Les versions servent surtout quand le dégât se découvre tard.

### La copie hors ligne contre les rançongiciels
- Un **rançongiciel** chiffre les fichiers et réclame de l'argent pour les rendre. Beaucoup cherchent d'abord les sauvegardes accessibles pour les détruire, prévient la [CISA](https://www.cisa.gov/stopransomware/ransomware-guide), l'agence américaine de cybersécurité.
- Un disque branché en permanence est donc exposé. Un disque débranché ne l'est pas.
- À défaut, un stockage **immuable** refuse toute modification pendant une durée fixée. L'ANSSI le juge acceptable, mais moins solide qu'une copie débranchée.

### Combien perdre, combien attendre
Deux questions règlent tout le reste :

- **Combien de travail peut-on perdre ?** (RPO) Une journée : une sauvegarde par jour suffit.
- **Combien de temps peut-on rester arrêté ?** (RTO) Une heure : il faut une copie proche et rapide à relire.

## En pratique

### Un exemple à la maison ou dans une petite équipe
1. L'original, sur le serveur ou le poste.
2. Une sauvegarde automatique chaque nuit, avec versions, sur une autre machine.
3. Un disque externe, branché une fois par semaine le temps de la copie, puis rangé ailleurs.

Outils libres courants, hors brain : [restic](https://restic.readthedocs.io/en/stable/) et [BorgBackup](https://borgbackup.readthedocs.io/en/stable/).

### Tester la restauration
- Une sauvegarde jamais relue est un espoir. L'ANSSI demande de la tester régulièrement et d'écrire la procédure.
- Tester en vrai : restaurer un dossier dans un endroit vide, puis l'ouvrir. Une fois par an, reconstruire un service entier.
- La commande de contrôle d'un outil ne suffit pas toujours. Par défaut, `restic check` [ne relit pas les données](https://restic.readthedocs.io/en/stable/045_working_with_repos.html) ; il faut l'option `--read-data`.

### Pièges
- **La clé perdue.** Une sauvegarde chiffrée sans sa clé est inutilisable. Garder la clé ailleurs que sur la machine sauvegardée : [[Gestion des secrets]].
- **La base copiée en marche.** Le fichier peut être incohérent. Utiliser l'export prévu par la base.
- **L'arrêt silencieux.** Une tâche nocturne échoue sans que personne le voie. Prévoir une alerte quand la sauvegarde n'a pas eu lieu, par exemple avec une sonde *push* de [[Uptime Kuma]], qui attend un signal régulier.
- **Le serveur qui peut tout effacer.** S'il est piraté, ses sauvegardes le sont aussi. L'ANSSI conseille que le serveur de sauvegarde vienne chercher les données, et non l'inverse.

### Et pour un projet de données
Sauvegarder ce qu'on ne sait pas refaire : données brutes, annotations, configuration, code. Un résultat que le pipeline recalcule n'a pas besoin de trois copies.

## Approches voisines & alternatives

- [[Versionnage de données]] — revenir à un état d'un jeu de données ; utile, mais au même endroit que l'original.
- [[Stockage objet et API S3]] — une destination possible pour une copie, avec verrou contre l'effacement selon le produit.
- [[Segmentation réseau et confiance zéro]] — mettre le serveur de sauvegarde dans sa propre zone.
- [[Infrastructure as code — configuration, provisionnement et idempotence]] — reconstruire une machine au lieu de la sauvegarder en entier.

## Pour aller plus loin

- ANSSI, *Sauvegarde des systèmes d'information, les fondamentaux*, v1.1, 2025 : https://messervices.cyber.gouv.fr/documents-guides/anssi_fondamentaux_sauvegarde_systemes_dinformation_v1.1.pdf
- CNIL, *Sécurité : sauvegarder* : https://www.cnil.fr/fr/securite-sauvegarder
- CISA, *StopRansomware Guide* : https://www.cisa.gov/stopransomware/ransomware-guide
- Ruggiero et Heckathorn, *Data Backup Options*, US-CERT, 2012 : https://www.yorkcounty.gov/DocumentCenter/View/11337/Data-Backup-Options
