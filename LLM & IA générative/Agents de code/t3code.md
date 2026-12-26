---
role: brique
nom: t3code
alias: [t3, T3 Code, t3.codes]
pitch: "Plan de contrôle open source au-dessus des agents de code installés sur la machine (Claude Code, Codex, OpenCode, Pi, GitHub Copilot, tout agent ACP) : desktop, web et mobile ; le code est écrit par l'agent piloté, avec son modèle."
categorie: llm/agent-de-code
famille: application
domaines: [ai-eng]
licence_type: open-source
os: "Windows, macOS, Linux, iOS, Android"
langage: TypeScript
alternatives: ["[[Cline]]", "[[Aider]]", "[[Continue]]", "[[Maka]]", "[[Orca]]"]
complements: []
tags: [code-assistant, agents, code-generation]
url_docs: https://github.com/pingdotgg/t3code/tree/main/docs
url_repo: https://github.com/pingdotgg/t3code
---

# t3code

<!-- AUTO:BANDEAU:START -->
> Plan de contrôle open source au-dessus des agents de code installés sur la machine (Claude Code, Codex, OpenCode, Pi, GitHub Copilot, tout agent ACP) : desktop, web et mobile ; le code est écrit par l'agent piloté, avec son modèle.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Application TypeScript | open-source | Windows, macOS, Linux, iOS, Android | — | à jour · 2026-12-23 |
<!-- AUTO:BANDEAU:END -->

## Définition

Ce n'est pas un assistant de codage, c'est un **plan de contrôle au-dessus d'agents** — *control
plane for coding agents*, dit le README, et sa FAQ précise qu'il n'est pas un harnais. t3code
pilote les agents déjà installés sur la machine : Claude Code, Codex, OpenCode, Grok Build,
Antigravity, Kiro, Pi, Muse Code, fx, GitHub Copilot et tout agent ACP. Cursor n'est plus listé :
son intégration est devenue Grok Build. Le code est écrit par l'agent, avec son compte et son
modèle. t3code appelle en revanche un modèle pour les textes annexes (titres de fils, noms de
branches, messages de commit) : par un agent, ou par une API dédiée, y compris compatible OpenAI.
Il apporte aussi une interface en français, un serveur MCP qui laisse un agent extérieur lire ou
lancer des fils, et l'accès à distance par **T3 Connect**.

**Verdict d'essai** (version 0.1.18, 2026-12-26) : peu d'intérêt pour qui n'emploie que Claude,
dont l'application couvre déjà l'essentiel ; utile pour réunir des agents de plusieurs marques.
Les échanges avec un vrai modèle Claude n'ont pas été essayés.

**À savoir avant le premier fil** :

- le mode de départ est **Accès complet** : l'agent agit sans demander ; le remplacer par
  **Supervisé** ;
- Supervisé ne protège pas la lecture des fichiers : à l'essai, Pi lit hors du projet, Pi et Claude
  Code (devant un modèle factice) lisent le `.env` sans demander ;
- la télémétrie est active au départ : la couper dans Settings → General → Privacy & telemetry, ou
  par `T3CODE_TELEMETRY_ENABLED=false`.

Sur la taxonomie du brain, la catégorie `llm/agent-de-code` est retenue faute de case
« orchestration / supervision d'agents » : c'est le rangement le moins faux, pas le rangement
juste — la refonte des domaines a précisé la nature, pas le sujet.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Réunir des agents de plusieurs marques dans une seule liste, et passer un fil de l'un à l'autre | N'employer que Claude : une couche de plus à installer et à tenir à jour, pour peu d'apport |
| Suivre ou reprendre une session d'agent depuis un téléphone pendant qu'elle tourne sur le poste de travail | Vouloir un agent qui édite le code lui-même : t3code n'en édite aucun, il supervise ceux qui le font |
| Rester sur ses abonnements existants : t3code ne revend pas de tokens | Exiger les modèles locaux comme voie prise en charge : la FAQ répond non. Détour essayé par OpenCode : 16 tâches réussies sur 20 avec un modèle de 4 milliards de paramètres. Pi dans t3code demande plus de 16 384 jetons de contexte |
| | Environnement qui exige de la stabilité : dépôt créé le 2026-02-08, version 0.1.x, une version de travail par nuit |
| | Dépendance à une évolution : les fonctionnalités proposées de l'extérieur sont en principe fermées (`CONTRIBUTING.md`) |
| | Accès distant non cadré : qui se connecte à t3code commande la machine de développement |

## Mise en œuvre

- Installation — programme autonome `t3` (`curl -fsSL https://t3.codes/install.sh | sh`, ou `install.ps1` sous Windows ; pas de binaire pour les Mac Intel), application de bureau (`brew install --cask t3-code`, `winget install T3Tools.T3Code`, `yay -S t3code-bin`, `.deb`, Nix), ou lanceur npm `npx t3@latest` pour un essai sans installation
- Point d'entrée — application de bureau, web, ou applications iOS et Android
- Prérequis — au moins un agent installé et authentifié sur la machine ; Node 22.16+, 23.11+ ou 24.10+ pour le seul lanceur npm
- Exécution — sur le poste ou un serveur ; Windows, macOS, Linux, iOS et Android en clients distants par réseau local, Tailscale ou T3 Connect (compte de l'éditeur)
- Coût — code MIT (marques exclues), gratuit ; restent les abonnements et modèles des agents. T3 Connect est gratuit jusqu'à 3 machines hôtes, au-delà par l'offre payante T3 Chat

## Écosystème

### Alternatives

Aucune des pages ci-dessous n'est un équivalent : t3code se place **au-dessus** de ces outils,
pas à côté d'eux.

- [[Cline]] — Agent de code autonome pour VS Code : modes Plan/Act avec validation pas-à-pas et support MCP de première classe.
- [[Aider]] — Pair-programmeur IA dans le terminal : édite ton dépôt git en langage naturel, commit automatique, agnostique de l'éditeur.
- [[Continue]] — Assistant IA open-source pour VS Code et JetBrains : chat, autocomplétion, édition et agent, avec le modèle de ton choix (local ou API).
- [[Maka]] — Espace de travail local-first pour agents IA, en incubation à l'ASF (Apache-2.0, Electron) — chaque message, appel d'outil et décision de permission est écrit dans un journal append-only rejouable sur la machine.
- [[Orca]] — Environnement de bureau et mobile (MIT, TypeScript) qui pilote une flotte d'agents de code en CLI avec ses propres abonnements — un worktree git par tâche, orchestration d'agents, revue de diff annotée, pilotage depuis le téléphone, sur la machine locale ou distante. — même place au-dessus des CLI, avec worktree par tâche et orchestration d'agents.

## Ressources

- Documentation — https://github.com/pingdotgg/t3code/tree/main/docs
- Documentation — https://t3.codes (site du projet)
- Dépôt — https://github.com/pingdotgg/t3code

## Voir aussi

- [[Agents de code]] — le hub du dossier
- [[Comparatif - Assistants de code IA]] — ce qui départage les briques du dossier
- [[Harnais d'agent]] — la couche qui entoure le modèle et exécute la boucle
- [[Agent patterns]] — patrons d'architecture d'agents
- [[agent-loops]] — la boucle perception / action d'un agent
