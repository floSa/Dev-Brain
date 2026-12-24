---
role: brique
nom: LEANN
alias: [leann, LEANN vector index]
pitch: "Index vectoriel en bibliothèque Python qui ne stocke pas les embeddings mais les recalcule à la recherche sur un graphe élagué : un index bien plus petit pour du RAG sur poste personnel ; MIT."
categorie: database/vecteur
famille: paquet
licence_type: open-source
maturite: beta
langage: Python
alternatives: ["[[Faiss]]", "[[hnswlib]]"]
complements: []
tags: [vector-db, ann, rag, embedded, embeddings, mcp]
url_docs: https://github.com/StarTrail-org/LEANN
url_repo: https://github.com/StarTrail-org/LEANN
---

# LEANN

<!-- AUTO:BANDEAU:START -->
> Index vectoriel en bibliothèque Python qui ne stocke pas les embeddings mais les recalcule à la recherche sur un graphe élagué : un index bien plus petit pour du RAG sur poste personnel ; MIT.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Librairie Python | open-source | en bibliothèque, rien à héberger | beta | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Index vectoriel qui attaque la **taille sur disque** : au lieu de garder un vecteur par passage,
il garde un graphe de voisinage élagué, qui préserve les nœuds les plus connectés, et
**recalcule à la volée** les embeddings des seuls passages visités par la recherche. L'article
(Wang et al., Berkeley, 2025) annonce un index de l'ordre de 5 % des données d'origine et jusqu'à
50 fois plus petit que les index classiques, à précision comparable ; ce sont les mesures de ses
auteurs. Le paquet fournit aussi une commande `leann`, un serveur MCP et des exemples de RAG sur
documents, courriels, historiques et code.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Indexer beaucoup de texte sur un portable, où l'index pèse plus que les données | Latence de requête minimale exigée : chaque recherche relance le modèle d'embeddings |
| RAG local ou recherche sémantique pour un agent de code, sans service à héberger | Service partagé, multi-utilisateur, avec sauvegarde et réplication : ce n'est pas un serveur de base |
| Choisir par index entre recalcul et vecteurs stockés (`--no-recompute`) | Filtrage riche par métadonnées : le dépôt le décrit comme simple |

## Mise en œuvre

- Installation — `uv pip install leann` (extra `cpu` sous Linux sans GPU), backends HNSW (par défaut) et DiskANN compris
- Point d'entrée — `LeannBuilder` en Python, ou `leann build` puis `leann search` en commande
- Prérequis — un modèle d'embeddings disponible à la recherche ; sous macOS, roues pour la version 15 au minimum après la 0.3.9
- Exécution — dans le process, index en fichiers ; `leann ask` génère la réponse avec [[Ollama]] par défaut, mais `LeannChat` en Python et les exemples du dépôt appellent l'API OpenAI si rien n'est précisé
- Coût — gratuit (MIT) ; le stockage économisé se paie en calcul à chaque requête

## Écosystème

### Alternatives

- [[Faiss]] — Bibliothèque ANN de référence (Meta), index en mémoire CPU/GPU — le moteur derrière beaucoup de vector stores. — stocke les vecteurs, ou leurs codes compressés.
- [[hnswlib]] — Implémentation HNSW C++/Python header-only — rapide, minimale, faite pour embarquer l'ANN dans une app. — graphe et vecteurs tiennent en RAM.

## Ressources

- Dépôt — https://github.com/StarTrail-org/LEANN
- Papier — https://arxiv.org/abs/2506.08276 (LEANN: A Low-Storage Vector Index, Wang et al., 2025)

## Voir aussi

- [[Bases de données vectorielles]] — la notion du dossier
- [[Index ANN — internes]] — les graphes HNSW sur lesquels il s'appuie
- [[Comparatif - Bases vectorielles]] — ce qui départage les moteurs du dossier
