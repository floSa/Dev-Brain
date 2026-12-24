---
role: brique
nom: changedetection.io
alias: [changedetection, change detection, changedetection-io]
pitch: "Surveillance auto-hébergée des changements de pages web (Apache-2.0, Python) : sélecteurs CSS, XPath ou JSONPath, navigateur headless en option, diff et notifications ; signale qu'un contenu a changé, ne crawle pas un site."
categorie: data/scraping
famille: application
licence_type: open-source
hosted: [self, managed]
maturite: production
langage: Python
scaling: single-node
alternatives: []
complements: []
tags: [web-scraping, alerting, self-hosted]
url_docs: https://github.com/dgtlmoon/changedetection.io/wiki
url_repo: https://github.com/dgtlmoon/changedetection.io
---

# changedetection.io

<!-- AUTO:BANDEAU:START -->
> Surveillance auto-hébergée des changements de pages web (Apache-2.0, Python) : sélecteurs CSS, XPath ou JSONPath, navigateur headless en option, diff et notifications ; signale qu'un contenu a changé, ne crawle pas un site.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Application Python | open-source | self-hébergé ou managé · mono-nœud | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Service qui revisite des pages web à intervalles réglés, en extrait le texte visé et prévient
quand il change. La zone surveillée se désigne par sélecteur CSS, XPath, JSONPath ou jq (les API
JSON se suivent donc aussi), ou à la souris quand un navigateur est branché. Les différences se
lisent par ligne, mot ou caractère. Des étapes de navigation (se connecter, accepter les cookies,
remplir un formulaire) peuvent précéder la comparaison, et un LLM, facultatif, résume le changement
ou filtre ceux qui comptent.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Suivre des pages sans flux ni API : annonce officielle, documentation, prix, retour en stock, texte juridique | Extraire un site entier ou constituer un jeu de données : l'outil suit des URL déclarées une à une ou importées → [[Scrapy]] |
| Être alerté par courriel, webhook, Discord, Slack ou Telegram, via la bibliothèque Apprise | Savoir si un service répond : ce n'est pas une sonde de disponibilité → [[Uptime Kuma]] |
| Surveiller aussi le texte d'un PDF ou un champ d'une réponse JSON | |
| Le configurer depuis une interface web, avec une API REST et un serveur MCP pour l'automatiser | |

## Mise en œuvre

- Installation — `docker compose up -d` avec le fichier du dépôt (image `ghcr.io/dgtlmoon/changedetection.io`), ou `pip install changedetection.io`
- Point d'entrée — interface web sur le port 5000 ; API REST décrite en OpenAPI ; extension Chrome pour ajouter la page ouverte
- Prérequis — Python 3.11 ou plus hors Docker ; un volume `/datastore` ; pour les pages rendues en JavaScript, les captures et la sélection visuelle, un conteneur navigateur en plus (`sockpuppetbrowser`, protocole [[Playwright]]). Le compose n'écoute que sur `127.0.0.1` : mot de passe et proxy inverse avant toute exposition. Les fonctions LLM envoient le contenu des pages au fournisseur choisi, sauf modèle local
- Exécution — auto-hébergé, en un processus ; offre hébergée par l'auteur ; images x86-64 et ARM
- Coût — gratuit en auto-hébergé, Apache-2.0 ; l'abonnement hébergé est payant, comme les proxys tiers éventuels

## Écosystème

### Alternatives

- [[Maxun]] — voisin : enregistre un robot qui extrait des données, là où changedetection.io ne fait que comparer et alerter.
- [[Uptime Kuma]] — voisin : surveille la disponibilité d'un service, pas son contenu.

## Ressources

- Documentation — https://github.com/dgtlmoon/changedetection.io/wiki
- Dépôt — https://github.com/dgtlmoon/changedetection.io
- Documentation — https://changedetection.io/docs/api_v1/index.html

## Voir aussi

- [[Web scraping]] — la notion du dossier : extraction, robustesse, cadre légal
- [[Comparatif - Scraping]] — ce qui départage les outils du dossier
