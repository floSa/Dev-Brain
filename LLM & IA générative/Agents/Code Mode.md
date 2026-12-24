---
role: notion
nom: Code Mode
alias: [code execution with MCP, programmatic tool calling, appel d'outils par code, exécution de code avec MCP]
categorie: llm/agents
domaines: [ai-eng]
tags: [tool-use, mcp, agents, sandbox, context-engineering]
---

# Code Mode

## Aperçu

- Au lieu d'appeler les outils un par un, le modèle **écrit un script** qui les appelle. Le script s'exécute dans un bac à sable et seul ce qu'il affiche ou renvoie revient dans le contexte.
- Sert à deux choses : ne plus charger toutes les définitions d'outils d'avance, et ne plus faire transiter chaque résultat intermédiaire par le modèle. Utile surtout avec beaucoup de serveurs [[mcp-protocol|MCP]] ou des résultats volumineux.

## Concepts clés

### Outils présentés comme une API de code
- Les outils d'un serveur MCP sont convertis en fonctions typées (TypeScript chez Cloudflare). L'agent n'a plus qu'un outil : exécuter du code.

### Découverte à la demande
- Chez Anthropic, chaque outil est un fichier d'une arborescence : l'agent liste les serveurs et ne lit que les définitions utiles à la tâche. Variante : un outil de recherche d'outils. Chez Cloudflare, à la date du billet, toute l'API était encore chargée d'un bloc.

### Traitement hors contexte
- Filtres, jointures, boucles, attentes et gestion d'erreur se font dans le script. Un tableau de 10 000 lignes est filtré avant que le modèle en voie cinq.

### Appel programmatique côté API
- La même idée est proposée par l'API Claude sous le nom *programmatic tool calling* : un champ `allowed_callers` rend un outil appelable depuis le conteneur d'exécution de code, et les résultats de ces appels ne comptent pas dans les jetons facturés.

## En pratique

- **Le prix à payer est le bac à sable.** Exécuter du code écrit par un modèle demande isolation, plafonds de ressources et surveillance : [[Sandboxing de code généré]]. L'appel d'outil direct évite ce coût.
- Cloudflare coupe l'accès réseau du script : il ne joint que les serveurs MCP fournis, et les clés restent chez le superviseur, hors de portée du code.
- Les résultats intermédiaires restent dans l'environnement d'exécution : des données sensibles peuvent passer d'un outil à l'autre sans entrer dans le contexte, à condition que le script ne les affiche pas.
- **Les gains annoncés sont des cas d'éditeurs.** Le passage de 150 000 à 2 000 jetons du billet d'Anthropic est un exemple construit, pas une mesure comparative indépendante.
- Limites du *programmatic tool calling* (documentation, lue le 2026-12-24) : outils du connecteur MCP non appelables, pas de `strict: true`, fonction non éligible à la rétention nulle des données, et `allowed_callers` n'est **pas** une frontière de sécurité.
- Peu d'outils et des résultats courts : l'appel direct décrit dans [[tool-use]] reste plus simple.

## Approches voisines & alternatives

- [[tool-use]] — l'appel d'outil classique, un aller-retour par appel.
- [[Tool use patterns]] — les patrons de conception des outils et de leurs appels.
- [[smolagents]] — son `CodeAgent` écrit ses actions en Python plutôt qu'en JSON : la même idée dans une bibliothèque.
- [[Sous-agents et isolation du contexte]] — autre moyen de garder les résultats intermédiaires hors du contexte principal.
- [[Context engineering]] — la discipline d'ensemble : décider ce qui entre dans la fenêtre.

## Pour aller plus loin

- Varda, Pai (Cloudflare, 2025-09-26) — *Code Mode: the better way to use MCP* : https://blog.cloudflare.com/code-mode/
- Jones, Kelly (Anthropic, 2025-11-04) — *Code execution with MCP* : https://www.anthropic.com/engineering/code-execution-with-mcp
- Documentation *Programmatic tool calling* : https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling
