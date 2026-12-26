---
role: brique
nom: Orca
alias: [orca, Orca ADE, stablyai/orca]
pitch: "Environnement de bureau et mobile (MIT, TypeScript) qui pilote une flotte d'agents de code en CLI avec ses propres abonnements — un worktree git par tâche, orchestration d'agents, revue de diff annotée, pilotage depuis le téléphone, sur la machine locale ou distante."
categorie: devtools/projet
famille: application
domaines: [ai-eng]
licence_type: open-source
hosted: [self]
maturite: production
langage: TypeScript
scaling: single-node
os: "Windows, macOS, Linux, iOS, Android"
alternatives: ["[[Claude Squad]]", "[[Vibe Kanban]]", "[[t3code]]"]
complements: []
tags: [multi-agent, version-control, agents]
url_docs: https://orca.dev/docs
url_repo: https://github.com/stablyai/orca
---

# Orca

<!-- AUTO:BANDEAU:START -->
> Environnement de bureau et mobile (MIT, TypeScript) qui pilote une flotte d'agents de code en CLI avec ses propres abonnements — un worktree git par tâche, orchestration d'agents, revue de diff annotée, pilotage depuis le téléphone, sur la machine locale ou distante.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Application TypeScript | open-source | self-hébergé · mono-nœud | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Orca n'est pas un agent : il lance ceux qui tournent en terminal (Claude Code, Codex, OpenCode, Goose et d'autres) et donne à chaque tâche son **worktree git**, sa branche et ses terminaux, pour qu'ils travaillent en parallèle sans se gêner. Un agent peut découper un gros travail et lancer des agents exécutants. On relit les diffs, on annote des lignes, on renvoie les remarques à l'agent. L'application mobile prévient quand un agent attend. Des *bots* répondent depuis Slack, Linear ou GitHub. Version 1.4.321 du 2026-12-23, licence MIT.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Plusieurs agents en parallèle sur le même dépôt, avec une interface plutôt que tmux | Un seul agent à la fois dans un terminal : rien à gagner |
| Suivre et relancer les agents depuis un téléphone | Besoin d'un modèle : Orca n'en fournit pas, les agents s'installent et se paient à part |
| Faire tourner les agents sur une autre machine (SSH ou serveur Orca distant) | Travailler seulement en terminal : `orca serve` tourne sans écran, mais il se pilote depuis un client de bureau, web ou mobile → [[Claude Squad]] |
| Garder ses abonnements et ses agents existants | Un projet qui exige des versions stables dans le temps : des releases sortent tous les jours |

## Mise en œuvre

- Installation — Installeur sur orca.dev ou releases GitHub ; `brew install --cask stablyai/orca/orca` sur macOS ; `yay -S stably-orca-bin` sur Arch
- Point d'entrée — Application de bureau, application mobile, commande `orca` (`orca-ide` sous Linux) utilisable par les agents
- Prérequis — Git et au moins un agent de code en CLI déjà authentifié
- Exécution — Sur le poste ou sur une machine distante à soi. Télémétrie d'usage active par défaut, coupée par `DO_NOT_TRACK=1` ou dans les réglages
- Coût — Gratuit ; le coût est celui des abonnements des agents

## Écosystème

### Alternatives

- [[Claude Squad]] — Application de terminal (AGPL-3.0, Go) qui gère plusieurs agents de code en parallèle, chacun dans une session tmux et un worktree git à lui, avec aperçu, diff, validation et poussée de la branche — mais tmux et gh sont requis, et l'AGPL pèse si l'outil est offert en service. — tient dans un terminal, sur tmux ; Orca est une application graphique avec accès mobile.
- [[Vibe Kanban]] — Application locale (Apache-2.0, Rust) : un tableau Kanban où chaque carte lance un agent de code dans un espace de travail isolé — branche, terminal, serveur de développement — avec revue de diff commentée et création de pull request — mais la société bloop qui la portait a fermé le 2026-04-10 et le projet vit en maintenance communautaire. — organise le travail en cartes d'un tableau ; Orca, en espaces de travail par worktree.
- [[t3code]] — Plan de contrôle open source au-dessus des agents de code installés sur la machine (Claude Code, Codex, OpenCode, Pi, GitHub Copilot, tout agent ACP) : desktop, web et mobile ; le code est écrit par l'agent piloté, avec son modèle. — même place au-dessus des CLI d'agents, en plus sobre.

## Ressources

- Documentation — https://orca.dev/docs
- Dépôt — https://github.com/stablyai/orca

## Voir aussi

- [[Gestion de projet]] — le hub du sous-domaine
- [[Branches courtes et worktrees pour agents]] — isoler le travail de chaque agent
- [[Agents de code]] — les agents que l'application pilote
