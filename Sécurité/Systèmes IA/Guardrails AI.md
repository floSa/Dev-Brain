---
role: brique
nom: Guardrails AI
alias: [guardrails-ai, guardrails, Guardrails, guardrails-ai/guardrails]
pitch: "Bibliothèque Python de validateurs d'entrée et de sortie pour LLM (Apache-2.0) — un `Guard` auquel on branche des validateurs (formats, données personnelles, toxicité, règles métier), plus la génération de données structurées à partir d'un modèle (Pydantic) ; les validateurs sont de simples paquets PyPI depuis la fermeture du Hub le 2026-08-25, et le dépôt n'a plus reçu de fusion sur sa branche principale depuis le 2026-08-26, après le rachat de l'éditeur par Harvey."
categorie: security/ia
famille: paquet
licence_type: open-source
maturite: beta
langage: Python
alternatives: ["[[NeMo Guardrails]]"]
complements: []
tags: [guardrails, ai-security, llm, structured-output]
url_docs: https://www.guardrailsai.com/docs
url_repo: https://github.com/guardrails-ai/guardrails
---

# Guardrails AI

<!-- AUTO:BANDEAU:START -->
> Bibliothèque Python de validateurs d'entrée et de sortie pour LLM (Apache-2.0) — un `Guard` auquel on branche des validateurs (formats, données personnelles, toxicité, règles métier), plus la génération de données structurées à partir d'un modèle (Pydantic) ; les validateurs sont de simples paquets PyPI depuis la fermeture du Hub le 2026-08-25, et le dépôt n'a plus reçu de fusion sur sa branche principale depuis le 2026-08-26, après le rachat de l'éditeur par Harvey.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Librairie Python | open-source | en bibliothèque, rien à héberger | beta | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Bibliothèque Python qui place des **validateurs** autour d'un appel à un modèle de langage. Un objet `Guard` reçoit les validateurs voulus ; il les applique à l'entrée (la requête) ou à la sortie (la réponse), et décide quoi faire d'un échec : lever une erreur, corriger, redemander au modèle. Le même mécanisme produit des **données structurées** : la réponse est validée contre un schéma Pydantic. C'est son point fort, face à [[NeMo Guardrails]] qui oriente plutôt le dialogue et les politiques.

Ce que la brique ne fait pas : filtrer à elle seule les injections de prompt ([[Prompt injection]]) ni isoler un agent. Elle contrôle ce qui entre et sort du modèle, pas ce que l'agent peut faire ensuite ([[Garde-fous hors modèle]]).

**État du projet, relevé le 2026-12-20.** Licence Apache-2.0, lue dans le fichier `LICENSE` ; dernière version v0.11.0 (2026-08-14), environ 7 700 étoiles. Depuis le 2026-07-06 les validateurs sont des paquets PyPI ordinaires (`guardrails-ai-<nom>`) ; le **Hub** et l'inférence hébergée ont été fermés le 2026-08-25 (issue #1560 du dépôt). L'éditeur a été racheté par Harvey en septembre 2026 (billet « Guardrails AI Joins Harvey » ; les comptes rendus secondaires lus ne disent pas qui maintient le projet ouvert). Sur la branche principale, la dernière fusion date du 2026-08-26 ; des demandes de fusion restent ouvertes depuis. Le serveur `guardrails-api`, lui, est sous une licence reprise de l'Elastic License (en-tête lu lors de la rédaction du comparatif) : il n'est pas libre.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| La sortie du modèle doit **respecter un schéma** (JSON, champs typés) avec nouvelle tentative automatique en cas d'échec | Un **cadre de dialogue** avec politique déclarative et rails à cinq étapes est voulu → [[NeMo Guardrails]] |
| Des règles **déterministes ou simples** (format, longueur, liste, expression régulière) suffisent, dans le code de l'application | La brique doit durer **sans mainteneur actif** : la branche principale est silencieuse depuis août 2026 ; un fork est possible (Apache-2.0), pas un support |
| Des validateurs réutilisables, sans service à déployer : un `pip install` | Un filtrage **d'injection de prompt** fiable : aucune bibliothèque ne le garantit, voir [[Excessive agency et lethal trifecta]] |

## Mise en œuvre

- Installation — `pip install guardrails-ai`, puis un paquet par validateur (`pip install guardrails-ai-<nom>`)
- Point d'entrée — `from guardrails import Guard`, puis ajout de validateurs au `Guard` et validation du texte ou de la réponse du modèle
- Prérequis — Python 3.10 à 3.13 (métadonnées PyPI de la v0.11.0) ; un modèle de langage uniquement si le validateur en appelle un
- Exécution — en local, dans le processus de l'application ; le serveur `guardrails-api` est optionnel et d'une licence non libre
- Coût — gratuit

## Limites à connaître

- **Maintenance incertaine** depuis le rachat : voir l'état du projet ci-dessus. Épingler la version, relire les validateurs utilisés avant de les mettre en production.
- **Un validateur qui appelle un modèle** ajoute une requête de plus à chaque contrôle, donc de la latence et un coût ; les validateurs à règles n'en ont pas.
- **Le Hub n'existe plus** : les anciens exemples de la documentation qui passent par `guardrails hub install` ne fonctionnent plus tels quels.

## Écosystème

### Alternatives

- [[NeMo Guardrails]] — Framework de garde-fous programmables de NVIDIA (Apache-2.0) — cinq types de rails autour d'un LLM (entrée, dialogue, récupération, exécution, sortie) décrits en YAML et en Colang, avec des rails prêts à l'emploi (sûreté du contenu, jailbreak, thème, PII) ; chaque contrôle sémantique rappelle un LLM, d'où une latence ajoutée. — un cadre de politique déclaratif et un projet à jour (v0.24.1 le 2026-09-16), au prix d'un langage de plus (Colang).

## Ressources

- Documentation — https://www.guardrailsai.com/docs
- Dépôt — https://github.com/guardrails-ai/guardrails

## Voir aussi

- [[Guardrails]] — la notion : la couche de contrôle autour des appels LLM, entrée et sortie
- [[Garde-fous hors modèle]] — ce que les validateurs ne remplacent pas : isolation, permissions
- [[Comparatif - Garde-fous pour LLM]] — les garde-fous côte à côte
- [[Systèmes IA]] — le hub du dossier
