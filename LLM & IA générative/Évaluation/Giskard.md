---
role: brique
nom: Giskard
alias: [giskard, giskard-oss, Giskard Checks, Giskard Scan]
pitch: "Bibliothèque Python de test d'agents et d'applications LLM (Apache-2.0, Giskard AI) — des scénarios à plusieurs tours vérifiés par règles ou par un modèle juge, un scan de vulnérabilités qui fabrique ses attaques depuis la description de l'agent, et un contrôle de qualité RAG depuis une base de connaissances ; v3 réécrite en 2026."
categorie: llm/eval
famille: paquet
domaines: [ai-eng]
licence_type: open-source
maturite: beta
langage: Python
alternatives: ["[[DeepEval]]", "[[promptfoo]]", "[[garak]]"]
complements: []
tags: [llm, llm-eval, testing, red-teaming, ai-security]
url_docs: https://docs.giskard.ai/oss/checks
url_repo: https://github.com/Giskard-AI/giskard-oss
---

# Giskard

<!-- AUTO:BANDEAU:START -->
> Bibliothèque Python de test d'agents et d'applications LLM (Apache-2.0, Giskard AI) — des scénarios à plusieurs tours vérifiés par règles ou par un modèle juge, un scan de vulnérabilités qui fabrique ses attaques depuis la description de l'agent, et un contrôle de qualité RAG depuis une base de connaissances ; v3 réécrite en 2026.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Librairie Python | open-source | en bibliothèque, rien à héberger | beta | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Bibliothèque de test pour systèmes qui répondent différemment à la même question. Un **scénario**
enchaîne des échanges avec la cible (n'importe quelle fonction Python : un modèle, un agent, une
chaîne complète) et des **contrôles** : texte, expression régulière, similarité, ou jugement par un
modèle ([[LLM-as-judge]]). `giskard-scan` ajoute deux passes automatiques : `vulnerability_scan`
invente des attaques à partir d'une description de l'agent, `quality_scan` tire des questions d'une
base de connaissances. La **v3 est une réécriture** : la v2 n'est plus activement maintenue.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Tester un agent sur des conversations de plusieurs tours, pas sur une réponse isolée | Modèles **tabulaires** : la détection automatique de biais et de robustesse n'existe que dans la v2, plus maintenue → [[Deepchecks]] |
| Obtenir un premier jeu d'attaques sans l'écrire, depuis une phrase décrivant l'agent | Python < 3.12 |
| Brancher une application quelconque : la cible est une simple fonction Python | Besoin d'une interface partagée ou d'un suivi dans le temps → [[Comparatif - Observabilité LLM]] |

## Mise en œuvre

- Installation — `uv add giskard` (contrôles) ; `giskard[scan]` pour les scans ; `giskard[openai]` ou autre fournisseur pour le juge
- Point d'entrée — `Scenario(...).interact(...).check(...)` ; `vulnerability_scan(target=…, description=…)`
- Prérequis — Python ≥ 3.12 ; un modèle juge et générateur, `openai/gpt-4o-mini` par défaut : le désigner explicitement pour rester en local. Statistiques d'usage envoyées à PostHog (UE), sans prompts ni réponses : `GISKARD_TELEMETRY_DISABLED=1` pour couper
- Exécution — en bibliothèque, dans un script, un carnet ou la CI
- Coût — gratuit, Apache-2.0 ; tokens du juge et du générateur ; le Hub de l'éditeur est un produit séparé

## Écosystème

### Alternatives

- [[DeepEval]] — Framework d'évaluation LLM « pytest pour les LLM » (Apache-2.0, Confident AI) — 50+ métriques prêtes à l'emploi (G-Eval, hallucination, RAG, agents, sécurité) en assertions de test exécutables en CI ; plateforme managée Confident AI en option. — plus de métriques prêtes à l'emploi, intégré à pytest.
- [[promptfoo]] — Outil open-source de test et d'éval de prompts/agents/RAG en CLI et CI (MIT, racheté par OpenAI en 2026) — configs YAML déclaratives, comparaison de modèles et red-teaming/scan de vulnérabilités ; utilisé par OpenAI et Anthropic. — même couple qualité et attaques, mais déclaratif en YAML.
- [[garak]] — Scanner de vulnérabilités de LLM par sondes (Apache-2.0, NVIDIA) — une quarantaine de familles de sondes (injection de prompt, jailbreaks, encodages, fuites, génération de code malveillant) lancées contre un modèle local ou distant, avec détecteurs, rapports JSONL et HTML ; la plupart des détecteurs tournent en local, les attaques multi-tours demandent un modèle juge. — un catalogue de sondes fixes plutôt que des attaques générées.

## Ressources

- Documentation — https://docs.giskard.ai/oss/checks
- Dépôt — https://github.com/Giskard-AI/giskard-oss — relevé le 2026-12-28 : `giskard` 3.0.1 (2026-10-02), `giskard-scan` 1.1.0 (2026-12-21), 6 034 étoiles ; dépôt renommé `giskard-oss`
- Article — annonce de la v3 : https://github.com/orgs/Giskard-AI/discussions/2250

## Voir aussi

- [[Agent evaluation]] — juger une trajectoire plutôt qu'une réponse
- [[AI security]] — ce que couvre son scan de vulnérabilités
- [[RAG eval]] — ce que mesure son contrôle de qualité
- [[Comparatif - Évaluation LLM]] — ce qui départage les outils du dossier
