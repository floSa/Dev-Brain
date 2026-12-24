---
role: hub
nom: Systèmes IA
alias: [sécurité des systèmes IA]
pitch: La surface d'attaque d'un système qui embarque un modèle, et les défenses qui tiennent.
domaines: [ai-eng, infra-ops]
tags: [ai-security, prompt-injection, jailbreak, guardrails]
---

# Systèmes IA

> La surface d'attaque d'un système qui embarque un modèle, et les défenses qui tiennent.

## Ce qu'il faut comprendre

- Ces pages sont rangées **sous « Sécurité » et non sous « LLM & IA générative »**, contre l'ordre de l'arbre de décision qui met D1 (« a besoin d'un LLM ») avant D9 (« porte sur la sécurité »). Arbitrage de floSa : la sécurité est une **pratique qui traverse les modèles**, pas un sous-sujet de l'IA générative. [[AI security]] est la page chapeau.
- Le défaut structurel est qu'**un LLM ne distingue pas l'instruction de la donnée**. Tout ce qui entre dans son contexte — document récupéré, page web, sortie d'outil, e-mail — est candidat à être suivi comme un ordre : c'est [[Prompt injection]], et il n'existe pas de correctif, seulement des atténuations.
- **Deux attaques que le vocabulaire courant confond.** L'injection détourne l'application en passant par sa **donnée** ; le [[Jailbreaking and defenses|jailbreak]] contourne l'**alignement** du modèle en passant par la conversation. La première vise votre système, le second vise le modèle du fournisseur — et les défenses ne sont pas les mêmes.
- **Deux familles de défenses, complémentaires et non substituables.** [[Guardrails]] filtre ce qui entre et ce qui sort ; [[Sandboxing de code généré]] part du principe que le code produit est non fiable par construction, et l'isole. Filtrer ne remplace pas isoler : un filtre se contourne, une microVM se compromet sans atteindre l'hôte.
- **Ce qui tient quand le modèle se trompe est ce que le runtime applique.** Une règle dans le prompt a la fiabilité d'un modèle probabiliste ; une règle appliquée par le noyau, un proxy ou le code de l'outil ne dépend pas de lui. [[Garde-fous hors modèle]] sépare quatre mécanismes que « garde-fous » confond (isolation, autorisation, approbation, hooks) et dit ce que chacun laisse à découvert ; [[Isolation par politique déclarative]] décrit l'isolation qui s'écrit en fichier ; [[Excessive agency et lethal trifecta]] dit ce qu'aucune couche ne corrige, trop de pouvoir ou trois capacités réunies dans le même agent.
- **Une troisième pratique, qui ne défend rien : éprouver.** Un scanner d'attaques ([[garak]], le volet red-teaming de [[promptfoo]]) rejoue les attaques connues contre le système et dit lesquelles passent. Il mesure, il ne protège pas, et un score élevé ne prouve que la résistance aux attaques d'hier. À côté, la **donnée personnelle** est un risque de nature différente : elle se traite avant l'appel au modèle ([[Presidio]], [[Données personnelles et anonymisation pour LLM]]), pas à la sortie.
- Le principe qui tient quand le reste échoue est le **moindre pouvoir** : ne pas donner à un agent une action irréversible. Ce que le filtre laisse passer, l'agent ne pourra pas faire — cf. [[Human-in-the-loop]] pour la validation des actions à fort enjeu.

## Choisir

- Comprendre l'ensemble des risques avant de choisir une défense → [[AI security]].
- L'application suit des instructions venues d'un document ou d'une page → [[Prompt injection]].
- Le modèle produit ce qu'il devrait refuser → [[Jailbreaking and defenses]].
- Filtrer les entrées et valider les sorties → [[Guardrails]] ; valider une sortie structurée contre un schéma, dans le code → [[Guardrails AI]] (projet dont la maintenance est incertaine depuis son rachat, voir sa fiche).
- Appliquer une politique déclarative autour du modèle (sujets, refus, rails d'entrée et de sortie) → [[NeMo Guardrails]] ; héberger un classifieur de sûreté (un modèle, sans fiche ici) et le brancher dans ce framework → [[Comparatif - Garde-fous pour LLM]].
- Masquer les noms, courriels et numéros avant d'appeler un modèle → [[Presidio]], et la notion [[Données personnelles et anonymisation pour LLM]] pour ce que le masquage ne garantit pas.
- Éprouver un assistant contre les attaques connues avant de le livrer → [[garak]], ou [[promptfoo]] si le red-teaming doit vivre dans la suite d'évaluation.
- L'agent exécute du code qu'il a écrit → [[Sandboxing de code généré]].
- Savoir ce qu'un agent peut faire et ce qui l'en empêche vraiment, hors de son prompt → [[Garde-fous hors modèle]] ; auditer son pouvoir (fonctions, permissions, autonomie, ou données privées avec contenu non fiable et canal sortant) → [[Excessive agency et lethal trifecta]].
- Confiner un agent par une politique déclarative (fichiers, appels système, réseau, identifiants) → [[Isolation par politique déclarative]] : [[OpenShell]] pour un runtime à gateway et à politiques inspectant méthode et chemin, [[sandbox-runtime]] pour confiner un processus local, [[bubblewrap]] pour la brique Linux sous-jacente quand on compose soi-même ses arguments, [[gVisor]] pour durcir des conteneurs déjà en place (noyau en espace utilisateur) ; les comparer aux microVM → [[Comparatif - Isolation d'exécution d'un agent]].
- Brancher des serveurs MCP ou des skills de tiers à un agent → [[Chaîne d'approvisionnement des serveurs MCP et des skills]] ; contrôler un serveur avant de le brancher → [[Cisco MCP Scanner]] ; contrôler un skill avant de l'installer → [[SkillSpector]].
- Cadrer les risques d'un projet d'agent avec un vocabulaire que d'autres reconnaissent (Top 10 agentique d'OWASP, matrice MITRE ATLAS) → [[Référentiels de risques (OWASP, MITRE ATLAS)]].
- Inspecter une cible de l'extérieur, sans modèle en jeu → [[Sécurité]], au niveau du domaine.

<!-- AUTO:START -->
### Notions
- [[AI security]] — domaines : ai-eng
- [[Chaîne d'approvisionnement des serveurs MCP et des skills]] — domaines : ai-eng, infra-ops
- [[Données personnelles et anonymisation pour LLM]] — domaines : ai-eng, infra-ops
- [[Excessive agency et lethal trifecta]] — domaines : ai-eng, infra-ops
- [[Garde-fous hors modèle]] — domaines : ai-eng, infra-ops
- [[Guardrails]] — domaines : ai-eng
- [[Isolation par politique déclarative]] — domaines : ai-eng, infra-ops
- [[Jailbreaking and defenses]] — domaines : ai-eng
- [[Prompt injection]] — domaines : ai-eng
- [[Référentiels de risques (OWASP, MITRE ATLAS)]] — domaines : ai-eng, infra-ops
- [[Sandboxing de code généré]] — domaines : ai-eng

### Briques
- [[bubblewrap]] — Outil en ligne de commande Linux (`bwrap`, LGPL) qui lance un programme dans un espace isolé construit à la volée — racine vide dont on monte seulement ce qu'on autorise, espaces de noms séparés, sans root ; brique commune de Flatpak et de sandbox-runtime, mais pas une politique : la protection dépend entièrement des arguments qu'on lui passe.
- [[Cisco MCP Scanner]] — Scanner de sécurité pour serveurs MCP de Cisco (Apache-2.0) — analyse les outils, prompts et ressources d'un serveur MCP, ou son code source, avec trois moteurs combinables : règles YARA locales, analyse par un LLM au choix (via LiteLLM) et, en option, l'API cloud de Cisco AI Defense ; en ligne de commande ou en serveur REST, avec un mode hors ligne pour la CI.
- [[garak]] — Scanner de vulnérabilités de LLM par sondes (Apache-2.0, NVIDIA) — une quarantaine de familles de sondes (injection de prompt, jailbreaks, encodages, fuites, génération de code malveillant) lancées contre un modèle local ou distant, avec détecteurs, rapports JSONL et HTML ; la plupart des détecteurs tournent en local, les attaques multi-tours demandent un modèle juge.
- [[Guardrails AI]] — Bibliothèque Python de validateurs d'entrée et de sortie pour LLM (Apache-2.0) — un `Guard` auquel on branche des validateurs (formats, données personnelles, toxicité, règles métier), plus la génération de données structurées à partir d'un modèle (Pydantic) ; les validateurs sont de simples paquets PyPI depuis la fermeture du Hub le 2026-08-25, et le dépôt n'a plus reçu de fusion sur sa branche principale depuis le 2026-08-26, après le rachat de l'éditeur par Harvey.
- [[gVisor]] — Noyau applicatif de Google, écrit en Go et exécuté en espace utilisateur (Apache-2.0) — intercepte les appels système d'un conteneur à la place du noyau de l'hôte, via le runtime OCI `runsc` branché sur Docker, containerd ou Kubernetes ; une isolation plus forte qu'un conteneur ordinaire sans machine virtuelle, avec prise en charge des GPU NVIDIA (CUDA) par proxy.
- [[NeMo Guardrails]] — Framework de garde-fous programmables de NVIDIA (Apache-2.0) — cinq types de rails autour d'un LLM (entrée, dialogue, récupération, exécution, sortie) décrits en YAML et en Colang, avec des rails prêts à l'emploi (sûreté du contenu, jailbreak, thème, PII) ; chaque contrôle sémantique rappelle un LLM, d'où une latence ajoutée.
- [[OpenShell]] — Runtime de bac à sable pour agents d'IA de NVIDIA (Apache-2.0) — une politique déclarative en YAML appliquée hors de l'agent : Landlock et seccomp pour les fichiers et les appels système, un proxy qui filtre le réseau par hôte, programme, méthode et chemin et ajoute les identifiants à la place de l'agent ; jeune (0.1.4 le 2026-10-13), à passer en mode enforce.
- [[Presidio]] — Détection et anonymisation de données personnelles dans du texte, des images et des tables (MIT, projet communautaire Data Privacy Stack, ex-Microsoft) — reconnaisseurs par regex et NER (spaCy, Transformers, Stanza), opérateurs de masquage dont un chiffrement réversible, tout en local ; mais anglais seul par défaut et aucun reconnaisseur propre à la France.
- [[sandbox-runtime]] — Outil en ligne de commande et bibliothèque de bac à sable léger d'Anthropic (Apache-2.0, préversion bêta) — restrictions de fichiers et de réseau au niveau du système d'exploitation, sans conteneur : Seatbelt sur macOS, bubblewrap sur Linux, proxy HTTP et SOCKS5 à liste de domaines ; Windows en alpha.
- [[SkillSpector]] — Scanner de skills d'agent de NVIDIA (Apache-2.0, Python) — avant installation, cherche injections de prompt, exfiltration, code dangereux et risques de chaîne d'approvisionnement, par analyse statique puis, en option, par un LLM, avec un score de 0 à 100 et des rapports JSON ou SARIF.

### Comparatifs
- [[Comparatif - Garde-fous pour LLM]]
<!-- AUTO:END -->
