---
role: brique
nom: Open Code Review
alias: [open-code-review, OpenCodeReview, ocr review, alibaba/open-code-review]
pitch: "Outil de revue de code en ligne de commande d'Alibaba (Apache-2.0, Go) — des étapes déterministes choisissent les fichiers, les regroupent et leur associent des règles, puis un agent LLM produit des commentaires placés à la ligne, sur un diff Git ou des fichiers entiers, avec un modèle au choix ou celui de l'agent de code hôte."
categorie: devtools/projet
famille: cli
domaines: [ai-eng]
licence_type: open-source
maturite: production
langage: Go
alternatives: ["[[PR-Agent]]"]
complements: []
tags: [code-review, llm, agents]
url_docs: https://open-codereview.ai
url_repo: https://github.com/alibaba/open-code-review
---

# Open Code Review

<!-- AUTO:BANDEAU:START -->
> Outil de revue de code en ligne de commande d'Alibaba (Apache-2.0, Go) — des étapes déterministes choisissent les fichiers, les regroupent et leur associent des règles, puis un agent LLM produit des commentaires placés à la ligne, sur un diff Git ou des fichiers entiers, avec un modèle au choix ou celui de l'agent de code hôte.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI Go | open-source | en ligne de commande, rien à héberger | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

La commande `ocr` lit un diff Git (espace de travail, branche, commit) et rend des commentaires de revue à la ligne ; `ocr scan` relit des fichiers entiers. Ce qui ne doit pas rater est confié à du code et non au modèle : sélection des fichiers, regroupement en lots relus par des sous-agents isolés, règles par type de fichier, placement et contrôle des commentaires. L'agent, lui, va chercher le contexte dans le dépôt. En mode *delegation*, l'agent de code hôte fait l'analyse avec son propre modèle. Outil d'abord interne à Alibaba, puis ouvert ; version 1.15.1 du 2026-12-23.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Des changements volumineux où un agent généraliste saute des fichiers ou décale les numéros de ligne | Un remplaçant de la revue humaine et des tests |
| Une revue en CI (GitHub Actions, GitLab CI, Gerrit, GitFlic) | Aucun modèle joignable : le mode natif en exige un |
| Des règles de revue propres au projet, filtrées par chemin | Git plus ancien que 2.41 |
| Réutiliser l'agent de code déjà en place, sans clé d'API séparée (mode *delegation*) | Les scores du banc publié servent de preuve : il est tenu par le projet lui-même |

## Mise en œuvre

- Installation — `npm install -g @alibaba-group/open-code-review`, binaire des releases ou compilation
- Point d'entrée — `ocr review`, `ocr scan`, `ocr delegate preview`
- Prérequis — Git 2.41 ou plus ; en mode natif, un fournisseur de modèle (`ocr config provider`)
- Exécution — En local ou en CI ; le code relu part vers le fournisseur de modèle choisi
- Coût — Gratuit ; la dépense est celle du modèle

## Écosystème

### Alternatives

- [[PR-Agent]] — Outil de revue automatique de pull requests (MIT, Python), auto-hébergeable : commandes /describe, /review, /improve et /ask, en GitHub Action, en ligne de commande, en conteneur ou en webhook, pour GitHub, GitLab, Bitbucket, Azure DevOps et Gitea — mais le modèle est à fournir (clé d'API ou modèle local par LiteLLM), et le projet est un héritage de Qodo tenu par la communauté, distinct de l'offre commerciale de Qodo. — agit sur la pull request d'une forge (description, revue, suggestions) ; Open Code Review part du diff Git, avec un pipeline déterministe autour de l'agent.

## Ressources

- Documentation — https://open-codereview.ai (menu Docs)
- Dépôt — https://github.com/alibaba/open-code-review

## Voir aussi

- [[Gestion de projet]] — le hub du sous-domaine
- [[Revue, tests et définition de terminé avec un agent]] — ce que la revue d'un agent doit établir avant « terminé »
