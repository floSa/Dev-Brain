---
role: notion
nom: Couche sémantique
alias: [couche sémantique, semantic layer, couche de métriques, metrics layer, headless BI]
categorie: data/bi
domaines: [data-eng, data-sci, ai-eng]
tags: [bi, data-modeling, data-governance, text-to-sql]
---

# Couche sémantique

## Aperçu

- Une définition **unique et gouvernée** des métriques et des objets métier, posée au-dessus des tables, que tous les consommateurs interrogent : BI, applications, scripts, agents.
- Le problème visé : le même indicateur (« chiffre d'affaires », « client actif ») recalculé différemment dans chaque tableau de bord, chaque requête et chaque prompt. On écrit la règle une fois, la couche génère le SQL.

## Concepts clés

### Ce qu'on y déclare
- **Entités** : les clés qui relient les tables (primaire, unique, étrangère). La couche en déduit les jointures.
- **Dimensions** : les axes de découpe et de filtre (date, pays, catégorie).
- **Métriques** : agrégations simples (somme, compte distinct) ou composées : ratio, dérivée, cumul, conversion.
- Selon l'outil, les **droits d'accès** se déclarent au même endroit.

### Ce qu'elle fait à l'exécution
- Le consommateur demande « telle métrique, par tel axe », pas une requête SQL. La couche compile la demande dans le dialecte du moteur.
- Les jointures qui dupliquent des lignes avant agrégation (**fan-out**) faussent les totaux sans erreur visible. Un compilateur de métriques peut les interdire : MetricFlow refuse de joindre vers une clé étrangère.

### Où elle vit
- **Dans l'outil de BI** : la plus simple, mais les définitions ne servent qu'à lui.
- **Dans le projet de transformation** : MetricFlow (Apache-2.0) compile les métriques d'un projet [[dbt Core]] ; le service d'interrogation hébergé par dbt Labs est payant.
- **Serveur autonome** : Cube Core (hors brain) expose le modèle en SQL, REST et GraphQL. Son mode développement désactive l'authentification.
- **Dans un outil text-to-SQL** : le MDL de [[WrenAI]].

### Échange entre outils
- Chaque outil a son format. Apache Ossie (ex-Open Semantic Interchange, en incubation) vise une spécification YAML / JSON commune.

## En pratique

- Commencer par les quelques métriques contestées, pas par tout l'entrepôt.
- La couche ne répare pas un schéma mal formé : [[Modélisation dimensionnelle]] d'abord. MetricFlow limite les jointures à deux sauts.
- Pour un agent, elle remplace l'invention de SQL par le choix d'une métrique et d'axes. En dehors du modèle, il obtient une erreur au lieu d'un chiffre plausible et faux.
- Mesures publiées, à lire avec leurs bornes :
  - Sequeda, Allemang et Jacob (2023), schéma d'assurance, GPT-4 sans exemples : 16 % d'exactitude en SQL direct, 54 % via un graphe de connaissances. Il s'agit d'une couche sémantique sous forme d'ontologie, pas d'une couche de métriques.
  - dbt Labs (avril 2026), 11 questions du même jeu, après ajout de trois modèles : 98 à 100 % via la couche contre 84 à 90 % en text-to-SQL, selon le modèle de langage. Test mené par le vendeur, sur très peu de questions. Avant ce remodelage, les questions hors de portée de MetricFlow obtenaient 0 %.
- Piège : une couche contournée. Si la BI ou les analystes gardent leurs propres calculs, on a une définition de plus, pas une seule.

## Approches voisines & alternatives

- [[Ontologie]] — décrit le sens et les relations d'un domaine, avec raisonnement ; la couche sémantique décrit surtout comment calculer des métriques sur des tables.
- [[Text-to-SQL]] — interroge le schéma brut ou s'appuie sur cette couche.
- [[Modélisation dimensionnelle]] — range les tables en faits et dimensions ; la couche nomme les calculs par-dessus.
- [[Context engineering]] — ce qu'on fournit au modèle de langage, dont ces définitions.
- Outils : [[dbt Core]], [[WrenAI]], [[Metabase]], [[Apache Superset]].

## Pour aller plus loin

- MetricFlow : https://docs.getdbt.com/docs/build/about-metricflow
- Jointures et fan-out : https://docs.getdbt.com/docs/build/join-logic
- Cube Core : https://github.com/cube-js/cube
- Apache Ossie : https://github.com/apache/ossie
- Sequeda, Allemang, Jacob, 2023 : https://arxiv.org/abs/2311.07509
- Allemang, Sequeda, 2024, contrôle des requêtes par l'ontologie : https://arxiv.org/abs/2405.11706
- dbt Labs, 2026 : https://docs.getdbt.com/blog/semantic-layer-vs-text-to-sql-2026
