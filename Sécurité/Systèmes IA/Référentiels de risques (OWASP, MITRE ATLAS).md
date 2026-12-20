---
role: notion
nom: Référentiels de risques (OWASP, MITRE ATLAS)
alias: [OWASP Top 10 agentique, OWASP Agentic Top 10, ASI01, MITRE ATLAS, NIST AI 100-2, taxonomie des attaques sur l'IA, référentiels de sécurité IA]
categorie: security/ia
domaines: [ai-eng, infra-ops]
tags: [ai-security, agents]
---

# Référentiels de risques (OWASP, MITRE ATLAS)

## Aperçu

- Trois documents publics servent de **vocabulaire commun** pour parler des risques d'un système d'IA : les listes **OWASP** (quoi surveiller), la matrice **MITRE ATLAS** (ce que fait un attaquant, étape par étape) et la taxonomie **NIST AI 100-2** (les mots exacts des attaques sur l'apprentissage automatique).
- Ils ne protègent de rien : ils servent à **ne rien oublier** dans une analyse de risques, à nommer un incident de la même façon que les autres et à écrire un cahier des charges que le client reconnaît.
- Pour un projet à base d'agents, la liste la plus utile est le **Top 10 OWASP pour les applications agentiques**, parce qu'elle part de ce que l'agent *fait*, pas seulement de ce que le modèle *dit*. Le panorama de la liste « LLM » est dans [[AI security]].

## Concepts clés

### OWASP : des listes de risques, par famille d'application

| Liste | Pour quoi | Ce qui a été relu |
|---|---|---|
| **Top 10 pour les applications LLM** | une application qui appelle un modèle de langage | édition 2025 relue et détaillée dans [[AI security]] ; une édition **2026** a été publiée le 2026-08-03, qui renvoie à NIST, MITRE ATLAS, CWE et au Top 10 agentique — son contenu n'a **pas** été relu ici |
| **Top 10 pour les applications agentiques** (publié le 2025-12-09) | un agent qui planifie, appelle des outils, a de la mémoire | les dix titres ci-dessous, lus sur la page de l'annonce |
| **Aide-mémoire sur la sécurité MCP** et projet **MCP Top 10** | un serveur ou un client MCP | existence constatée dans les résultats de recherche ; contenu non relu |

Les dix risques agentiques (annonce officielle, lue le 2026-12-20) :

| Code | Titre | Ce que cela veut dire pour un projet |
|---|---|---|
| ASI01 | Agent Goal Hijack | un texte piégé change l'objectif de l'agent : [[Prompt injection]] |
| ASI02 | Tool Misuse | un outil légitime est détourné vers un résultat destructeur |
| ASI03 | Identity & Privilege Abuse | des identifiants qui fuient ou trop larges : [[Excessive agency et lethal trifecta]] |
| ASI04 | Agentic Supply Chain Vulnerabilities | serveurs MCP, outils, skills empoisonnés : [[Chaîne d'approvisionnement des serveurs MCP et des skills]] |
| ASI05 | Unexpected Code Execution | du langage naturel qui aboutit à une exécution de code : [[Sandboxing de code généré]] |
| ASI06 | Memory & Context Poisoning | une mémoire corrompue qui oriente les sessions suivantes |
| ASI07 | Insecure Inter-Agent Communication | des messages d'agent falsifiés entre agents |
| ASI08 | Cascading Failures | une fausse information qui se propage dans une chaîne automatisée |
| ASI09 | Human-Agent Trust Exploitation | une explication convaincante qui fait approuver une action nocive à l'humain |
| ASI10 | Rogue Agents | un agent qui s'écarte de sa mission ou la dissimule |

Les exemples d'incidents que l'annonce associe à ces risques (EchoLeak, Amazon Q, l'exploitation du serveur MCP de GitHub, AutoGPT, une attaque de mémoire sur Gemini, un incident Replit) sont ceux d'OWASP ; ils n'ont pas été recoupés ici.

### MITRE ATLAS : la matrice des techniques d'attaque

ATLAS est à l'IA ce qu'ATT&CK est aux systèmes d'information : une matrice de **tactiques** (le but de l'attaquant à une étape) et de **techniques** (la façon d'y arriver), avec des études de cas réelles et des mesures de parade. La version de données **v2026.11** (publiée le 2026-11-27) compte 1 matrice, 16 tactiques, 137 techniques, 98 sous-techniques, 44 mesures de parade et 85 études de cas. Le dépôt de données est public (`mitre-atlas/atlas-data`) ; sa licence n'a pas été vérifiée au fichier.

### NIST AI 100-2 : le dictionnaire

*Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations*, édition **E2025**, version finale du 2025-03-24 (Apostol Vassilev pour le NIST, avec Alina Oprea, Alie Fordyce et Hyrum Anderson). Elle organise les attaques par type de méthode d'apprentissage, étape du cycle de vie et objectifs, capacités et connaissances de l'attaquant. C'est la référence quand il faut définir un mot (empoisonnement, évasion, extraction) dans un livrable.

## En pratique

- **Cadrer un projet d'agent** : parcourir ASI01 à ASI10 comme une liste de contrôle, et noter pour chaque risque ce qui l'écarte ou le borne dans le projet (isolation, droits, approbation humaine). Un risque sans réponse écrite est une question à poser à l'équipe.
- **Nommer un test** : une sonde de [[garak]] ou une règle de [[promptfoo]] gagne à citer le risque visé (« ASI01 », « LLM01 ») ; le rapport devient lisible par quelqu'un qui n'a pas écrit le test.
- **Écrire un scénario d'attaque** : partir d'une technique ATLAS, décrire l'étape précédente et la suivante ; c'est plus utile qu'une liste de risques isolés quand il faut décider où mettre un contrôle.
- **Ne pas en faire une conformité** : être « conforme à l'OWASP Top 10 » ne veut rien dire, ce sont des listes de risques et non des exigences. Ce qui se vérifie, ce sont les contrôles que le projet met en face de chaque risque.
- **Dater la référence** : les listes changent d'une édition à l'autre (la liste LLM de 2025 n'est plus celle de 2026). Écrire l'édition citée.

## Approches voisines & alternatives

- [[AI security]] — la liste OWASP LLM 2025 détaillée risque par risque.
- [[Excessive agency et lethal trifecta]] — deux risques de cette famille traités en profondeur.
- [[Garde-fous hors modèle]] — les mécanismes qui répondent à plusieurs des risques agentiques.
- [[Prompt injection]] — la cause de ASI01 et de bien des autres.
- [[Supply chain logicielle et SBOM]] — la même idée de dépendance contrôlée, côté logiciel classique.

## Pour aller plus loin

- OWASP GenAI, annonce du *Top 10 for Agentic Applications for 2026* (2025-12-09) : https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/ — les dix titres et leurs codes viennent de cette page, lue le 2026-12-20.
- MITRE ATLAS : https://atlas.mitre.org/ ; données : https://github.com/mitre-atlas/atlas-data — décompte de la version v2026.11 lu dans les notes de version, le 2026-12-20.
- NIST, *AI 100-2 E2025* : https://csrc.nist.gov/pubs/ai/100/2/e2025/final — date et auteurs lus sur la page de la publication, le 2026-12-20.
- OWASP, aide-mémoire sur la sécurité MCP : https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html — cité pour son existence, non relu.
