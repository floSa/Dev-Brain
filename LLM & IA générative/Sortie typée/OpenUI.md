---
role: brique
nom: OpenUI
alias: [OpenUI Lang, thesysdev openui]
pitch: "Framework de Generative UI de Thesys : un langage compact lisible en flux (OpenUI Lang) par lequel un LLM compose une interface avec les seuls composants déclarés, rendus en React, Vue, Svelte, Angular, SwiftUI ou Jetpack Compose ; MIT."
categorie: llm/sortie-structuree
famille: paquet
domaines: [ai-eng]
licence_type: open-source
maturite: production
langage: TypeScript
alternatives: []
complements: []
tags: [llm, structured-output, streaming, agents]
url_docs: https://openui.com
url_repo: https://github.com/thesysdev/openui
---

# OpenUI

<!-- AUTO:BANDEAU:START -->
> Framework de Generative UI de Thesys : un langage compact lisible en flux (OpenUI Lang) par lequel un LLM compose une interface avec les seuls composants déclarés, rendus en React, Vue, Svelte, Angular, SwiftUI ou Jetpack Compose ; MIT.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Librairie TypeScript | open-source | en bibliothèque, rien à héberger | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Outil de [[Generative UI]] : au lieu de répondre en texte, le modèle écrit en **OpenUI Lang**, un
langage compact qui décrit des composants. L'application déclare sa bibliothèque de composants,
OpenUI en tire les instructions à mettre dans le prompt système, puis un moteur de rendu analyse
la réponse et affiche l'interface à mesure que les tokens arrivent. Des bibliothèques de
composants prêtes (graphiques, formulaires, tableaux) et des interfaces de chat sont fournies
pour React, et un paquet rend la même sortie en messages interactifs Slack, Teams ou Discord.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Faire répondre un assistant par des cartes, formulaires ou graphiques limités à ses propres composants | Le besoin est un objet typé consommé par du code, sans affichage → [[Instructor]] |
| Afficher l'interface pendant la génération, avec un format plus court qu'un JSON équivalent (mesures de l'éditeur, sur ses propres scénarios) | Application en Streamlit ou Gradio : les moteurs de rendu visent le web JavaScript, SwiftUI et Compose |
| Un même langage pour le web, le mobile natif et les messageries | Format propre au projet, à apprendre au modèle par le prompt |

## Mise en œuvre

- Installation — `npm install @openuidev/react-lang @openuidev/react-ui` ; côté serveur Python, `pip install openui-server`
- Point d'entrée — `npx @openuidev/cli@latest create` pour une application de départ, puis `defineComponent` et `Renderer`
- Prérequis — un modèle accessible et une application qui relaie son flux ; schémas des composants écrits en Zod
- Exécution — bibliothèque dans l'application ; le CLI envoie des statistiques d'usage, désactivables par `--no-telemetry` ou `DO_NOT_TRACK=1`
- Coût — gratuit (MIT) ; l'éditeur propose en option un service OpenUI Cloud avec clé d'API, non requis pour créer un projet

## Écosystème

## Ressources

- Documentation — https://openui.com
- Dépôt — https://github.com/thesysdev/openui

## Voir aussi

- [[Generative UI]] — la notion : ce qu'un modèle peut produire comme interface, et ses garde-fous
- [[Structured outputs]] — le patron dont il est une application à l'affichage
- [[Sortie typée]] — le hub du dossier
