---
role: brique
nom: skills CLI
alias: [npx skills, vercel-labs/skills, skills.sh, find-skills]
pitch: "CLI open-source de Vercel (MIT, TypeScript) : `npx skills` cherche, installe, verrouille et met à jour des skills d'agents depuis un dépôt Git, une URL ou un dossier local, pour Claude Code, Codex, Cursor, OpenCode et des dizaines d'autres."
categorie: llm/agent-de-code
famille: cli
licence_type: open-source
maturite: production
langage: TypeScript
alternatives: []
complements: ["[[Agent Skills - la spécification]]"]
tags: [agent-skill, skills, agents]
url_docs: https://github.com/vercel-labs/skills/blob/main/docs/commands.md
url_repo: https://github.com/vercel-labs/skills
---

# skills CLI

<!-- AUTO:BANDEAU:START -->
> CLI open-source de Vercel (MIT, TypeScript) : `npx skills` cherche, installe, verrouille et met à jour des skills d'agents depuis un dépôt Git, une URL ou un dossier local, pour Claude Code, Codex, Cursor, OpenCode et des dizaines d'autres.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI TypeScript | open-source | en ligne de commande, rien à héberger | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Gestionnaire de paquets pour les skills d'agents. `npx skills add <source>` copie un skill
depuis un dépôt Git, une URL ou un chemin local dans le dossier de l'agent visé, par défaut par
lien symbolique vers une copie unique dans `.agents/skills/`. `skills-lock.json` garde une
empreinte de chaque skill, et son commit s'il vient d'un dépôt Git, ce qui permet de restaurer le même état et de repérer les
modifications locales. `find` cherche dans l'annuaire [skills.sh](https://skills.sh), `use`
exécute un skill sans l'installer, `init` crée un squelette `SKILL.md`.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Installer les mêmes skills dans plusieurs agents | Un seul agent qui a sa place de marché de plugins : elle suffit |
| Figer les skills d'un projet et les restaurer à l'identique (`skills install --frozen-lockfile`) | Poste sans Node.js 22.20 ou plus récent |
| Chercher un skill existant avant d'en écrire un | Prendre l'annuaire pour un gage de sûreté : un skill est une consigne lue par le modèle, et du code qu'il peut lancer ; le relire avant |
| | Aucun envoi vers l'extérieur toléré sans réglage : la télémétrie est active par défaut |

## Mise en œuvre

- Installation — rien à installer : `npx skills` (Node.js 22.20 ou plus)
- Point d'entrée — `npx skills add <propriétaire>/<dépôt>` dans le projet, `-g` pour tout l'utilisateur, `--skill` et `-a` pour viser un skill et un agent
- Prérequis — Git ; un agent qui lit les skills
- Exécution — en ligne de commande, en local ; `DISABLE_TELEMETRY=1` ou `DO_NOT_TRACK=1` coupent la télémétrie, mais aussi les audits de sécurité de skills.sh, consultés pour les dépôts GitHub publics
- Coût — gratuit, MIT

## Écosystème

### Compléments

- [[Agent Skills - la spécification]] — Spécification ouverte du format SKILL.md (dépôt Apache-2.0, documentation CC-BY-4.0, née chez Anthropic) : un dossier avec un frontmatter name et description, chargé en trois temps, que 46 produits listés sur le site prennent en charge — une spécification, pas un outil, rien à installer. — le format des dossiers que l'outil installe.

## Ressources

- Documentation — https://github.com/vercel-labs/skills/blob/main/docs/commands.md
- Dépôt — https://github.com/vercel-labs/skills

## Voir aussi

- [[Agents de code]] — le hub du dossier
- [[Agent skills]] — la notion : ce qu'est un skill et comment il se charge
- [[Chaîne d'approvisionnement des serveurs MCP et des skills]] — le risque d'un skill tiers
