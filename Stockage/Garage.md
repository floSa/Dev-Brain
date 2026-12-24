---
role: brique
nom: Garage
alias: [garage]
pitch: "Stockage objet S3-compatible léger en Rust conçu pour l'auto-hébergement géo-distribué sur matériel hétérogène : résilient, sans coordination lourde (CRDT), sous AGPLv3."
categorie: storage/objet
famille: plateforme
licence_type: open-source
hosted: [self]
maturite: production
langage: Rust
scaling: distributed
alternatives: ["[[RustFS]]", "[[MinIO]]", "[[Silo]]", "[[SeaweedFS]]", "[[Ceph]]", "[[Versity GW]]", "[[S3Proxy]]", "[[AWS S3]]", "[[Cloudflare R2]]"]
complements: []
tags: [object-storage, s3-compatible]
url_docs: https://garagehq.deuxfleurs.fr/documentation/
url_repo: https://git.deuxfleurs.fr/Deuxfleurs/garage
---

# Garage

<!-- AUTO:BANDEAU:START -->
> Stockage objet S3-compatible léger en Rust conçu pour l'auto-hébergement géo-distribué sur matériel hétérogène : résilient, sans coordination lourde (CRDT), sous AGPLv3.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Plateforme Rust | open-source | self-hébergé · distribué | production | aucun amont fiché |
<!-- AUTO:BANDEAU:END -->

## Définition

Stockage objet **S3-compatible** écrit en **Rust** par le collectif **Deuxfleurs**, conçu pour
l'auto-hébergement **géo-distribué** à petite et moyenne échelle. Sa particularité est
l'hypothèse de départ : des nœuds répartis sur plusieurs sites physiques, sur du matériel
**hétérogène** aux capacités disque inégales, reliés par un réseau ordinaire — et le cluster
doit rester disponible quand des serveurs tombent. Pour tenir cela, il renonce au consensus
lourd type Raft sur les données et s'appuie sur des **CRDT**, dans la lignée de Dynamo. La
garantie visée est la **lecture après écriture**, obtenue par des quorums (2 réplicas sur 3) et
non par un consensus ; aucune transaction entre plusieurs clés. Le résultat est un binaire léger,
simple à exploiter, pensé pour tourner hors datacenter. En production chez Deuxfleurs depuis 2020.

*Constat du 2026-10-30 :* version **v2.5.0**, publiée le 2026-10-24 (release du dépôt principal),
précédée de v2.4.1 le 2026-09-08, de v2.4.0 le 2026-09-06 et de v2.3.0 le 2026-04-16 ; la dernière
release de la branche 1.x est la v1.3.1 du 2026-01-24. Le dépôt principal est sur
`git.deuxfleurs.fr` ; le miroir GitHub `deuxfleurs-org/garage` compte environ **4,8 k étoiles**
(le dépôt principal en affiche 179). Licence **AGPL-3.0**,
lue dans le fichier `LICENSE` du dépôt principal. **Console web** : aucune n'est intégrée au
binaire. Une interface officielle, `garage-webadmin` (AGPL-3.0, v0.2.0 du 2026-10-25), est en phase
de test d'après son README et doit être embarquée dans le binaire de Garage ; en attendant,
`garage-webui`, d'un tiers (MIT, environ 1,2 k étoiles, dernier push le 2025-09-23). Côté S3, la
page officielle de compatibilité, relue le 2026-10-30, liste les **manques** : pas de versioning (`GetBucketVersioning` répond « non
activé »), **pas d'Object Lock**, donc pas de WORM, pas de politiques de bucket ni d'ACL (Garage
a son propre modèle de droits par clé et par bucket), pas de tagging, de notifications ni de
réplication S3, et un cycle de vie réduit à l'expiration et à l'abandon des multiparts. Il n'y a
**pas d'erasure coding**, par choix de conception : la réplication (facteur 3 par défaut, une
copie par zone) est le seul mécanisme. La cible annoncée est l'auto-hébergement géo-distribué à
petite échelle ; la section « à grande échelle » de sa page de benchmarks est restée vide.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Auto-héberger du S3 réparti sur **plusieurs sites**, avec réplication géographique | Très haute performance ou très gros volumes mono-site : la cible annoncée est la petite et moyenne échelle → [[MinIO]], [[SeaweedFS]] |
| Matériel modeste et hétérogène, faible empreinte RAM/CPU, tolérance aux pannes de nœud | Besoin de bloc ou de fichier en plus de l'objet → [[Ceph]] |
| Backend S3 de services auto-hébergés : sauvegardes, médias, sites statiques | Aucune envie d'opérer l'infra → managé [[AWS S3]] ou [[Cloudflare R2]] |
| | L'**AGPLv3** est un copyleft réseau : à valider avant toute intégration dans un produit fermé |
| | Aucune transaction entre clés ; lecture après écriture par quorum, sans consensus — à éprouver sur ses charges de métadonnées |
| | Compatibilité S3 sur un **sous-ensemble** de l'API — vérifier les fonctions réellement utilisées |

## Mise en œuvre

- Installation — un binaire Rust unique, ou une image de conteneur
- Point d'entrée — l'API S3 ; configuration par fichier TOML et commande `garage`
- Prérequis — plusieurs nœuds pour que la réplication ait un sens ; peu de RAM et de CPU par nœud
- Exécution — self-hébergé, distribué, explicitement pensé pour tourner **hors datacenter** ; scaling horizontal par ajout de nœuds, facteur de réplication configurable (souvent x3) entre zones
- Coût — gratuit, AGPLv3 ; le coût est le matériel, et la contrainte est la licence

## Écosystème

### Alternatives

- [[RustFS]] — Stockage objet S3-compatible en Rust sous Apache 2.0, qui vise la succession de MinIO : versioning, Object Lock, réplication et mode distribué au catalogue, mais en version stable depuis le 2026-09-16 seulement et avec des failles IAM encore publiées chaque mois.
- [[MinIO]] — Stockage objet S3-compatible auto-hébergé en Go, sous AGPLv3 : dépôt communautaire archivé et déclaré non maintenu par l'éditeur (2026-04-25), dernière release en octobre 2025 ; la suite est AIStor (propriétaire) ou un fork communautaire.
- [[Silo]] — Fork communautaire de MinIO publié par Pigsty sous AGPL-3.0, avec console web, binaires, paquets et images Docker (`pgsty/silo`, ex-`pgsty/minio`, renommé le 2026-08-06) : un pont de migration pour une installation MinIO existante, mais un seul mainteneur (94 % des commits sur six mois), donc pas un choix pour une nouvelle installation.
- [[SeaweedFS]] — Stockage objet S3-compatible distribué en Go (inspiré de Haystack) optimisé pour des milliards de petits fichiers en accès O(1), sous licence permissive Apache 2.0.
- [[Ceph]] — Plateforme de stockage distribué unifiée (objet, bloc, fichier) : l'API S3 via RADOS Gateway sur un cluster massivement scalable et auto-réparant, au prix d'une exploitation lourde.
- [[Versity GW]] — Passerelle S3 en Go sous Apache 2.0 qui expose un système de fichiers POSIX, ScoutFS ou Azure Blob comme un serveur S3, ou relaie vers un autre serveur S3 : sans état, sans stockage propre, avec une WebGUI optionnelle et un mode S3 sur RDMA — une passerelle, pas un moteur. — passerelle : elle se pose devant un stockage existant, elle n'en fournit pas.
- [[S3Proxy]] — Passerelle S3 en Java sous Apache 2.0 qui traduit l'API S3 vers Azure, Google Cloud, OpenStack Swift, SFTP, un autre S3 ou un dossier local, et sert aussi à tester sans AWS : sans stockage propre ni console, avec un seul mainteneur (99 % des commits sur six mois) — une passerelle, pas un moteur. — passerelle : elle se pose devant un stockage existant, elle n'en fournit pas.
- [[AWS S3]] — Stockage objet de référence d'AWS : durabilité 11 neuf, scaling quasi illimité et écosystème intégré, mais egress facturé et dépendance au cloud AWS.
- [[Cloudflare R2]] — Stockage objet managé S3-compatible sans frais d'egress : sortie de données gratuite et intégration native avec Cloudflare Workers.

## Ressources

- Documentation — https://garagehq.deuxfleurs.fr/documentation/
- Dépôt — https://git.deuxfleurs.fr/Deuxfleurs/garage

## Voir aussi

- [[Stockage]] — le hub du domaine
- [[Stockage objet et API S3]] — la notion : ce que l'API S3 fixe, ce qu'elle laisse à chaque implémentation, et comment choisir un backend on-prem
- [[Comparatif - Stockage objet]] — ce qui départage les briques du dossier
- [[Sauvegarde 3-2-1]] — quand le bucket sert de destination à une copie : combien de copies, et où
