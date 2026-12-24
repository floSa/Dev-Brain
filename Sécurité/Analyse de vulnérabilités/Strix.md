---
role: brique
nom: Strix
alias: [strix, strix-agent, usestrix/strix]
pitch: "Outil de test d'intrusion par agents LLM (Apache-2.0, Python) — attaque une application depuis son code, son URL ou son contrat d'API, dans un bac à sable Docker, et valide les failles trouvées par une preuve d'exploitation, avec un modèle au choix, dont un modèle local."
categorie: security/analyse
famille: cli
domaines: [ai-eng, infra-ops]
licence_type: open-source
maturite: beta
langage: Python
alternatives: []
complements: ["[[Semgrep]]"]
tags: [sast, agents, multi-agent]
url_docs: https://docs.strix.ai
url_repo: https://github.com/usestrix/strix
---

# Strix

<!-- AUTO:BANDEAU:START -->
> Outil de test d'intrusion par agents LLM (Apache-2.0, Python) — attaque une application depuis son code, son URL ou son contrat d'API, dans un bac à sable Docker, et valide les failles trouvées par une preuve d'exploitation, avec un modèle au choix, dont un modèle local.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI Python | open-source | en ligne de commande, rien à héberger | beta | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Des agents se partagent la reconnaissance, l'exploitation et la validation, avec un proxy d'interception HTTP (Caido), un navigateur, un terminal et un environnement Python. À la différence d'un scanner statique, Strix **exécute** l'application et cherche à prouver chaque faille par un essai d'attaque. La cible est un dossier de code, un dépôt, une URL ou un fichier OpenAPI. En mode sans interface (`-n`), le code de sortie vaut 2 quand une faille est trouvée, 1 en cas d'erreur. Version 1.8.1 du 2026-12-11, licence Apache-2.0 ; l'éditeur vend à côté une plateforme Cloud et une offre Enterprise.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Tester une application **à soi** avant livraison, preuve d'exploitation à l'appui | La cible ne vous appartient pas et aucune autorisation écrite n'existe : c'est illégal dans la plupart des pays |
| Des failles de logique ou de contrôle d'accès que les motifs statiques voient mal | Viser la production : les attaques sont réelles |
| Un contrôle sur les pull requests en CI | Pas de Docker sur la machine |
| Un site isolé : modèle local désigné par `LLM_API_BASE` | Un résultat reproductible et à coût fixe : des agents LLM varient d'une exécution à l'autre |

## Mise en œuvre

- Installation — `uv tool install strix-agent` (ou le script `strix.ai/install`)
- Point d'entrée — `strix --target <dossier, dépôt ou URL>` ; `strix view` pour le tableau de bord local
- Prérequis — Docker en marche ; un modèle (`STRIX_LLM`, `LLM_API_KEY`)
- Exécution — En local ; télémétrie active par défaut (`STRIX_TELEMETRY=0` pour la couper)
- Coût — Gratuit ; les appels au modèle peuvent peser, `--max-budget` les borne

## Écosystème

### Compléments

- [[Semgrep]] — Analyse statique de code par motifs, en édition communautaire (moteur LGPL-2.1, Semgrep Inc.) : règles YAML, plus de 30 langages dont Python, sorties SARIF et JSON, utilisable hors ligne avec des règles locales — mais sans analyse entre fichiers ni entre fonctions, et avec des règles du registre sous une licence d'usage interne qui interdit de les redistribuer. — l'analyse statique lit tout le code à coût nul ; Strix vérifie à l'exécution ce qui s'exploite.

## Ressources

- Documentation — https://docs.strix.ai
- Dépôt — https://github.com/usestrix/strix

## Voir aussi

- [[Analyse de vulnérabilités]] — le hub du dossier
- [[Comparatif - Scanners de sécurité]] — ce qui départage les briques du dossier
- [[Test d'intrusion]] — la notion : étapes, autorisation écrite, ce qu'apportent les agents IA
