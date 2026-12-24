---
role: brique
nom: Jaeger
alias: [jaeger, jaegertracing, jaegertracing/jaeger]
pitch: "Plateforme de traçage distribué open-source (Apache-2.0, Go), projet gradué de la CNCF — Jaeger v2 est une distribution du Collector OpenTelemetry avec son interface web ; reçoit OTLP, Jaeger et Zipkin, stocke dans OpenSearch, Elasticsearch ou Cassandra."
categorie: observability/supervision
famille: plateforme
licence_type: open-source
hosted: [self]
maturite: production
langage: Go
scaling: distributed
alternatives: ["[[Tempo]]"]
complements: ["[[OpenTelemetry]]"]
tags: [observability, tracing, self-hosted]
url_docs: https://www.jaegertracing.io/docs/latest/
url_repo: https://github.com/jaegertracing/jaeger
---

# Jaeger

<!-- AUTO:BANDEAU:START -->
> Plateforme de traçage distribué open-source (Apache-2.0, Go), projet gradué de la CNCF — Jaeger v2 est une distribution du Collector OpenTelemetry avec son interface web ; reçoit OTLP, Jaeger et Zipkin, stocke dans OpenSearch, Elasticsearch ou Cassandra.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Plateforme Go | open-source | self-hébergé · distribué | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Plateforme de traçage distribué née chez Uber, donnée à la CNCF et projet gradué depuis
octobre 2019. Elle reçoit les *spans* des applications, les stocke et les affiche dans sa propre
interface web. Jaeger **v2** est bâti sur le Collector [[OpenTelemetry]] : un seul binaire, que la
configuration YAML place dans un rôle — `collector` (réception et écriture), `query` (API et
interface), `ingester` (lecture depuis Kafka), ou `all-in-one` (collecte et requête dans le même
processus). Les traces arrivent en OTLP, au format Jaeger ou Zipkin, ou par Kafka. Jaeger ne
traite que les traces : ni métriques ni logs à stocker.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Voir des traces tout de suite, avec une interface dédiée, sans monter [[Grafana]] | Métriques et logs dans le même outil : Jaeger ne stocke que des traces |
| OpenSearch, Elasticsearch ou Cassandra déjà exploités : ce sont les stockages distribués principaux | Seul un stockage objet est disponible, sans base à opérer → [[Tempo]] |
| Applications déjà instrumentées en OpenTelemetry, ou encore en Zipkin | Compter sur le stockage en mémoire en production : les traces sont perdues au redémarrage |
| Licence permissive exigée (Apache-2.0) | Tout sur un nœud avec Badger et de gros volumes : Badger se limite à une instance, sans montée horizontale |

## Mise en œuvre

- Installation — binaire unique ou image `jaegertracing/jaeger`
- Point d'entrée — essai : `docker run -p 16686:16686 -p 4317:4317 -p 4318:4318 jaegertracing/jaeger:latest`, interface sur le port 16686, OTLP sur 4317 (gRPC) et 4318 (HTTP)
- Prérequis — en production, un fichier de configuration (`--config`) et un stockage persistant ; l'équipe recommande OpenSearch plutôt que Cassandra à grande échelle ; ClickHouse est pris en charge à titre expérimental
- Exécution — auto-hébergé ; écriture directe vers le stockage, ou Kafka en tampon pour ne pas perdre de données lors d'un pic
- Coût — gratuit, Apache-2.0 ; le coût est celui du stockage à exploiter

## Écosystème

### Alternatives

- [[Tempo]] — Backend de traces distribuées open-source (AGPL-3.0, Go) de Grafana Labs — stockage sur object store sans index, accepte OTLP, Jaeger et Zipkin, requêté en TraceQL depuis Grafana ; mode monolithique ou microservices, Grafana Cloud Traces pour le managé.

### Compléments

- [[OpenTelemetry]] — Cadre d'observabilité open-source (Apache-2.0, CNCF) neutre vis-à-vis des fournisseurs — spécification, protocole OTLP, SDK, instrumentation automatique et Collector qui reçoit, traite et exporte traces, métriques et logs ; n'est pas un backend. — l'instrumentation qui produit les traces, et le Collector sur lequel Jaeger v2 est bâti.

## Ressources

- Documentation — https://www.jaegertracing.io/docs/latest/
- Dépôt — https://github.com/jaegertracing/jaeger
- Documentation — https://www.jaegertracing.io/docs/latest/architecture/
- Documentation — https://www.jaegertracing.io/docs/latest/storage/

## Voir aussi

- [[Observabilité]] — le hub du domaine
- [[Métriques, logs et traces]] — la notion : ce que la trace apporte que la métrique et le log ne disent pas
- [[Journalisation structurée et traçabilité]] — corrélation des logs avec les traces
