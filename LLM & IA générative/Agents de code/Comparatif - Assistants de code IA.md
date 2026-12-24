---
role: comparatif
nom: Comparatif - Assistants de code IA
categorie: llm/agent-de-code
tags: [code-assistant, agents, code-generation]
---

# Comparatif - Assistants de code IA

> On tranche sur : ce que la brique fait dans la chaîne — écrire le code, dire à l'agent quoi écrire, lui imposer une discipline par un jeu de skills, superviser plusieurs agents, ou leur fournir le contexte — puis, pour celles qui écrivent, où l'on travaille et à qui part le code (fournisseur, clé propre ou modèle local).

![[Comparatif - Assistants de code IA.base]]

## Ce qui départage

- [[Aider]] — le pair-programmeur du **terminal**, agnostique de l'éditeur : chaque édition devient un **commit git atomique**, donc annulable une par une, et une *repo map* de toute la base sert de contexte. Tout passe par git — un dépôt non initialisé ou sale complique le suivi — et cette repo map fait grimper la facture sur un gros dépôt.
- [[Cline]] — l'agent autonome dans l'IDE, avec la boucle **Plan/Act** : il raisonne d'abord sur une stratégie, puis exécute avec approbation à chaque étape. C'est aussi le seul du lot dont le support **MCP est de première classe** (marketplace, stdio/SSE) — ce qui élargit d'autant la surface d'exécution à vérifier.
- [[Continue]] — le seul à faire de l'**autocomplétion inline** en plus du chat, de l'édition et de l'agent, dans VS Code comme dans JetBrains, avec *bring your own model* — local ou API. Réserve à surveiller : le plugin JetBrains est passé en maintenance communautaire, l'éditeur poussant vers la CLI.
- [[pi]] — le seul CLI de codage dont le **LLM auto-hébergé est un citoyen de première classe** : `/login llama.cpp`, gestion des modèles chargés, tout endpoint OpenAI- ou Anthropic-compatible déclarable. Contrepartie écrite noir sur blanc dans son README : **aucun système de permissions** — ni fichiers, ni processus, ni réseau. L'isolation est à la charge de l'utilisateur.
- [[freebuff]] — l'inverse exact de pi sur le même axe : **ni clé API ni paiement**, les modèles étant hébergés par l'éditeur et le service financé par la publicité. Le prix est le sujet de la fiche — prompts et contenu collé analysés pour le ciblage, soumissions réutilisables pour l'entraînement, sessions journalières plafonnées. À écarter dès qu'il s'agit de code client.
- [[OpenCode]] — l'agent de **terminal à fournisseur libre** : plus de 75 fournisseurs et tout serveur local compatible OpenAI (Ollama, llama.cpp, LM Studio, vLLM), MIT. Piège de nom : le projet Go `opencode-ai/opencode` est archivé et continue sous le nom Crush, qui n'est pas libre (FSL) ; la fiche vise `anomalyco/opencode`.
- [[Goose]] — le seul du lot qui ne se limite pas au code : agent **généraliste** en application desktop, CLI et API, extensions MCP, gouvernance Linux Foundation. Ses appels d'outils exigent un modèle capable : un petit modèle local le réduit à du chat.
- [[Qwen Code]] — l'agent de **terminal issu de Gemini CLI** (v0.8.2 à l'origine, indépendant depuis la 0.1), avec plugins d'éditeur (VS Code, Zed, JetBrains) et mode démon. Parle aux protocoles OpenAI, Anthropic, Gemini et Qwen et aux modèles locaux Ollama et vLLM. Le palier gratuit par OAuth est arrêté : il faut une clé ou un serveur local.
- [[Zoo Code]] — l'extension VS Code **par modes** (Code, Architect, Ask, Debug, modes sur mesure), suite communautaire de Roo Code après l'arrêt de celui-ci. Garde-fou contre les commandes dangereuses et orchestration de sous-tâches. Projet né en 2026-04 : équipe de volontaires, et le mode proxy de son offre en ligne fait transiter le code par ses serveurs.
- [[Kilo Code]] — le même agent en **extension VS Code, plugin JetBrains et CLI**, bâti sur le code d'OpenCode. Plus de 30 fournisseurs par clé propre, dont Ollama et LM Studio ; le fournisseur intégré demande un compte chez l'éditeur, qu'une clé propre évite. Versions très fréquentes.
- [[Spec Kit]] — n'écrit pas de code : il impose le **spec-driven development**, une spécification exécutable qui devient la source de vérité et pilote l'agent, plus une « constitution » de principes à respecter. L'effort se déplace vers l'amont sans disparaître — une spec bâclée produit un code bâclé.
- [[OpenSpec]] — l'étage de la spécification, **sans rôles** : un dossier `openspec/` garde les specs de ce qui est vrai et un dossier par **changement** (proposition, delta `ADDED`/`MODIFIED`/`REMOVED`, design, tâches), archivé une fois livré. Il se pose sur du code existant sans le documenter d'abord, et s'installe dans plus de trente agents. Deux bornes : une **télémétrie anonyme active par défaut** (trois moyens de la couper), et des *stores* multi-dépôts encore en bêta.
- [[BMAD]] — l'étage complet : cinq **agents nommés** (analyste, chef de produit, architecte, UX, développeur) et une trentaine de skills qui couvrent idée, PRD, architecture, découpage en stories, construction relue, rétrospective d'epic. Une unité de build tient en une session et une conversation neuve. Bornes : `uv` requis, la **release v6.12.1** et la branche `main` s'installent et se nomment différemment, et la clause de marque interdit de réutiliser le nom. Lire [[BMAD - la méthode]] puis [[BMAD - tour complet des skills]].
- [[i-have-adhd]] — un fichier `SKILL.md`, rien à exécuter : dix règles qui reformatent la **sortie** de l'agent — action d'abord, état rappelé à chaque tour, ni préambule ni récapitulatif. Effet fort sur la verbosité, **nul sur la justesse**.
- [[t3code]] — un **plan de contrôle**, pas un assistant : il ne parle à aucun LLM et pilote des CLI déjà installées (Claude Code, Codex, Cursor, OpenCode, Grok), depuis un desktop, un navigateur ou un téléphone. Qualité, coût et confidentialité restent entièrement ceux de la CLI sous-jacente.
- [[swarm-forge]] — orchestre plusieurs agents en parallèle sur **tmux**, chacun dans son propre **git worktree**, avec des handoffs asynchrones et une porte d'audit qui interdit de resoumettre un handoff inchangé. Bloquant en contexte professionnel : le dépôt **ne déclare aucune licence**, donc n'accorde aucun droit d'usage.
- [[Maka]] — l'axe est la **traçabilité** : chaque message, appel d'outil et décision de permission part dans un journal **append-only** rejouable, local. Deux bornes dures : **Linux n'est pas supporté**, et aucune release Apache n'est encore publiée.
- [[Graphify]] — ne code pas, il **cartographie** : le dépôt indexé en knowledge graph (Tree-sitter, communautés Leiden, *god nodes*), que l'assistant lit avant de grep. Le graphe est un artefact à régénérer — périmé, il induit l'assistant en erreur.
- [[ai-memory]] — l'autre fournisseur de contexte, mais dans le temps plutôt que dans l'espace : un serveur MCP qui consolide les sessions en **wiki markdown versionné par git**, ce qui permet de quitter une CLI au milieu d'une tâche et de reprendre sous une autre. Windows natif expérimental, WSL2 recommandé.
- [[Superpowers]] — un **cycle imposé** sous forme de quinze skills : brainstorming, plan en tâches de deux à cinq minutes, un sous-agent par tâche relu deux fois, TDD, revue, et « terminé » seulement sur preuve. Il se déclenche seul et consomme beaucoup d'appels au modèle ; trop lourd pour une petite correction.
- [[Skills d'Addy Osmani]] — le **catalogue le plus large** : vingt-cinq skills et neuf commandes (`/spec` à `/ship`), de l'interrogatoire à la livraison, avec sécurité, performance web, observabilité et API. On choisit par étape ; rien n'est enchaîné, et le dossier `references/` commun manque à une installation skill par skill.
- [[Skills de Matt Pocock]] — des skills **petits et composables** qui commencent par un interrogatoire (`grill-me`, `grill-with-docs`) avant spécification, tickets et TDD ; il refuse explicitement les méthodes qui possèdent le processus. Trois skills ciblent l'écosystème TypeScript de l'auteur, et `git-guardrails-claude-code` bloque aussi `git push`.
- [[Ponytail]] — l'inverse d'un cycle : **une seule discipline**, descendre l'échelle « faut-il l'écrire, existe-t-il déjà, la bibliothèque standard le fait-elle » avant de coder, plus des commandes de revue et d'audit de la sur-ingénierie. Les gains annoncés (−54 % de code) sont ceux de l'auteur, mesurés sur un seul modèle.
- [[pm-skills]] — l'**amont du code** : découverte, hypothèses, PRD, histoires, sprints, notes de version, plus un plugin d'audit statique d'application écrite par IA. Pensé pour un rôle de produit ; les commandes ne tournent que sous Claude Code.
- [[skills CLI]] — n'écrit aucun code : il **distribue** les skills (recherche, installation dans des dizaines d'agents, fichier de verrouillage), là où les jeux de skills en sont le contenu. Télémétrie active par défaut.

## Voir aussi

- [[Comparatifs]] — le hub qui réunit tous les comparatifs du brain, groupés par domaine.
