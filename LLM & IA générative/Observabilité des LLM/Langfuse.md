---
role: brique
nom: Langfuse
alias: [langfuse]
pitch: "Plateforme open-core d'ingénierie LLM (cœur MIT + dossiers ee/) — traçage, gestion de prompts, évals (LLM-as-judge) et datasets dans un workflow unifié ; auto-hébergeable ou Langfuse Cloud, intègre OpenTelemetry."
categorie: llm/observabilite
famille: plateforme
licence_type: open-core
hosted: [self, managed]
maturite: production
langage: TypeScript
scaling: distributed
alternatives: ["[[LangSmith]]", "[[Phoenix Arize]]", "[[Helicone]]", "[[Opik]]", "[[MLflow]]"]
complements: ["[[Keycloak]]", "[[Authentik]]"]
tags: [llm, llm-observability, tracing, llm-eval]
url_docs: https://langfuse.com/docs
url_repo: https://github.com/langfuse/langfuse
---

# Langfuse

<!-- AUTO:BANDEAU:START -->
> Plateforme open-core d'ingénierie LLM (cœur MIT + dossiers ee/) — traçage, gestion de prompts, évals (LLM-as-judge) et datasets dans un workflow unifié ; auto-hébergeable ou Langfuse Cloud, intègre OpenTelemetry.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Plateforme TypeScript | open-core | self-hébergé ou managé · distribué | production | à jour · 2026-12-22 |
<!-- AUTO:BANDEAU:END -->

## Définition

Plateforme d'ingénierie LLM qui réunit quatre piliers dans un workflow unique : le **traçage**
(chaque appel de modèle et d'outil en spans imbriqués, avec latence, coût et tokens), la
**gestion de prompts** versionnés et mis en cache, les **évaluations** (LLM-as-judge,
évaluateurs code, annotation humaine) et les **jeux de questions** (*datasets*). Un jeu de
questions, versionné et alimenté à la main, par CSV ou depuis des traces réelles, se rejoue en
**expérience** : depuis l'interface pour comparer prompts et modèles, depuis le SDK pour tester
l'application entière. Deux expériences se comparent cas par cas (note, coût, latence). L'ingestion passe par
OpenTelemetry, par les SDK OpenAI, par [[LangChain]] ou par [[LiteLLM]], ce qui la rend
utilisable sur une stack hétérogène. Elle sait rejouer sur ses traces des évals écrites avec
[[Ragas]] ou [[DeepEval]]. Éditeur YC W23, racheté par ClickHouse en 2026.

**Essayé** (4.105.0, banc local, décembre 2026) : six conteneurs, environ 2,2 Go de mémoire au
repos. Expériences, correcteur en code, juge local lancé par le serveur, files de relecture et
seuil bloquant ont tourné ; 240 verdicts connus sur 240 retrouvés. Le juge s'accorde sur 59
réponses sur 60 avec la bonne réponse, 51 sans elle, en laissant alors passer 7 erreurs sur 14.
Les résultats de [[promptfoo]], [[DeepEval]] et [[EvalScope]] y entrent par un script. Trafic
réel et action GitHub non essayés.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Observer une app LLM en production : traces de bout en bout, coûts, latence, débogage des chaînes et des agents | Besoin d'une éval offline en CI seulement, sans plateforme à héberger → [[Ragas]], [[DeepEval]] |
| Centraliser prompts versionnés, évals et datasets au même endroit que les traces | Open-core : la fonction visée peut vivre dans les dossiers `ee/` sous licence commerciale, et non dans le cœur MIT |
| Choisir entre plusieurs modèles ou versions sur le **même** jeu de questions, voir les cas qui régressent, et bloquer la livraison en CI (`RegressionError`, action GitHub fournie) | Mesurer combien d'utilisateurs un serveur tient : ce n'est pas un outil de charge → [[Comparatif - Dimensionnement et charge LLM]] |
| Garder la souveraineté des données en auto-hébergeant, sans renoncer à un cloud managé | Le self-host de production n'est pas trivial : ClickHouse, Postgres, Redis et un stockage objet S3 à opérer |
| Stack hétérogène : ingestion OpenTelemetry et intégrations multiples (OpenAI, LangChain, LiteLLM) | Un essai d'une heure entre deux consignes : trop lourd → [[promptfoo]] |
| Relire à plusieurs, et changer une consigne en service sans toucher au programme | Données sensibles sans licence payante : effacement automatique, masquage côté serveur et journal d'audit manquent |

## Mise en œuvre

- Installation — Docker Compose en développement ; Helm sur Kubernetes ou Terraform AWS/Azure/GCP en production, multi-région possible
- Point d'entrée — SDK Python et JS, ingestion OpenTelemetry, intégrations OpenAI, LangChain, LiteLLM
- Prérequis — ClickHouse, Postgres, Redis ou Valkey et un stockage objet compatible S3, même en Docker Compose (une seule machine, sans haute disponibilité) ; expériences en CI : Langfuse v4 ; le volume de traces commande le stockage, échantillonnage et rétention à régler
- Exécution — self-hébergé ou Langfuse Cloud managé, architecture distribuée
- Coût — cœur MIT gratuit, jeux de questions et expériences compris ; une clé payante ouvre les fonctions des dossiers `ee/` : rôles par projet, durée de conservation, journaux d'audit, masquage côté serveur, SCIM. L'authentification unique, elle, se configure sans que la documentation demande de clé. Une passerelle avec budgets existe aussi en auto-hébergement (v4.75 et plus) ; Langfuse Cloud a un free-tier généreux

## Écosystème

### Alternatives

- [[LangSmith]] — Plateforme propriétaire d'observabilité et d'éval LLM de LangChain — traçage, dashboards, évaluations et déploiement d'agents, framework-agnostique au-delà de LangChain ; cloud managé, self-host réservé à l'offre entreprise.
- [[Phoenix Arize]] — Plateforme source-available d'observabilité et d'éval LLM d'Arize (Elastic License 2.0) — traçage bâti sur OpenTelemetry/OpenInference, évals par LLM, datasets et expérimentations ; auto-hébergeable (un conteneur) ou cloud, version gratuite de la plateforme Arize AX.
- [[Helicone]] — Plateforme open-source d'observabilité LLM en mode proxy / AI gateway (Apache-2.0) — trace requêtes, coûts, latence et tokens en une ligne, avec cache et rate-limiting ; self-host ou cloud. Rachetée par Mintlify (mars 2026), en maintenance mode.
- [[Opik]] — Plateforme d'observabilité et d'évaluation d'applications LLM (Apache-2.0, Comet) — traces d'agents, jeux de questions, comparaison d'expériences, juges, registre de prompts et optimisation automatique, serveur compris ; auto-hébergée sans gestion des utilisateurs, celle-ci restant au cloud et à l'offre entreprise. — tout le code sous Apache-2.0, mais sans gestion des utilisateurs en auto-hébergement.
- [[MLflow]] — Plateforme open-source de cycle de vie ML et LLM (Apache-2.0, Linux Foundation) — suivi d'expériences, registre de modèles et déploiement ; pour les applications LLM, traces, registre de prompts, juges, jeux de questions et passerelle avec budgets ; agnostique au framework et au cloud. — plus simple à héberger, et couvre aussi l'apprentissage classique.

### Compléments

- [[Keycloak]] — Fournisseur d'identité complet : OIDC, OAuth 2.0 et SAML 2.0, fédération LDAP et Active Directory, courtage vers d'autres fournisseurs, MFA (TOTP, WebAuthn, passkeys) et plusieurs realms (Apache-2.0, Java sur Quarkus, CNCF incubating) — aucune fonction gardée en édition payante, mais une JVM et une base SQL à exploiter. — variables `AUTH_KEYCLOAK_*` dédiées à l'authentification unique en auto-hébergement.
- [[Authentik]] — Fournisseur d'identité à flux configurables : OIDC, SAML, LDAP, SCIM, RADIUS et proxy avec forward auth pour Traefik, Caddy et Nginx, sur PostgreSQL seul (MIT, Python, Authentik Security) — audit renforcé, PAM, mTLS et synchronisation Entra ou Google sont réservés à l'édition Enterprise, 5 $ par utilisateur et par mois. — variables `AUTH_AUTHENTIK_*` dédiées à l'authentification unique en auto-hébergement.

## Ressources

- Documentation — https://langfuse.com/docs
- Dépôt — https://github.com/langfuse/langfuse — relevé le 2026-12-28 : v4.106.0 (2026-12-27), 39 137 étoiles, fichiers `LICENSE` et `ee/LICENSE` lus
- Documentation — comparer des expériences : https://langfuse.com/docs/evaluation/experiments/compare-experiments
- Documentation — ce que débloque la clé payante : https://langfuse.com/self-hosting/license-key

## Voir aussi

- [[LLM observability]] — la notion du dossier
- [[Choisir le plus petit modèle qui suffit]] — l'étape « suivi » de la démarche
- [[LLM-as-judge]] — le mécanisme de ses évals en ligne
- [[Comparatif - Observabilité LLM]] — ce qui départage les plateformes du dossier
- [[RAG agentique]] — tracer chaque étape d'une trajectoire de recherche pour comprendre un échec

## Retours

- 2026-12-28 — bilan d'une comparaison différent du score réel, « SUMMARY » ne portant que sur la page affichée (50 questions au plus) : lire la note globale de l'expérience. (banc local, décembre 2026)
- 2026-12-28 — des centaines d'appels au juge après un import, une règle sans filtre notant aussi les expériences : filtrer la règle sur l'environnement. (banc local, décembre 2026)
- 2026-12-28 — juge accepté par l'API mais aucune note (« BLOCKED » à l'écran) : créer la connexion au modèle avant le juge, sinon supprimer le juge et le recréer. (banc local, décembre 2026)
- 2026-12-28 — `ReadTimeout` à la création d'un juge local, le modèle n'étant pas encore chargé : le charger avant, et `LANGFUSE_TIMEOUT=90`. (banc local, décembre 2026)
