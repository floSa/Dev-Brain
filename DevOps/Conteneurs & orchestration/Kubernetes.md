---
role: brique
nom: Kubernetes
alias: [k8s, kube, kubernetes]
pitch: "Orchestrateur de conteneurs de référence (Apache-2.0, Go, CNCF) — déploie, replace, met à l'échelle et met à jour des applications sur un parc de machines ; réseau, stockage et ingress restent à choisir et à exploiter."
categorie: devops/conteneur
famille: plateforme
licence_type: open-source
hosted: [self, managed]
maturite: production
langage: Go
scaling: distributed
alternatives: ["[[k3s]]", "[[Docker Compose]]"]
complements: ["[[Helm]]", "[[Argo CD]]", "[[KServe]]", "[[Seldon Core]]", "[[Ray Serve]]", "[[BentoML]]", "[[Traefik]]", "[[Nginx]]", "[[HAProxy]]", "[[Keycloak]]", "[[OpenBao]]", "[[SOPS]]", "[[Trivy]]", "[[Redpanda]]", "[[NATS]]", "[[RabbitMQ]]", "[[OpenMetadata]]", "[[DataHub]]", "[[Label Studio]]", "[[CVAT]]", "[[lakeFS]]", "[[Kubeflow]]", "[[EMQX]]", "[[GitLab CE]]", "[[Jenkins]]", "[[Woodpecker CI]]", "[[Ansible]]", "[[OpenTofu]]", "[[Harbor]]", "[[Zot]]"]
tags: [container, kubernetes, self-hosted]
url_docs: https://kubernetes.io/docs/
url_repo: https://github.com/kubernetes/kubernetes
---

# Kubernetes

<!-- AUTO:BANDEAU:START -->
> Orchestrateur de conteneurs de référence (Apache-2.0, Go, CNCF) — déploie, replace, met à l'échelle et met à jour des applications sur un parc de machines ; réseau, stockage et ingress restent à choisir et à exploiter.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Plateforme Go | open-source | self-hébergé ou managé · distribué | production | à jour · 2026-12-16 |
<!-- AUTO:BANDEAU:END -->

## Définition

Orchestrateur de conteneurs : on déclare l'état voulu d'une application — combien de copies,
quelle image, quelles ressources — et un **plan de contrôle** s'emploie à le maintenir sur un
parc de machines. Il se compose d'un serveur d'API (`kube-apiserver`), d'une base clé-valeur
(`etcd`), d'un ordonnanceur (`kube-scheduler`) et de contrôleurs ; chaque nœud porte un
`kubelet` et un moteur de conteneurs. La doc officielle liste ce qu'il apporte : découverte de
services et équilibrage de charge, déploiements et retours arrière progressifs, placement
automatique, auto-réparation, gestion des secrets et de la configuration, mise à l'échelle
horizontale. Elle dit aussi ce qu'il n'est **pas** : ni middleware, ni base de données, ni CI/CD,
et il n'impose ni journalisation, ni supervision, ni alerte. Relevé le 2026-09-30 : version
**1.37** (2026-08-26, patch 1.37.1 en septembre), environ 128 100 étoiles, Apache-2.0 ; projet
CNCF diplômé (graduated) le 2018-03-06.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Plusieurs équipes ou plusieurs dizaines de services à déployer, avec des règles d'accès (RBAC), des quotas et des espaces de noms séparés | Personne pour opérer un plan de contrôle : mises à jour mineures obligatoires environ une fois par an, sauvegardes d'etcd, certificats |
| Un service qui doit survivre à la panne d'une machine : replacement automatique, déploiement sans coupure, retour arrière | Une pile qui tient sur une seule machine : le coût d'exploitation dépasse ce que le cluster apporte |
| Une mise à l'échelle selon la charge : `HorizontalPodAutoscaler`, GPU alloués dynamiquement (DRA, disponible depuis la 1.34) | Un besoin de réseau, de stockage persistant, d'ingress et d'équilibreur de charge « clés en main » : rien de cela n'est fourni, tout se choisit (Calico, Cilium, MetalLB, une classe de stockage CSI) |
| Déployer des outils qui n'existent que pour Kubernetes : opérateurs, serving de modèles comme [[KServe]], GitOps avec [[Argo CD]] | Une équipe qui n'a pas de temps pour la courbe d'apprentissage : la CNCF cite la formation (36 %) et la sécurité (36 %) parmi les défis |

## Mise en œuvre

- Installation — `kubeadm`, `kops` ou `kubespray` en on-prem ; distributions prêtes à l'emploi : [[k3s]], RKE2 (Apache-2.0), Talos Linux (MPL-2.0), MicroK8s (Apache-2.0), OKD (Apache-2.0) ; ou service managé chez un fournisseur cloud
- Point d'entrée — `kubectl` et des manifestes YAML ; [[Helm]] pour les paquets ; [[Argo CD]] pour le pilotage par Git
- Prérequis — pour un plan de contrôle en haute disponibilité : au moins **3 nœuds** de contrôle (nombre impair, à cause du consensus Raft d'etcd), et un équilibreur de charge TCP devant `kube-apiserver` (port 6443). L'etcd peut vivre sur ces mêmes nœuds (« empilé ») ou sur trois machines de plus (externe). Un CNI, un ingress, une solution de stockage et, sans cloud, un équilibreur comme MetalLB sont à installer
- Exécution — trois versions par an, trois branches maintenues en parallèle ; environ **14 mois** de correctifs (12 mois, puis 2 mois de maintenance) ; la politique de compatibilité interdit de sauter une version mineure, donc une ou deux montées séquentielles par an. Fin de support : 1.34 le 2026-10-27, 1.37 le 2027-10-28
- Coût — gratuit sous Apache-2.0 ; le coût est le temps d'exploitation, pas la licence. Les éditions commerciales (OpenShift) et les offres managées sont hors périmètre de cette fiche

## Limites à connaître

- **L'ingress historique est en fin de vie.** Le projet Ingress NGINX a annoncé le 2025-11-11 l'arrêt de sa maintenance : effort au mieux jusqu'en mars 2026, puis plus aucune version ni correctif de sécurité, alors que la communauté le disait utilisé par environ la moitié des environnements. L'API `Ingress` est gelée ; **Gateway API** est la voie recommandée, avec l'outil Ingress2Gateway pour migrer. Un nouveau déploiement ne s'appuie plus sur Ingress NGINX.
- **Ce que disent les enquêtes, avec leur biais.** L'enquête annuelle de la CNCF (publiée le 2026-01-20, 628 répondants selon la presse) donne 82 % d'utilisation de Kubernetes en production, contre 66 % en 2023 — mais la base est celle des **utilisateurs de conteneurs**, pas de toutes les organisations. Défis cités : changements culturels côté équipes 47 %, formation 36 %, sécurité 36 %, complexité 34 %. La taille des organisations n'est pas ventilée sur la page lue.
- **Une critique venue de l'usage réel.** Gitpod, après six ans, a quitté Kubernetes pour ses environnements de développement (latence d'ordonnancement, volumes persistants lents, modèle de permissions inadapté) tout en écrivant que Kubernetes reste « un bon choix » pour des charges applicatives. Le retour vaut pour une charge atypique, pas comme verdict général.
- **Aucun seuil officiel d'équipe minimale.** La documentation de production demande de planifier disponibilité, quotas, sauvegardes et RBAC, et propose une offre managée quand l'auto-gestion n'est pas envisageable. Aucune taille d'équipe n'est écrite nulle part dans les pages lues.

## Écosystème

### Alternatives

- [[k3s]] — Distribution Kubernetes certifiée en un binaire de moins de 100 Mo (Apache-2.0, Go, SUSE) — Traefik, CoreDNS et stockage local livrés, SQLite ou etcd embarqué, air-gap pris en charge ; le chemin le plus court vers Kubernetes on-prem. — c'est Kubernetes, allégé : même API, moins de choix à faire.
- [[Docker Compose]] — Décrit une pile multi-conteneurs dans un fichier compose.yaml et la lance d'une commande (Apache-2.0, Go) — sur un seul hôte : ni multi-nœuds, ni autoscaling. — ce qui reste tant que tout tient sur une machine.

### Compléments

- [[Helm]] — Gestionnaire de paquets de Kubernetes : un chart décrit, versionne et installe un ensemble de ressources (Apache-2.0, Go, CNCF diplômé). — l'installation de l'écosystème, comme le prend chaque outil de cette liste
- [[Argo CD]] — Contrôleur GitOps pour Kubernetes : compare en continu un dépôt Git à l'état du cluster et le réconcilie (Apache-2.0, Go, CNCF diplômé). — le pilotage des déploiements par Git
- [[KServe]] — Plateforme d'inférence standard sur Kubernetes (CNCF) — déploiement déclaratif via la CRD InferenceService, autoscaling serverless jusqu'à zéro (Knative), multi-framework, prédictif et génératif. — nécessite un cluster
- [[Seldon Core]] — Plateforme de serving et d'orchestration d'inférence sur Kubernetes — graphes d'inférence multi-étapes, explicabilité et monitoring ; passée en licence source-available (BSL) depuis 2024. — nécessite un cluster ; licence à lire
- [[Ray Serve]] — Bibliothèque de serving scalable bâtie sur Ray : déploiements Python framework-agnostiques, composition multi-modèles (deployment graphs) et autoscaling, du prototype au cluster. — se déploie sur Kubernetes par KubeRay
- [[BentoML]] — Framework Python de packaging et de service de modèles — transforme n'importe quel modèle (ML, LLM, pipelines multi-modèles) en API d'inférence, du prototype au déploiement scalable (BentoCloud / Kubernetes). — l'image se déploie sur Kubernetes
- [[Traefik]] — Reverse proxy à configuration dynamique : il découvre ses routes dans les labels Docker, dans Kubernetes (Ingress, IngressRoute, Gateway API) ou dans des fichiers (MIT, Go, Traefik Labs) — ACME, tableau de bord et métriques intégrés ; OIDC, JWT, WAF et Let's Encrypt multi-instance sont réservés à l'offre commerciale Traefik Hub. — contrôleur Ingress ou Gateway API, avec une couche de compatibilité pour les annotations d'ingress-nginx.
- [[Nginx]] — Serveur web et reverse proxy de référence, configuré à la main dans nginx.conf (BSD-2-Clause, C, F5) — le plus déployé, HTTP/3 et ACME en module ; health checks actifs, API dynamique et JWT réservés à NGINX Plus, l'offre payante ; le contrôleur communautaire ingress-nginx pour Kubernetes est archivé depuis le 2026-03-24. — par les contrôleurs de F5 (Ingress Controller, Gateway Fabric) : ingress-nginx, lui, est archivé.
- [[HAProxy]] — Répartiteur de charge TCP et HTTP à haute performance, configuré dans un seul haproxy.cfg (GPL-2.0, C, HAProxy Technologies) — health checks actifs, stick-tables et rechargement sans coupure ; ne sert pas de fichiers statiques, ACME natif encore expérimental, WAF et synchronisation multi-nœuds réservés à l'édition Enterprise. — par le contrôleur d'ingress de HAProxy Technologies.
- [[Keycloak]] — Fournisseur d'identité complet : OIDC, OAuth 2.0 et SAML 2.0, fédération LDAP et Active Directory, courtage vers d'autres fournisseurs, MFA (TOTP, WebAuthn, passkeys) et plusieurs realms (Apache-2.0, Java sur Quarkus, CNCF incubating) — aucune fonction gardée en édition payante, mais une JVM et une base SQL à exploiter. — l'opérateur Keycloak s'y déploie ; l'API de Kubernetes accepte l'OIDC (`--oidc-issuer-url`) mais ne fournit pas de fournisseur d'identité.
- [[OpenBao]] — Serveur de secrets sous MPL-2.0, fork communautaire de HashiCorp Vault (LF Edge puis OpenSSF, Go) : coffre clé-valeur, secrets dynamiques de bases de données, PKI, Transit, scellement Shamir ou auto-unseal, Raft intégré — sans fonction gardée en payant, mais qui diverge volontairement de Vault et ne corrige que sa dernière version. — chart Helm, fournisseur CSI et méthode d'authentification Kubernetes ; External Secrets Operator y synchronise ses secrets.
- [[SOPS]] — Chiffre les valeurs d'un fichier YAML, JSON, ENV ou INI en laissant clés et structure lisibles (MPL-2.0, Go, CNCF Sandbox) — clés age, PGP, KMS cloud ou Transit de Vault ou OpenBao ; le fichier chiffré se versionne dans Git, mais sans serveur : ni audit, ni révocation, ni rotation automatique. — chiffre les manifestes Secret dans Git ; Flux les déchiffre dans le cluster, alors que les Secrets restent non chiffrés dans etcd par défaut.
- [[Trivy]] — Scanner tout-en-un d'Aqua Security (Apache-2.0, Go) : vulnérabilités, secrets, configurations IaC et licences d'une image, d'un dépôt, d'un système de fichiers ou d'un SBOM, avec génération CycloneDX et SPDX et une base miroitable hors ligne — mais sa release, ses actions GitHub et ses images Docker Hub ont été compromises du 2026-03-19 au 2026-03-23 (versions sûres publiées). — `trivy k8s` scanne un cluster et ses manifestes (fonction expérimentale) ; l'opérateur Trivy est un projet séparé.
- [[Redpanda]] — Broker compatible avec le protocole Kafka, en un seul binaire C++ sans JVM ni ZooKeeper ; dépôt public archivé en novembre 2026, versions suivantes sous licence propriétaire : gratuit jusqu'à 50 cœurs par organisation, interdit de l'offrir comme service de streaming ou de file, fonctions Enterprise (audit, RBAC, tiered storage, rééquilibrage continu) payantes. — opérateur et chart Helm officiels.
- [[NATS]] — Serveur de messagerie en un seul binaire Go : pub/sub et requête/réponse en mémoire (Core NATS), persistance avec rejeu, key-value et object store (JetStream), MQTT 3.1.1 natif ; serveur Apache-2.0 sous la CNCF. — chart Helm officiel `nats/nats` et NACK, qui pilote streams et consumers par CRD.
- [[RabbitMQ]] — Broker de messages à routage riche (exchanges, files, quorum queues Raft, streams en journal), AMQP 0-9-1 et 1.0 natifs, MQTT et STOMP par plugins ; MPL-2.0, copyright Broadcom, support communautaire limité à la dernière série. — Cluster Operator officiel, développé par l'équipe RabbitMQ (MPL-2.0).
- [[OpenMetadata]] — Catalogue de métadonnées open source : découverte, lignage table et colonne, glossaire, propriétaires, RBAC, tests de qualité et contrats de données sur plus de 130 connecteurs ; un serveur, une base SQL et un moteur de recherche à héberger (Apache-2.0, éditeur commercial Collate). — chart Helm, guide de déploiement sur site et orchestrateur d'ingestion natif (Jobs et CronJobs, GA depuis la 1.12).
- [[DataHub]] — Catalogue de métadonnées open source né chez LinkedIn : lignage table et colonne, glossaire, domaines, propriétaires, contrats de données et politiques d'accès, alimenté par recettes d'ingestion ou par événements ; Kafka, une base SQL et un moteur de recherche à héberger (Apache-2.0, offre commerciale DataHub Cloud). — deux charts Helm, `datahub-prerequisites` et `datahub`.
- [[Label Studio]] — Plateforme d'annotation web multimodale — images, texte, audio, vidéo, séries temporelles — configurée par un gabarit XML, avec pré-annotation par un backend ML ; l'édition Community est sous Apache-2.0, rôles, SSO SAML, métriques d'accord et boucle d'active learning automatique sont réservés aux éditions payantes. — chart Helm documenté (une réplique, 1 Gio et 1 CPU demandés par défaut).
- [[CVAT]] — Outil d'annotation pour la vision — images, vidéo, nuages de points 3D — avec boîtes, polygones, masques, squelettes, cuboïdes et suivi d'objets par interpolation, 27 formats d'export et pré-annotation par fonctions serverless (SAM, YOLOv7, Detectron2) ; MIT, mais SSO, contrôle qualité automatique, analytics et agents sont réservés à l'édition Enterprise. — chart Helm documenté, avec PostgreSQL, Redis, ClickHouse en option et Nuclio ; stockage RWX requis sur plusieurs nœuds.
- [[lakeFS]] — Versionnage d'un dépôt d'objets à la manière de Git — branches, commits, merges atomiques, retour en arrière, hooks — au-dessus d'un stockage S3-compatible, sans copier les données ; serveur Go avec PostgreSQL, sous licence BSL 1.1 depuis la v1.87.0 (usage interne non modifié), édition libre limitée à un utilisateur. — chart Helm documenté pour installer lakeFS sur site.
- [[Kubeflow]] — Boîte à outils ML open source sur Kubernetes (CNCF, gradué en 2026) — notebooks, pipelines sur Argo Workflows, entraînement distribué, optimisation d'hyperparamètres, registre et serving derrière un tableau de bord multi-utilisateurs ; se déploie composant par composant, l'installation complète est lourde à opérer. — la plateforme ML qui s'installe sur le cluster.
- [[EMQX]] — Broker MQTT 3.x et 5.0 en Erlang : cluster natif, règles et intégrations de données (Kafka, bases), authentification LDAP, JWT ou X.509, Prometheus natif ; BSL 1.1 depuis la 5.9 (source-available : un seul nœud gratuit en production, le cluster exige une licence commerciale). — Operator et chart Helm officiels pour déployer un cluster EMQX.
- [[GitLab CE]] — Forge Git complète en édition Community (cœur MIT, dossier ee/ propriétaire) : dépôts, revues, CI/CD, registre de conteneurs et de paquets — lourde à exploiter (PostgreSQL, Redis, Gitaly, 8 vCPU et 16 Go conseillés) ; approbations obligatoires et SAST avancé réservés aux éditions payantes. — l'exécuteur Kubernetes de ses runners, et la cible de son chart Helm.
- [[Jenkins]] — Serveur d'automatisation historique (MIT, Java) : pipelines en Jenkinsfile Groovy, agents permanents ou éphémères, plus de 2 000 plugins — mais chaque plugin est du code tiers à patcher, avec un avis de sécurité sur les plugins presque chaque mois. — le plugin Kubernetes y lance un pod éphémère par build.
- [[Woodpecker CI]] — CI légère pilotée par une forge (Apache-2.0, Go, fork de Drone 0.8) : chaque étape tourne dans un conteneur, environ 100 Mo de RAM pour le serveur, Forgejo, Gitea, GitLab, GitHub et Bitbucket comme forges — pas d'authentification propre, les comptes viennent de la forge. — un moteur d'exécution des étapes en pods.
- [[Ansible]] — Gestion de configuration sans agent (ansible-core en GPL-3.0-or-later, Python, Red Hat/IBM) : des playbooks YAML exécutés depuis un nœud de contrôle par SSH sur des machines qui n'ont besoin que de Python — idempotent module par module, sans état ni détection de dérive ; l'offre payante est Ansible Automation Platform, pas l'outil. — la collection `kubernetes.core` de son paquet applique des manifestes et des charts sur un cluster.
- [[OpenTofu]] — Provisionnement d'infrastructure déclaratif avec un état (MPL-2.0, Go, fork de Terraform 1.5 sous la Linux Foundation, CNCF sandbox) : des fichiers HCL, un plan avant chaque changement, des fournisseurs pour VMware, Proxmox, libvirt, Kubernetes ; chiffrement d'état natif, miroir de fournisseurs pour le réseau fermé — Terraform, lui, est sous BUSL depuis 2023. — les fournisseurs `hashicorp/kubernetes` et `hashicorp/helm` créent des ressources d'un cluster, mais l'état dérive vite si un outil GitOps agit aussi dessus.
- [[Harbor]] — Registre d'images OCI complet (Apache-2.0, Go, CNCF gradué) : projets avec droits et quotas, SSO LDAP et OIDC, réplication et proxy cache vers d'autres registres, scan Trivy, signatures Cosign et Notation — lourd à exploiter (PostgreSQL, un cache Redis ou Valkey, 4 Go de RAM au minimum, installateur hors ligne de 700 Mo). — le registre interne dont le cluster tire ses images, avec réplication et scan.
- [[Zot]] — Registre OCI léger en un seul binaire (Apache-2.0, Go, CNCF sandbox) : stockage sur disque ou S3 compatible, sans base de données externe, synchronisation et miroir à la demande, scan Trivy embarqué ; interface et recherche en extensions, contrôle d'accès par dépôt et non par projet. — un registre interne léger pour un cluster sur site.

## Ressources

- Documentation — https://kubernetes.io/docs/
- Dépôt — https://github.com/kubernetes/kubernetes
- Documentation — ce que Kubernetes est et n'est pas : https://kubernetes.io/docs/concepts/overview/
- Documentation — cycle de vie des versions : https://kubernetes.io/releases/
- Documentation — plan de contrôle en haute disponibilité avec kubeadm : https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/high-availability/
- Article — la retraite d'Ingress NGINX : https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/
- Article — l'enquête annuelle 2025 de la CNCF : https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/
- Article — Gitpod quitte Kubernetes : https://ona.com/stories/we-are-leaving-kubernetes

## Voir aussi

- [[Conteneurs & orchestration]] — le hub du sous-domaine
- [[Comparatif - Orchestration de conteneurs]] — ce qui départage les moteurs, la pile locale et les orchestrateurs du dossier
- [[Du Compose à Kubernetes — quand changer d'échelle]] — la notion : ce que Compose ne fait pas, ce que coûte un cluster, le critère de bascule et le GitOps
