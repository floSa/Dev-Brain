---
role: brique
nom: Proxmox VE
alias: [proxmox, pve, proxmox virtual environment]
pitch: "Hyperviseur libre prêt à installer (AGPL-3.0, sur base Debian) : machines virtuelles KVM et conteneurs LXC pilotés depuis le navigateur, avec instantanés, sauvegardes, cluster, haute disponibilité, ZFS et Ceph intégrés — l'abonnement, facultatif, paie le dépôt de paquets stable et le support ; de trop pour une seule petite machine où Docker suffit."
categorie: devops/infrastructure
famille: plateforme
domaines: [infra-ops]
licence_type: open-source
hosted: [self]
maturite: production
langage: Perl, Rust, JavaScript
scaling: distributed
alternatives: []
complements: ["[[OpenTofu]]", "[[Ansible]]", "[[Ceph]]"]
tags: [self-hosted]
url_docs: https://pve.proxmox.com/pve-docs/
url_repo: https://git.proxmox.com/
---

# Proxmox VE

<!-- AUTO:BANDEAU:START -->
> Hyperviseur libre prêt à installer (AGPL-3.0, sur base Debian) : machines virtuelles KVM et conteneurs LXC pilotés depuis le navigateur, avec instantanés, sauvegardes, cluster, haute disponibilité, ZFS et Ceph intégrés — l'abonnement, facultatif, paie le dépôt de paquets stable et le support ; de trop pour une seule petite machine où Docker suffit.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Plateforme Perl, Rust, JavaScript | open-source | self-hébergé · distribué | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Un **hyperviseur** découpe une machine physique en plusieurs machines isolées. Proxmox VE est un système complet, bâti sur Debian, qu'on installe à la place du système d'exploitation. Il fait tourner deux sortes d'invités : des **machines virtuelles** (KVM et QEMU), qui ont leur propre noyau et acceptent Linux comme Windows, et des **conteneurs système** (LXC), plus légers mais limités à Linux, car ils partagent le noyau de l'hôte. Tout se règle dans une page web, en ligne de commande ou par une API REST. Plusieurs serveurs forment un **cluster** géré comme un seul ; une machine virtuelle passe alors d'un serveur à l'autre sans s'arrêter, un conteneur redémarre au passage. Version stable relevée le 2026-12-27 : **9.3**, sortie le 2026-11-25, sur Debian 13.8. La branche 8 n'est plus maintenue depuis août 2026.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Faire cohabiter plusieurs systèmes sur un serveur : Linux, Windows, une machine de test jetable | Une seule petite machine qui ne sert qu'à des conteneurs : une Debian avec [[Docker Compose]] suffit, sans couche de plus |
| Revenir en arrière avant une mise à jour risquée : instantané, puis restauration | Lancer Docker directement sur l'hôte Proxmox : la documentation le déconseille et recommande une machine virtuelle |
| Quitter VMware avec un outil libre, sur site, sans fonction réservée aux payeurs | Orchestrer des applications en conteneurs sur un parc : c'est le rôle de [[Kubernetes]], qui peut tourner dans ces machines virtuelles |
| Regrouper calcul et stockage sur les mêmes serveurs, avec ZFS ou [[Ceph]] | Redémarrage automatique après panne avec un ou deux serveurs : il en faut trois, et un stockage partagé |
| Un serveur x86 64 bits avec Intel VT ou AMD-V | Un Raspberry Pi : la version ARM, officielle depuis août 2026, vise des serveurs à démarrage UEFI |

## Mise en œuvre

- Installation — image ISO à graver sur une clé USB (**elle efface les disques choisis**), ou paquets ajoutés à une Debian 13 existante
- Point d'entrée — interface web sur le port 8006 ; commandes `qm` (machines virtuelles) et `pct` (conteneurs) ; API REST
- Prérequis — pour un essai : processeur 64 bits avec virtualisation, 1 Go de RAM, un disque, une carte réseau. Conseillé : 2 Go pour le système, plus la mémoire des invités, plus environ 1 Go par To stocké avec ZFS ou Ceph ; SSD protégés contre les coupures ; pas de carte RAID matérielle sous ZFS ou Ceph
- Prérequis — instantanés : ils dépendent du stockage. ZFS, LVM-thin et Ceph RBD les gèrent ; un simple dossier demande le format qcow2
- Prérequis — cluster : trois serveurs pour garder la majorité des voix, ou deux et un arbitre externe (QDevice), sur un réseau à moins de 5 ms ; Ceph demande aussi trois serveurs
- Exécution — sauvegardes à chaud intégrées, complètes à chaque fois. **Proxmox Backup Server** (AGPL-3.0, de préférence sur une autre machine) y ajoute l'incrémental, la déduplication, le chiffrement et la vérification. Un instantané reste sur le même disque : ce n'est pas une sauvegarde, voir [[Sauvegarde 3-2-1]]
- Exécution — images OCI (le format de Docker) utilisables comme conteneurs LXC, encore en aperçu technique
- Coût — gratuit. Sans abonnement, désactiver le dépôt `pve-enterprise`, actif par défaut, et ajouter `pve-no-subscription` : mêmes logiciels, mais paquets moins testés, que l'éditeur déconseille en production. Abonnement facultatif, par processeur physique et par an, hors taxes (relevé le 2026-12-27) : 120 € sans support, puis 370, 550 et 1 100 € selon le support

## Écosystème

### Alternatives

- Aucune alternative déclarée, les concurrents n'ont pas de fiche. État relevé le 2026-12-27 :
- **XCP-ng** (libre, hyperviseur Xen, administré par Xen Orchestra) — le concurrent libre le plus proche ; version 8.3 LTS maintenue jusqu'au 2028-11-30, 9.0 en alpha depuis le 2026-12-18.
- **Incus** (Apache-2.0, fork communautaire de LXD) — conteneurs et machines virtuelles, en ligne de commande et par API, sur une distribution Linux existante ; 7.0 LTS maintenue jusqu'en juin 2031.
- **libvirt avec KVM** (LGPL) — la brique de base sur n'importe quel Linux, sans interface web ni cluster intégrés ; assez pour deux ou trois machines virtuelles sur un poste.
- **VMware ESXi** (fermé) — la version 8 garde une édition gratuite bridée : 8 processeurs virtuels par machine, ni vCenter ni API de sauvegarde. La version 9 n'existe que sur abonnement.
- **Hyper-V** (fermé) — inclus dans Windows Server et Windows 11 Pro ; l'édition gratuite autonome s'arrête à Hyper-V Server 2019, maintenue jusqu'au 2029-01-09.

### Compléments

- [[OpenTofu]] — Provisionnement d'infrastructure déclaratif avec un état (MPL-2.0, Go, fork de Terraform 1.5 sous la Linux Foundation, CNCF sandbox) : des fichiers HCL, un plan avant chaque changement, des fournisseurs pour VMware, Proxmox, libvirt, Kubernetes ; chiffrement d'état natif, miroir de fournisseurs pour le réseau fermé — Terraform, lui, est sous BUSL depuis 2023. — crée les machines virtuelles et les conteneurs par l'API ; le fournisseur `bpg/proxmox` (v0.127.0 du 2026-12-19) est communautaire et encore en 0.x.
- [[Ansible]] — Gestion de configuration sans agent (ansible-core en GPL-3.0-or-later, Python, Red Hat/IBM) : des playbooks YAML exécutés depuis un nœud de contrôle par SSH sur des machines qui n'ont besoin que de Python — idempotent module par module, sans état ni détection de dérive ; l'offre payante est Ansible Automation Platform, pas l'outil. — la collection `community.proxmox`, livrée dans le paquet `ansible` 14, pilote l'hyperviseur ; les playbooks ordinaires configurent ensuite les invités.
- [[Ceph]] — Plateforme de stockage distribué unifiée (objet, bloc, fichier) : l'API S3 via RADOS Gateway sur un cluster massivement scalable et auto-réparant, au prix d'une exploitation lourde. — installé et surveillé depuis l'interface de Proxmox, il donne un stockage partagé sans baie dédiée, à partir de trois serveurs.

## Ressources

- Documentation — https://pve.proxmox.com/pve-docs/pve-admin-guide.html
- Documentation — notes de version : https://pve.proxmox.com/wiki/Roadmap
- Documentation — dépôts de paquets : https://pve.proxmox.com/wiki/Package_Repositories
- Documentation — durée de maintenance : https://pve.proxmox.com/wiki/FAQ
- Documentation — abonnements : https://www.proxmox.com/en/products/proxmox-virtual-environment/pricing
- Documentation — Proxmox Backup Server : https://pbs.proxmox.com/docs/introduction.html
- Dépôt — https://git.proxmox.com/
- Documentation — versions de XCP-ng : https://docs.xcp-ng.org/releases
- Documentation — versions d'Incus : https://linuxcontainers.org/incus/news/
- Documentation — Hyper-V : https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/overview
- Documentation — fin de maintenance de Hyper-V Server 2019 : https://learn.microsoft.com/en-us/lifecycle/end-of-support/end-of-support-2029
- Article — ESXi gratuit, état en décembre 2026 : https://virtualizationreview.com/articles/2026/12/22/vmware-brought-back-free-esxi-then-left-version-9-behind.aspx

## Voir aussi

- [[DevOps]] — le hub du domaine
- [[Infrastructure as code — configuration, provisionnement et idempotence]] — la notion : décrire en fichiers les machines que l'hyperviseur héberge
