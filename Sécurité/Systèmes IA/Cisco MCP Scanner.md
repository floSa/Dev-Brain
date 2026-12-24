---
role: brique
nom: Cisco MCP Scanner
alias: [mcp-scanner, cisco-ai-mcp-scanner, cisco-ai-defense/mcp-scanner, MCP Scanner]
pitch: "Scanner de sécurité pour serveurs MCP de Cisco (Apache-2.0) — analyse les outils, prompts et ressources d'un serveur MCP, ou son code source, avec trois moteurs combinables : règles YARA locales, analyse par un LLM au choix (via LiteLLM) et, en option, l'API cloud de Cisco AI Defense ; en ligne de commande ou en serveur REST, avec un mode hors ligne pour la CI."
categorie: security/ia
famille: cli
licence_type: open-source
maturite: production
langage: Python
alternatives: []
complements: ["[[sandbox-runtime]]", "[[SkillSpector]]"]
tags: [ai-security, mcp, supply-chain]
url_docs: https://github.com/cisco-ai-defense/mcp-scanner#readme
url_repo: https://github.com/cisco-ai-defense/mcp-scanner
---

# Cisco MCP Scanner

<!-- AUTO:BANDEAU:START -->
> Scanner de sécurité pour serveurs MCP de Cisco (Apache-2.0) — analyse les outils, prompts et ressources d'un serveur MCP, ou son code source, avec trois moteurs combinables : règles YARA locales, analyse par un LLM au choix (via LiteLLM) et, en option, l'API cloud de Cisco AI Defense ; en ligne de commande ou en serveur REST, avec un mode hors ligne pour la CI.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI Python | open-source | en ligne de commande, rien à héberger | production | à jour · 2026-12-15 |
<!-- AUTO:BANDEAU:END -->

## Définition

Outil Python qui **inspecte un serveur MCP avant qu'on le branche à un agent**. Il lit les descriptions d'outils, de prompts et de ressources que le serveur déclare, ou son code source, et signale ce qui ressemble à un piège : consigne cachée dans une description (empoisonnement d'outil), exfiltration, dépendance vulnérable. C'est le contrôle d'entrée de la [[Chaîne d'approvisionnement des serveurs MCP et des skills]].

Trois moteurs, utilisables ensemble ou seuls (README) :

- des **règles YARA**, locales, sans clé ni réseau ;
- une **analyse par LLM**, qui demande à un modèle de juger les descriptions ; elle exige l'accès à un fournisseur de modèle, mais tout modèle pris en charge par LiteLLM convient, avec une adresse de base personnalisable : un modèle local suffit sur site ;
- l'**API Cisco AI Defense**, un service cloud avec clé : à écarter dans un environnement coupé d'Internet.

**Relevé le 2026-12-20.** Licence Apache-2.0, lue dans le fichier `LICENSE` ; version 4.8.9 du 2026-12-15 ; dépôt créé le 2025-09-24, environ 1 200 étoiles : un outil jeune, mais à cadence de versions soutenue. Le README décrit aussi le balayage statique de définitions JSON déjà extraites (utilisable en CI et sans accès au serveur), le balayage du code source, l'audit des dépendances Python (`pip-audit`), l'analyse de binaires par VirusTotal (clé facultative), le balayage de paquets PyPI dans un bac à sable Docker et un contrôle de préparation à la production.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Des serveurs MCP **tiers** vont être branchés à un agent et il faut un contrôle avant, **rejouable en CI** | Un contrôle exige zéro appel sortant : seuls YARA et le balayage statique sont purement locaux ; l'analyse par LLM suppose un modèle (local possible) |
| Les définitions d'outils peuvent être **figées en JSON** puis balayées hors ligne, y compris en milieu isolé | Une **garantie** est attendue : un scanner repère des motifs connus, il ne prouve pas qu'un serveur est sain |
| Un balayage du **code source** d'un serveur MCP maison avant publication | Le serveur est exécuté sans confinement ensuite : le scanner ne remplace pas [[sandbox-runtime]] ni [[bubblewrap]] |

## Mise en œuvre

- Installation — `uv tool install --python 3.13 cisco-ai-mcp-scanner`
- Point d'entrée — la commande `mcp-scanner` (CLI) ou un serveur REST ; choix des moteurs par option
- Prérequis — Python 3.11.4 ou plus ; pour l'analyse par LLM, une clé et une adresse de fournisseur (variables d'environnement `MCP_SCANNER_LLM_*`) ; pour Cisco AI Defense, une clé d'API
- Exécution — en local ; le serveur REST s'héberge soi-même
- Coût — gratuit ; l'analyse par LLM coûte les appels du modèle choisi, l'API Cisco suit son offre

## Limites à connaître

- **Un scanner ne vaut que par ses règles et son juge.** Un détournement bien rédigé, ou un serveur qui change ses descriptions après le contrôle (*rug pull*), passe entre deux balayages : ré-analyser à chaque mise à jour, voir la notion [[Chaîne d'approvisionnement des serveurs MCP et des skills]].
- **L'analyse par LLM est elle-même exposée** à l'injection : on soumet à un modèle un texte écrit par un attaquant potentiel.
- **Un moteur sur trois est un service cloud** de l'éditeur : ne pas l'activer sur un site isolé.

## Écosystème

### Alternatives

- *Aucune alternative n'a de fiche. Snyk Agent Scan (ex-`mcp-scan`, Apache-2.0, environ 3 400 étoiles) couvre aussi les skills, mais le README exige un jeton `SNYK_TOKEN` et passe par une API d'analyse de Snyk, avec une limite d'usage quotidienne en offre gratuite (lu le 2026-12-20) : un service distant, donc écarté par la règle du brain sur site.*

### Compléments

- [[sandbox-runtime]] — Outil en ligne de commande et bibliothèque de bac à sable léger d'Anthropic (Apache-2.0, préversion bêta) — restrictions de fichiers et de réseau au niveau du système d'exploitation, sans conteneur : Seatbelt sur macOS, bubblewrap sur Linux, proxy HTTP et SOCKS5 à liste de domaines ; Windows en alpha. — le scanner juge un serveur avant son branchement ; le bac à sable borne ses dégâts s'il est piégé malgré tout.
- [[SkillSpector]] — Scanner de skills d'agent de NVIDIA (Apache-2.0, Python) — avant installation, cherche injections de prompt, exfiltration, code dangereux et risques de chaîne d'approvisionnement, par analyse statique puis, en option, par un LLM, avec un score de 0 à 100 et des rapports JSON ou SARIF. — contrôle les skills, que Cisco MCP Scanner ne vise pas.

## Ressources

- Documentation — https://github.com/cisco-ai-defense/mcp-scanner#readme
- Dépôt — https://github.com/cisco-ai-defense/mcp-scanner

## Voir aussi

- [[Chaîne d'approvisionnement des serveurs MCP et des skills]] — la notion : pourquoi un serveur MCP est une dépendance à contrôler
- [[mcp-protocol]] — le protocole et son modèle de confiance
- [[Prompt injection]] — l'empoisonnement d'outil en est une forme indirecte
- [[Systèmes IA]] — le hub du dossier
