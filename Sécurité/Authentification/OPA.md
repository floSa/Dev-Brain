---
role: brique
nom: OPA
alias: [Open Policy Agent, opa, Rego, open-policy-agent/opa]
pitch: "Moteur de politiques généraliste, projet CNCF gradué (Apache-2.0, Go) — les règles s'écrivent en Rego, un langage déclaratif, hors du code des services ; un service ou un agent interroge OPA avec des données JSON et reçoit une décision (autoriser, refuser, ou une valeur structurée), en serveur local, en bibliothèque Go ou en ligne de commande, pour des API, Kubernetes, la CI ou les appels d'outils d'un agent."
categorie: security/auth
famille: plateforme
licence_type: open-source
maturite: production
langage: Go
hosted: [self]
scaling: single-node
alternatives: []
complements: []
tags: [authorization, policy-as-code, ai-security]
url_docs: https://www.openpolicyagent.org/docs
url_repo: https://github.com/open-policy-agent/opa
---

# OPA

<!-- AUTO:BANDEAU:START -->
> Moteur de politiques généraliste, projet CNCF gradué (Apache-2.0, Go) — les règles s'écrivent en Rego, un langage déclaratif, hors du code des services ; un service ou un agent interroge OPA avec des données JSON et reçoit une décision (autoriser, refuser, ou une valeur structurée), en serveur local, en bibliothèque Go ou en ligne de commande, pour des API, Kubernetes, la CI ou les appels d'outils d'un agent.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Plateforme Go | open-source | self-hébergé · mono-nœud | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Moteur qui **décide à la place du programme**. Le service ne contient plus de règles d'accès écrites en dur : quand il doit trancher (« cet utilisateur peut-il appeler cette opération sur cette ressource ? »), il envoie à OPA une requête avec des données structurées (JSON) et reçoit une décision. Les règles vivent à part, dans des fichiers écrits en **Rego**, un langage déclaratif dédié, versionnés et testables comme du code. La réponse n'est pas limitée à oui ou non : elle peut être n'importe quelle donnée structurée, par exemple la liste des raisons d'un refus.

C'est la question **« qu'a-t-il le droit de faire »**, que les fournisseurs d'identité de ce dossier ne traitent pas : [[Keycloak]], [[Authentik]] et [[Authelia]] disent *qui* appelle, OPA décide ce qui est permis. Le fournisseur et le moteur se combinent : le jeton prouve l'identité, OPA lit ses revendications pour décider.

Usage utile à un agent : la documentation d'OPA décrit l'**approbation des appels d'outils**. Le harnais de l'agent est le point d'application ; avant d'exécuter un appel d'outil proposé par le modèle, il l'envoie à OPA, qui renvoie l'ensemble des raisons de refus (vide : on exécute). Les règles écrivent quels outils sont permis et avec quels paramètres. C'est l'un des mécanismes de [[Garde-fous hors modèle]] : la règle est appliquée hors du modèle, qu'il se trompe ou non.

**Relevé le 2026-12-20.** Licence Apache-2.0, lue dans le fichier `LICENSE` ; projet gradué de la CNCF (README) ; version v1.23.3 du 2026-12-16 ; dépôt créé en 2015, environ 12 600 étoiles. Le README annonce aussi une liste d'adopteurs en production et renvoie vers une page de support commercial.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Les règles d'autorisation s'éparpillent dans plusieurs services (API, Kubernetes, CI, passerelles) et doivent être **écrites une fois, versionnées, testées** | Une seule application, des droits simples (rôles fixes) : un contrôle dans le code coûte moins qu'un moteur et un langage de plus |
| Les décisions doivent être **auditables** : la politique est un fichier relu en revue de code, pas une condition perdue dans le code | Il faut **vérifier un jeton ou gérer des utilisateurs** : c'est le rôle de [[PyJWT]] ou d'un fournisseur d'identité, OPA ne les remplace pas |
| Un **agent** appelle des outils et ses appels doivent être filtrés (outils permis, paramètres sûrs) hors du modèle | Personne dans l'équipe ne veut apprendre Rego : le langage est le prix d'entrée, il ne ressemble pas à un langage de programmation courant |
| Le même moteur doit servir Kubernetes (via Gatekeeper), la CI et les API | Un filtrage de **contenu** de prompt ou de réponse : c'est le travail de [[NeMo Guardrails]], pas d'un moteur de droits |

## Mise en œuvre

- Installation — binaire des publications GitHub ou image Docker `openpolicyagent/opa` (README)
- Point d'entrée — `opa run` (interpréteur interactif), `opa eval` (une requête), `opa test` (tests des règles), `opa build` (paquet de politiques, un *bundle*), `opa run --server` (serveur d'API REST) ; en Go, un SDK
- Prérequis — aucun pour le binaire ; le langage Rego à apprendre ; un point d'application dans le service (OPA décide, il n'applique rien lui-même)
- Exécution — serveur local ou sidecar à côté du service, bibliothèque Go, ou ligne de commande dans la CI ; les politiques se distribuent en *bundles* récupérés par HTTP
- Coût — gratuit ; un support commercial existe (page de support du projet)

## Limites à connaître

- **OPA décide, il n'applique pas.** Une décision non appliquée par le service ne protège de rien : le harnais d'un agent ou le service doit refuser quand OPA refuse, et refuser aussi quand OPA ne répond pas.
- **Une règle trop large passe.** La qualité tient à la politique écrite : la tester (`opa test`) avec des cas de refus, pas seulement des cas permis.
- **Un langage de plus.** Rego est déclaratif ; l'écriture de règles complexes demande de l'entraînement.
- **Il ne vérifie pas l'identité** : l'entrée de la décision doit venir d'une source de confiance (jeton déjà vérifié), sinon la règle juge un texte forgé.

## Écosystème

### Alternatives

- *Aucune alternative n'a de fiche. D'autres moteurs de politiques existent (Cedar d'AWS, OpenFGA pour les droits par relations) : non évalués ici.*

### Compléments

- *Aucun complément déclaré dans les briques existantes. Dans ce dossier, un fournisseur d'identité ([[Keycloak]], [[Authentik]], [[Authelia]]) prouve l'identité et OPA décide des droits ; pour borner un agent, [[sandbox-runtime]] et [[OpenShell]] appliquent une politique sur les fichiers et le réseau.*

## Ressources

- Documentation — https://www.openpolicyagent.org/docs
- Dépôt — https://github.com/open-policy-agent/opa
- Appels d'outils d'agent — https://www.openpolicyagent.org/docs/agent-tool-calling

## Voir aussi

- [[Garde-fous hors modèle]] — l'autorisation parmi les mécanismes qui s'appliquent hors du modèle
- [[Excessive agency et lethal trifecta]] — limiter fonctions, permissions et autonomie d'un agent
- [[OAuth2 et OpenID Connect]] — les jetons dont OPA lit les revendications
- [[Authentification]] — le hub du dossier
