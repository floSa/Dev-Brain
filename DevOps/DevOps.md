---
role: hub
nom: DevOps
alias: [devops, ci, cd]
pitch: Déployer et faire tourner ce qui a été fabriqué — packager en image, et l'exécuter à chaque commit.
domaines: [mlops, infra-ops]
tags: [container, ci-cd, deployment-strategy]
---

# DevOps

> Déployer et faire tourner ce qui a été fabriqué — packager en image, et l'exécuter à chaque commit.

## Ce qu'il faut comprendre

- La frontière avec [[Outils de développement]] est nette et vaut d'être tenue : **fabriquer** un logiciel (écrire, tester, linter) est là-bas ; le **déployer** est ici. C'est la distinction que porte la taxonomie entre `devtools/*` et `devops/*`.
- Le domaine se lit en deux gestes. **Ce qui tourne, et où** : une image reproductible, puis son exécution sur une machine ou sur un cluster — c'est le sous-domaine [[Conteneurs & orchestration]], de [[Docker]] à [[Kubernetes]]. **Quand ça tourne** : à chaque poussée, chaque tag, chaque nuit — [[GitHub Actions]] construit et teste, [[Argo CD]] déploie depuis Git sur un cluster — sous-domaine [[Forges & CI-CD]]. Sur site, la forge et la CI sont à héberger : [[GitLab CE]], [[Forgejo]], [[Jenkins]], [[Woodpecker CI]].
- Pour un projet data, l'image est ce qui rend un modèle transportable — la version de Python, celle de CUDA, les bibliothèques natives que `pip` ne gère pas. C'est aussi ce qui explique le poids des images ML, et pourquoi le multi-stage et le cache de couches y comptent plus qu'ailleurs.
- L'usage de [[Docker]] en **test** mérite d'être connu à part : [[testcontainers]] démarre une vraie base ou un vrai broker le temps d'un test, ce qui supprime une catégorie entière de mocks.
- **Décrire l'infrastructure en code** est le troisième geste : [[Ansible]] configure des machines qui existent (sans agent, idempotent, sans état) et [[OpenTofu]] crée l'infrastructure et suit son état ; les deux se complètent, ils ne se remplacent pas. Les machines virtuelles elles-mêmes viennent d'un hyperviseur : [[Proxmox VE]], sur site, que ces deux outils savent piloter. Les images qu'on construit se rangent dans un registre interne, [[Harbor]] ou [[Zot]], dans le sous-domaine [[Conteneurs & orchestration]]. Les reverse proxies et le TLS sont dans [[Reverse proxies]] (domaine Web & API), parce qu'ils exposent une application avant de la déployer.

## Choisir

- Packager une application ou un modèle avec son environnement → [[Docker]] ; l'exécuter, de la machine unique au cluster → [[Conteneurs & orchestration]].
- Lancer les tests, construire l'image et publier à chaque commit → [[GitHub Actions]].
- Déployer sur un cluster Kubernetes depuis un dépôt Git, avec la trace de chaque changement → [[Argo CD]].
- Une forge Git et une CI internes, quand le code n'a pas le droit d'aller chez GitHub → [[Comparatif - CI-CD auto-hébergé]] : [[GitLab CE]] (tout-en-un, lourd, une partie payante), [[Forgejo]] (légère) avec [[Woodpecker CI]], ou [[Jenkins]] (le plus souple, le plus exposé). Les règles d'un pipeline sur site : [[Pipelines CI-CD on-prem — runners, secrets et artefacts]].
- Héberger ses propres images de conteneurs, en miroir ou en réseau fermé → [[Comparatif - Registres d'images]] : [[Harbor]] (complet, plus lourd) ou [[Zot]] (léger, un binaire).
- Configurer des serveurs en SSH, sans agent, et pouvoir rejouer la configuration chez chaque client → [[Ansible]] ; créer des machines, des réseaux ou des ressources de cluster avec un plan avant chaque changement, sous une licence libre → [[OpenTofu]] (Terraform est sous BUSL depuis 2023, sa situation est dans la fiche). Les notions de base, idempotence, état, dérive, serveur immuable : [[Infrastructure as code — configuration, provisionnement et idempotence]].
- Découper un serveur en machines virtuelles et en conteneurs système, avec instantanés et cluster → [[Proxmox VE]] ; inutile si une seule machine ne fait tourner que des conteneurs, [[Docker Compose]] suffit.
- Protéger ses données d'une panne, d'une erreur ou d'un rançongiciel → [[Sauvegarde 3-2-1]].
- Des dépendances jetables pendant un test → [[testcontainers]], au-dessus de Docker.

<!-- AUTO:START -->
### Sous-domaines
- [[Conteneurs & orchestration]] · [[Forges & CI-CD]]

### Notions
- [[Infrastructure as code — configuration, provisionnement et idempotence]] — domaines : infra-ops, mlops
- [[Sauvegarde 3-2-1]] — domaines : infra-ops

### Briques
- [[Ansible]] — Gestion de configuration sans agent (ansible-core en GPL-3.0-or-later, Python, Red Hat/IBM) : des playbooks YAML exécutés depuis un nœud de contrôle par SSH sur des machines qui n'ont besoin que de Python — idempotent module par module, sans état ni détection de dérive ; l'offre payante est Ansible Automation Platform, pas l'outil.
- [[OpenTofu]] — Provisionnement d'infrastructure déclaratif avec un état (MPL-2.0, Go, fork de Terraform 1.5 sous la Linux Foundation, CNCF sandbox) : des fichiers HCL, un plan avant chaque changement, des fournisseurs pour VMware, Proxmox, libvirt, Kubernetes ; chiffrement d'état natif, miroir de fournisseurs pour le réseau fermé — Terraform, lui, est sous BUSL depuis 2023.
- [[Proxmox VE]] — Hyperviseur libre prêt à installer (AGPL-3.0, sur base Debian) : machines virtuelles KVM et conteneurs LXC pilotés depuis le navigateur, avec instantanés, sauvegardes, cluster, haute disponibilité, ZFS et Ceph intégrés — l'abonnement, facultatif, paie le dépôt de paquets stable et le support ; de trop pour une seule petite machine où Docker suffit.
<!-- AUTO:END -->
