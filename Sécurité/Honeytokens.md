---
role: notion
nom: Honeytokens
alias: [honeytoken, canary tokens, canarytokens, jetons canari, faux secrets, leurres]
categorie: security/secrets
domaines: [infra-ops]
tags: [secrets-management, self-hosted]
---

# Honeytokens

## Aperçu

- Un **honeytoken** est un faux secret ou un faux objet posé en leurre : clé d'API, identifiant, fichier, adresse. Personne n'a de raison d'y toucher, donc **tout usage est un signal d'intrusion**.
- Il ne protège rien : il **détecte**, y compris quand l'attaquant est déjà entré avec des accès valides que les autres contrôles laissent passer.

## Concepts clés

### Ce qui peut servir de leurre
- Des identifiants : MITRE D3FEND classe l'*identifiant leurre* (compte de domaine ou local, D3-DUC) parmi les techniques de tromperie.
- Des clés et fichiers : les Canarytokens de Thinkst couvrent entre autres les clés d'API AWS, les kubeconfig, les documents Word, Excel et PDF, les dumps MySQL, les configurations MCP, les noms DNS et les URL.

### L'alerte
- Le leurre renvoie vers un service qui prévient à l'usage (courriel ou webhook). Pour des clés AWS, l'alerte passe par la journalisation d'Amazon et peut arriver 2 à 30 minutes après.

- La valeur du signal vient d'un usage légitime nul : très peu de fausses alertes, tant que les outils et les collègues ne touchent pas au leurre.

### Où les poser
- Là où seul un intrus fouillerait : dépôt privé, poste de développeur, partage de fichiers, coffre.

## En pratique

- Noter à la création **où** chaque leurre est posé : sans cela, l'alerte ne dit pas ce qui a été compromis.
- Un leurre doit être crédible et ne donner **aucun droit réel**.
- Un scanner comme [[Gitleaks]] ou un antivirus peut le lever : prévoir l'exception, sans commentaire qui le désigne comme leurre dans le dépôt.
- D3FEND recommande de les entretenir et de les intégrer à un environnement leurre surveillé.
- Canarytokens s'auto-héberge (Docker, GPL-3.0 avec clauses ajoutées par l'éditeur), mais demande un nom de domaine et un hôte joignable depuis Internet ; les leurres de clés AWS y sont désactivés sans une infrastructure AWS dédiée. Le service public canarytokens.org est gratuit.
- Détecter n'est pas répondre : il faut décider d'avance qui reçoit l'alerte et quoi couper.

## Approches voisines & alternatives

- [[Gestion des secrets]] — protéger les vrais secrets ; le leurre signale que la protection a cédé.
- [[Gitleaks]] — cherche les vrais secrets oubliés dans le code.

## Pour aller plus loin

- Canarytokens — documentation : https://docs.canarytokens.org/guide/ ; clés AWS : https://docs.canarytokens.org/guide/aws-keys-token.html
- Canarytokens — code : https://github.com/thinkst/canarytokens et https://github.com/thinkst/canarytokens-docker
- MITRE D3FEND — Decoy User Credential : https://d3fend.mitre.org/technique/d3f:DecoyUserCredential/
