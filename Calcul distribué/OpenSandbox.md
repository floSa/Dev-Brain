---
role: brique
nom: OpenSandbox
alias: [opensandbox, opensandbox-group/OpenSandbox, alibaba/OpenSandbox]
pitch: "Plateforme de bacs à sable pour agents d'IA (Apache-2.0, projet de l'Agentic AI Foundation) — une API unique pour créer des environnements isolés qui exécutent code, commandes, fichiers, navigateurs ou bureaux, sous Docker en local puis Kubernetes, avec runtimes à machine virtuelle, filtrage du réseau sortant et coffre d'identifiants."
categorie: compute/a-la-demande
famille: plateforme
domaines: [ai-eng, infra-ops]
licence_type: open-source
hosted: [self]
maturite: production
langage: "Go, Python"
scaling: distributed
alternatives: ["[[E2B]]"]
complements: []
tags: [sandbox, ai-security, agents, container, self-hosted]
url_docs: https://open-sandbox.ai
url_repo: https://github.com/opensandbox-group/OpenSandbox
---

# OpenSandbox

<!-- AUTO:BANDEAU:START -->
> Plateforme de bacs à sable pour agents d'IA (Apache-2.0, projet de l'Agentic AI Foundation) — une API unique pour créer des environnements isolés qui exécutent code, commandes, fichiers, navigateurs ou bureaux, sous Docker en local puis Kubernetes, avec runtimes à machine virtuelle, filtrage du réseau sortant et coffre d'identifiants.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Plateforme Go, Python | open-source | self-hébergé · distribué | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Un serveur gère le cycle de vie des bacs à sable (créer, mettre en pause, détruire) sur un moteur Docker, Kubernetes ou *Fast Sandbox* (microVM Firecracker sur Kubernetes) ; un démon `execd` dans le bac à sable exécute commandes et fichiers. L'isolation va du conteneur ordinaire aux runtimes à machine virtuelle (Kata, PeerPods). Le réseau sortant se règle par bac à sable, et le *Credential Vault* injecte les identifiants en sortie sans les montrer au code. SDK Python, Java et Kotlin, TypeScript, C# et Go, commande `osb`, serveur MCP. Version 1.3.1 du 2026-12-14.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Exécuter du code d'agent **sur sa propre infrastructure**, d'un poste à un cluster Kubernetes | Le conteneur par défaut ne suffit pas face à du code hostile : configurer un runtime à machine virtuelle |
| Des agents de code, navigateurs ou bureaux complets à héberger dans un bac à sable | Une seule commande locale à confiner → [[sandbox-runtime]] |
| Filtrer le réseau sortant et garder les secrets hors du bac à sable | Exposer le serveur sans clé d'API (`server.api_key` est vide dans l'exemple) |
| Des clients dans plusieurs langages, ou en MCP | Il faut des preuves de signature des images : les releases actuelles ont un manque suivi par le projet (issue 2463) |

## Mise en œuvre

- Installation — `uvx opensandbox-server@1.3.1 init-config ~/.sandbox.toml --example docker` puis `uvx opensandbox-server@1.3.1` ; client `uv add opensandbox`
- Point d'entrée — API du serveur, SDK, commande `osb` (`opensandbox-cli`), `opensandbox-mcp`
- Prérequis — Docker en local ; Python 3.10 ou plus ; Kubernetes pour passer à l'échelle
- Exécution — Auto-hébergé, sur une machine ou un cluster
- Coût — Gratuit ; le coût est celui de l'infrastructure

## Écosystème

### Alternatives

- [[E2B]] — Bacs à sable pour code généré par IA (Apache-2.0) — microVM Firecracker démarrant en moins de 200 ms, pilotée par SDK Python et TypeScript ; cloud managé ou infrastructure auto-hébergée déployée par Terraform. — les deux s'auto-hébergent ; OpenSandbox démarre sur un simple Docker, E2B se déploie par Terraform.

## Ressources

- Documentation — https://open-sandbox.ai
- Dépôt — https://github.com/opensandbox-group/OpenSandbox

## Voir aussi

- [[Sandboxing de code généré]] — la notion : conteneur, noyau émulé, microVM
- [[Calcul distribué]] — le hub du domaine
- [[Comparatif - Isolation d'exécution d'un agent]] — ce qui le départage des autres mises en œuvre
