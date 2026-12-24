---
role: brique
nom: Browser Use
alias: [browser-use, browser-use/browser-use, browseruse]
pitch: "Agent de navigation open-source (MIT, Python) : on donne une tâche, un LLM la réalise dans un vrai navigateur en écrivant du Python contre le Chrome DevTools Protocol ; bibliothèque, CLI et serveur MCP, navigateur local ou cloud payant."
categorie: llm/agents
famille: paquet
licence_type: open-source
maturite: production
langage: Python
alternatives: ["[[Playwright]]"]
complements: []
tags: [agents, web-scraping, mcp]
url_docs: https://docs.browser-use.com/
url_repo: https://github.com/browser-use/browser-use
---

# Browser Use

<!-- AUTO:BANDEAU:START -->
> Agent de navigation open-source (MIT, Python) : on donne une tâche, un LLM la réalise dans un vrai navigateur en écrivant du Python contre le Chrome DevTools Protocol ; bibliothèque, CLI et serveur MCP, navigateur local ou cloud payant.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Librairie Python | open-source | en bibliothèque, rien à héberger | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Bibliothèque qui fait exécuter à un LLM une tâche dans un navigateur : remplir un formulaire,
chercher une information, réserver un créneau. Depuis la **1.0**, l'agent n'a plus de jeu
d'actions figé : il écrit du Python dans un REPL persistant, qui pilote Chrome par le Chrome
DevTools Protocol, et lit la sortie avant de continuer. La version 1.0 repose sur
[[PydanticAI]] et change l'API des versions 0.x (guide `MIGRATING.md`). Trois accès : la
bibliothèque, une CLI qui donne un navigateur à un agent existant, et un serveur **MCP**.

**Attention aux réglages par défaut** : le modèle et le navigateur sont ceux de Browser Use
Cloud, payants et avec clé. Pour rester sur site, passer `Browser('chromium')` et son propre
modèle, par exemple un serveur compatible OpenAI comme Ollama. La télémétrie est active par
défaut (`ANONYMIZED_TELEMETRY=false` la coupe).

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Tâche variable sur des pages qu'on ne veut pas scripter sélecteur par sélecteur | Parcours connu et répété : un script [[Playwright]] est déterministe et ne coûte aucun appel de modèle |
| Donner un navigateur à un agent de code, par CLI ou MCP | Contourner CAPTCHA et anti-bot sur site : proxys et solveur sont des services du cloud payant |
| Sortie typée attendue : `output_model_schema` rend un objet validé | Tâches non fiables sans conteneur ni VM : le filtrage de domaines n'est pas un bac à sable, et le Python écrit par le modèle peut lire les secrets fournis |
| Modèle au choix : OpenAI, Anthropic, Google ou tout modèle de Pydantic AI | API stable exigée : le projet bouge vite et demande d'épingler la version exacte |

## Mise en œuvre

- Installation — `uv add 'browser-use==1.0.12'` (Python 3.11 ou plus récent) ; en CLI, `uv tool install browser-use==1.0.12`
- Point d'entrée — `Agent('tâche', llm=..., browser=Browser('chromium')).run_sync()` ; `browser-use --mcp` pour le serveur MCP
- Prérequis — un modèle de langage et un Chrome, Chromium ou Edge
- Exécution — en bibliothèque ; `Browser('chrome')` attache le Chrome ouvert, avec ses sessions connectées
- Coût — code gratuit (MIT) ; les appels au modèle et le navigateur cloud se paient à l'usage

## Écosystème

### Alternatives

- [[Playwright]] — Automatisation de navigateur headless (Chromium, Firefox, WebKit) via une API unique : exécute le JavaScript des pages, persiste l'état de session (cookies, storage) et attend le rendu automatiquement. — le pilotage scripté, déterministe, sans modèle.

## Ressources

- Documentation — https://docs.browser-use.com/
- Dépôt — https://github.com/browser-use/browser-use

## Voir aussi

- [[Agents]] — le hub du dossier
- [[Tool use patterns]] — la notion : comment un agent appelle des outils en boucle
- [[Prompt injection]] — une page web lue par l'agent est une entrée non fiable
- [[Web scraping]] — rendu navigateur contre HTTP statique
- [[Agents de navigation web]] — la notion : ce que l'agent voit de la page, fiabilité, coût, injection
