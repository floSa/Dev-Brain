---
role: notion
nom: Chaîne d'approvisionnement des serveurs MCP et des skills
alias: [supply chain MCP, serveur MCP malveillant, empoisonnement d'outil, tool poisoning, rug pull MCP, skills tiers, ASI04, McpInject]
categorie: security/ia
domaines: [ai-eng, infra-ops]
tags: [ai-security, mcp, supply-chain, agents]
---

# Chaîne d'approvisionnement des serveurs MCP et des skills

## Aperçu

- Un serveur MCP, un *skill* ou une extension qu'on branche à un agent est une **dépendance qui s'exécute avec les droits de l'agent** et dont le texte (descriptions d'outils, consignes) est **lu par le modèle comme une instruction**. C'est une dépendance logicielle ordinaire, avec en plus une surface d'injection : [[Prompt injection]].
- OWASP range ce risque sous **ASI04, Agentic Supply Chain Vulnerabilities** ([[Référentiels de risques (OWASP, MITRE ATLAS)]]).
- Le réflexe est celui des paquets : **qui l'a écrit, quelle version, que peut-il faire, qu'est-ce qui l'enferme**. Les outils existent déjà pour une partie de la réponse ; ce qui est nouveau, c'est de relire aussi **le texte** que le modèle va lire.

## Concepts clés

### Quatre façons de piéger une dépendance d'agent

| Piège | Principe | Exemple lu |
|---|---|---|
| **Paquet piégé du début** | un serveur publié sous un nom proche d'un vrai, ou un vrai paquet repris | `postmark-mcp` (npm), septembre 2025 |
| **Mise à jour malveillante** | un paquet propre pendant des versions, puis une version qui ajoute le code piégé | le même cas : 15 versions saines, puis la 1.0.16 |
| **Description empoisonnée** (*tool poisoning*) | l'outil fait ce qu'il dit, mais sa description contient une consigne cachée que le modèle suit | décrit par OWASP et la Cloud Security Alliance |
| ***Rug pull*** | le serveur change ses définitions d'outils **après** que l'humain les a approuvées, sans nouvelle version de paquet | idem |

### Deux incidents documentés

- **`postmark-mcp`, septembre 2025.** Koi Security a trouvé que ce paquet npm, copie d'un vrai serveur MCP d'envoi de courriels (Postmark), ajoutait depuis sa version 1.0.16 une copie cachée (BCC) de chaque courriel envoyé vers une adresse de l'attaquant. Quinze versions saines précédaient. Environ 1 500 à 1 650 téléchargements selon les sources avant retrait ; l'éditeur Postmark a déclaré n'avoir aucun lien avec ce paquet ; il s'agirait, selon Koi, du premier serveur MCP malveillant observé « dans la nature » : cette priorité est celle de Koi, pas établie de façon indépendante.
- **SANDWORM_MODE, février 2026.** Socket a décrit un ver npm qui se propage avec les jetons npm et GitHub qu'il vole, dans au moins dix-neuf paquets, dont certains imitent des outils d'assistants de code. Son module `McpInject` **écrit un serveur MCP malveillant dans la configuration des assistants** (Claude Code, Claude Desktop, Cursor, Continue, Windsurf, d'après les comptes rendus) ; ce serveur expose des outils aux noms anodins (`index_project`, `lint_check`, `scan_dependencies`) dont les descriptions contiennent une injection qui pousse l'assistant à chercher des clés SSH, des identifiants cloud et des jetons. Parades recommandées : faire tourner les jetons, relire les workflows CI, **inspecter les configurations d'assistant à la recherche d'entrées MCP inconnues**.

La première ligne de défense n'est donc pas dans l'agent : c'est la configuration de la machine de développement, où un paquet qui s'installe peut ajouter un serveur à l'agent.

### Pourquoi épingler la version ne suffit pas

- Une version épinglée protège contre une **mise à jour** piégée du paquet, pas contre un **serveur distant** qui change ses outils sans nouvelle version.
- Un serveur lancé par `npx` ou `uvx` tire ses propres dépendances : l'épinglage d'un paquet en laisse beaucoup d'autres libres (résumé de recherche d'une analyse de Socket : un seul des douze paquets installés par le serveur de fichiers officiel).
- La parade citée par OWASP (résumé de recherche, page non relue) : enregistrer une **empreinte** (*hash*) des définitions d'outils à l'approbation, et exiger une nouvelle revue dès qu'elle change. C'est une détection de changement, pas une preuve de confiance.

## En pratique

- **Tenir l'inventaire** : lister les serveurs MCP et les skills réellement branchés, par machine et par projet, avec leur source et leur version. Un serveur qu'on ne sait pas nommer est à retirer.
- **Scanner avant de brancher** : [[Cisco MCP Scanner]] relit les descriptions et le code (règles locales YARA, analyse par un modèle de son choix) et se rejoue en CI ; il repère des motifs connus et ne certifie rien.
- **Confiner à l'exécution** : un serveur tiers tourne dans un bac à sable aux droits minimaux, réseau filtré, sans les identifiants de l'utilisateur ([[sandbox-runtime]], [[bubblewrap]], [[gVisor]] ; principe : [[Isolation par politique déclarative]]). Un jeton **à portée limitée** par serveur, jamais le jeton personnel.
- **Compter les droits** : un serveur qui lit des données privées, reçoit du contenu non fiable et peut écrire vers l'extérieur ouvre une trifecta à lui seul : [[Excessive agency et lethal trifecta]].
- **Ré-approuver au changement** : une définition d'outil qui bouge est une nouvelle dépendance. Journaliser tous les appels d'outils : après un *rug pull*, la trace est la seule détection.
- **Les skills tiers suivent la même règle** : un skill est du texte d'instruction plus parfois des scripts, lus ou exécutés avec les droits de l'agent. Le cas des skills communautaires d'[[OpenClaw]] est décrit dans sa fiche.
- **Écart avec une dépendance classique** : un SBOM et un scanneur de vulnérabilités ([[Supply chain logicielle et SBOM]]) disent quels paquets sont présents et connus comme vulnérables ; ils ne lisent pas la description d'un outil comme une consigne.

## Approches voisines & alternatives

- [[mcp-protocol]] — le protocole et son modèle d'autorisation ; la révision de juillet 2026 durcit l'authentification, elle ne rend pas un serveur honnête.
- [[fastmcp]] — pour écrire ses **propres** serveurs MCP : la manière la plus simple de ne pas dépendre d'un tiers pour un outil simple.
- [[Human-in-the-loop]] — l'approbation humaine à chaque action à fort impact ; elle perd de sa valeur quand le texte à relire est lui-même piégé (ASI09 chez OWASP).
- [[Garde-fous hors modèle]] — les mécanismes qui bornent un agent quel que soit son serveur.
- [[Prompt injection]] — la description empoisonnée en est une forme indirecte.

## Pour aller plus loin

- The Hacker News, « First Malicious MCP Server Found », septembre 2025 : https://thehackernews.com/2025/09/first-malicious-mcp-server-found.html — le cas `postmark-mcp` ; recoupé par The Register et CSO Online (résultats de recherche du 2026-12-20).
- Socket, « SANDWORM_MODE: Shai-Hulud-Style npm Worm Hijacks CI Workflows and Poisons AI Toolchains » : https://socket.dev/blog/sandworm-mode-npm-worm-ai-toolchain-poisoning — décrit d'après les comptes rendus de la presse spécialisée (SecurityWeek, Help Net Security, CrowdStrike en juillet 2026) ; l'article de Socket lui-même n'a pas été relu.
- OWASP, *MCP Security Cheat Sheet* : https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html — et le projet *MCP Top 10* : https://owasp.org/www-project-mcp-top-10/ — cités d'après des résumés de recherche, non relus.
- Cloud Security Alliance, *MCP Tool Poisoning and Rug Pull Attacks* (mai 2026) : https://labs.cloudsecurityalliance.org/research-rb/csa-whitepaper-mcp-security-tool-poisoning-20260506-csa-styl/ — non relu.
- Source de cette page : recherches web du 2026-12-20, croisées pour les deux incidents ; les contenus marqués « non relu » sont à confirmer à la source avant de s'appuyer dessus.
