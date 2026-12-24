---
role: brique
nom: SkillSpector
alias: [skillspector, NVIDIA SkillSpector, NVIDIA/SkillSpector]
pitch: "Scanner de skills d'agent de NVIDIA (Apache-2.0, Python) — avant installation, cherche injections de prompt, exfiltration, code dangereux et risques de chaîne d'approvisionnement, par analyse statique puis, en option, par un LLM, avec un score de 0 à 100 et des rapports JSON ou SARIF."
categorie: security/ia
famille: cli
domaines: [ai-eng, infra-ops]
licence_type: open-source
maturite: production
langage: Python
alternatives: []
complements: ["[[Cisco MCP Scanner]]"]
tags: [ai-security, agent-skill, supply-chain, mcp]
url_docs: https://docs.nvidia.com/skills/scanning-agent-skills
url_repo: https://github.com/NVIDIA/SkillSpector
---

# SkillSpector

<!-- AUTO:BANDEAU:START -->
> Scanner de skills d'agent de NVIDIA (Apache-2.0, Python) — avant installation, cherche injections de prompt, exfiltration, code dangereux et risques de chaîne d'approvisionnement, par analyse statique puis, en option, par un LLM, avec un score de 0 à 100 et des rapports JSON ou SARIF.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI Python | open-source | en ligne de commande, rien à héberger | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Un *skill* installé dans un agent de code s'exécute avec ses droits, souvent sans relecture. SkillSpector répond avant l'installation à la question : ce skill est-il sûr ? Il lit un dossier, un fichier, une archive zip, une URL ou un dépôt Git, sans jamais exécuter le code analysé, et applique des motifs, une analyse de l'arbre syntaxique Python et des règles YARA. Une seconde passe facultative fait juger les fichiers par un modèle. Version 2.14.0 du 2026-12-15, licence Apache-2.0.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Des skills ou des serveurs MCP **tiers** vont être installés et il faut un contrôle avant | Un confinement : l'outil signale, il n'isole rien |
| Bloquer une installation en CI sur le code de sortie (0, 1, 2) ou le rapport SARIF | Texte non anglais, texte dans des images, code compilé ou chiffré : détection limitée |
| Une base de référence pour ne signaler que les nouveaux écarts | Aucun contenu ne doit sortir avec les réglages par défaut : l'analyse par LLM est **active** sauf `--no-llm` |
| Un agent qui contrôle lui-même un skill, via le serveur MCP `skillspector mcp` | Une preuve de sûreté : le comportement à l'exécution n'est pas observé |

## Mise en œuvre

- Installation — `uv tool install --python 3.13 skillspector` ; extra `[mcp]` pour le serveur MCP ; image Docker à construire depuis le dépôt
- Point d'entrée — `skillspector scan <cible> --no-llm`
- Prérequis — Python 3.12 ou 3.13 (roues YARA) ; pour la seconde passe, un fournisseur de modèle, dont Ollama ou tout serveur compatible OpenAI
- Exécution — En local. Même avec `--no-llm`, les noms et versions des dépendances partent vers OSV.dev, sauf base locale désignée par `SKILLSPECTOR_OSV_DB_PATH`
- Coût — Gratuit ; la seconde passe coûte les appels du modèle

## Écosystème

### Compléments

- [[Cisco MCP Scanner]] — Scanner de sécurité pour serveurs MCP de Cisco (Apache-2.0) — analyse les outils, prompts et ressources d'un serveur MCP, ou son code source, avec trois moteurs combinables : règles YARA locales, analyse par un LLM au choix (via LiteLLM) et, en option, l'API cloud de Cisco AI Defense ; en ligne de commande ou en serveur REST, avec un mode hors ligne pour la CI. — l'un juge les skills avant installation, l'autre les serveurs MCP avant branchement.

## Ressources

- Documentation — https://docs.nvidia.com/skills/scanning-agent-skills
- Dépôt — https://github.com/NVIDIA/SkillSpector

## Voir aussi

- [[Chaîne d'approvisionnement des serveurs MCP et des skills]] — la notion : pourquoi un skill tiers est une dépendance à contrôler
- [[Prompt injection]] — une des familles de motifs recherchées
- [[Systèmes IA]] — le hub du dossier
