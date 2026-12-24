---
role: brique
nom: Voicebox
alias: [voicebox, jamiepine/voicebox]
pitch: "Studio vocal local open-source (code MIT) : clonage et synthèse par plusieurs moteurs, dictée par raccourci avec Whisper, API REST et serveur MCP pour donner une voix à un agent ; macOS, Windows, Linux, Docker."
categorie: media/ingestion
famille: application
licence_type: open-source
hosted: [self]
maturite: production
langage: Python
scaling: single-node
alternatives: ["[[Superwhisper]]"]
complements: []
tags: [speech, local-llm, mcp]
url_docs: https://docs.voicebox.sh
url_repo: https://github.com/jamiepine/voicebox
---

# Voicebox

<!-- AUTO:BANDEAU:START -->
> Studio vocal local open-source (code MIT) : clonage et synthèse par plusieurs moteurs, dictée par raccourci avec Whisper, API REST et serveur MCP pour donner une voix à un agent ; macOS, Windows, Linux, Docker.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Application Python | open-source | self-hébergé · mono-nœud | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Application de bureau (Tauri) qui réunit les deux sens de la voix, sur la machine : **synthèse**
(voix clonées à partir de quelques secondes d'audio ou voix prédéfinies, plusieurs moteurs de
synthèse au choix, effets, éditeur multipiste) et **dictée** (raccourci global, transcription par
Whisper ou Parakeet, nettoyage facultatif par un LLM local). Une API REST, dont une route
compatible OpenAI pour la synthèse, et un serveur **MCP** permettent à un agent de parler avec une
voix choisie.

**Licences à lire avant usage.** Le code source est sous MIT, mais les binaires distribués
embarquent des composants GPL-3.0 et sont diffusés sous GPL-3.0. Chaque moteur de voix a en
outre la licence de ses poids, certaines non commerciales. Ne cloner qu'une voix dont on a le
droit : le dépôt l'écrit dans `RESPONSIBLE_USE.md`.

Note de rangement : `media/ingestion` suit le choix fait pour [[Superwhisper]] ; la synthèse vocale
n'a pas de catégorie propre.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Générer de la voix sans envoyer texte ni échantillons à un service cloud | Seulement dicter, sur macOS ou Windows → [[Superwhisper]] |
| Faire parler un agent, par MCP ou par `POST /speak` | Compter sur le collage automatique de la dictée hors macOS : c'est sur macOS que le README le décrit |
| Brancher un client TTS compatible OpenAI sur un moteur local | Machine sans GPU et gros volumes : le CPU fonctionne, plus lentement |
| Podcasts ou livres audio à plusieurs voix | Exposer l'API sur un réseau sans lire la section Security du changelog 0.7.0 |

## Mise en œuvre

- Installation — installeurs macOS et Windows, AppImage ou deb sous Linux, ou `docker compose up` depuis le dépôt ; la 0.7 est la dernière version pour Mac Intel
- Point d'entrée — l'application ; API sur `http://127.0.0.1:17493`
- Prérequis — téléchargement des modèles ; GPU facultatif (Metal, CUDA, ROCm)
- Exécution — en local
- Coût — gratuit

## Écosystème

### Alternatives

- [[Superwhisper]] — Application propriétaire de dictée vocale (macOS, Windows, iOS) qui transcrit en local via whisper.cpp (modèles de 75 Mo à 3 Go) ou WhisperKit/Parakeet, avec repli sur des modèles cloud ; freemium, Pro à 8,49 $/mois ou 249,99 $ à vie. — la dictée seule, application propriétaire.

## Ressources

- Documentation — https://docs.voicebox.sh
- Dépôt — https://github.com/jamiepine/voicebox

## Voir aussi

- [[Médias]] — le hub du domaine
- [[Speech models]] — les modèles de parole et la transcription automatique
