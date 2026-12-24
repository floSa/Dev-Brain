---
nom: taxonomie
role: gouvernance
created: 2026-06-04
modified: 2026-10-02
tags: [meta, gouvernance, taxonomie]
---

# Taxonomie — deux axes de rangement

Une page du brain est rangée sur **deux axes indépendants**, tous deux à vocabulaire fermé :

| Axe | Question à laquelle il répond | Valeurs |
|-----|-------------------------------|---------|
| `categorie:` | **De quoi ça parle** — le domaine, le sujet | 123 valeurs sous le bloc `domaine`, plus 6 sous `skill/*` — cf. section *Axe `categorie:`* |
| `famille:` | **Ce que c'est** — la nature de la chose | 9 valeurs, cf. section *Axe `famille:`* |

`famille:` porte la **NATURE**, `categorie:` porte le **DOMAINE**. Les deux sont contrôlés par
`AI/scripts/check_brain.py` : une valeur hors liste échoue en dur.

**`type:` a été supprimé** au lot 2 de la migration v3, et remplacé par `role:`. La v2 avait
déjà constaté qu'il ne portait pas la nature : il était posé par le dossier d'accueil
(`Dev/Services/` vs `Dev/Outils/`), pas par une question sur l'objet. Le croisement le prouvait :
sur les 336 fiches Dev, 57 relevaient des familles `application`, `cli` ou `extension` — 34 en
`type: outil`, 23 en `type: service`, sans discriminant (Marimo, notebook à interface, était
`type: service` ; DBeaver, client à interface, `type: outil` — même nature, types opposés ;
symétriquement, 11 des 13 `saas` étaient `type: service`). Les deux gabarits ont donc fusionné
en `role: brique`.

**`role:` n'est pas un troisième axe de rangement**, c'est la nature **éditoriale** de la page.
Il choisit le **gabarit** que le validateur applique. `famille:` reste la nature **technique**
d'une brique : est-ce un paquet ou une plateforme ? Pour savoir ce qu'**est** une brique, lire
`famille:` — jamais `role:`, qui dit seulement que c'en est une.

## Axe `role:` — la nature éditoriale de la page (6 valeurs)

Énumération fermée, lue par `check_brain.py` : un `role:` inconnu ou absent est refusé, il n'y
a plus de page sans gabarit [R3].

| `role:` | Ce que la page est | Porte `categorie:` ? | Où elle vit |
|---|---|---|---|
| `brique` | ce qu'on **déploie ou importe** : service, outil, librairie | **oui** — c'est elle qui décide du dossier | `<Dossier>/<Nom>.md` |
| `notion` | ce qu'il faut **comprendre** : définitions, maths, mécanismes | **oui** — son **domaine**, comme une brique | `<Dossier>/<Nom>.md` — toutes migrées depuis le 2026-09-05 |
| `pattern` | une **architecture éprouvée** | **non** | `Patterns/Pattern - <nom>.md` |
| `rule` | une **règle transverse** | **non** | `Rules/Rule - <nom>.md` |
| `hub` | la **page d'un dossier**, l'aiguillage | **non** | `<Dossier>/<Dossier>.md` + les 5 de `Métiers/` |
| `comparatif` | ce qui **départage** plusieurs briques | **oui** — celle qui **rassemble le plus de ses membres** | `<Dossier>/Comparatif - <thème>.md`, à côté du `.base` qu'il embarque |

Trois rôles n'ont **pas** de `categorie:`, et c'est délibéré, pas un oubli :

- un **hub** ne se range pas, il *est* le rangement — son domaine est son chemin ;
- un **pattern** enjambe plusieurs domaines par construction ;
- une **règle** est transverse par définition.

C'est `role:` qui les groupe, dans `Patterns/` et `Rules/`. Le champ est indexé et filtrable :
`uv run AI/scripts/query_index.py --role hub`.

### `role: comparatif` — quatre champs, et une règle de majorité

Né au **lot 5**, le 2026-09-05, quand les `.base` sont devenus des pages. Le `.base` reste
à côté comme moteur de tableau ; la page l'embarque par `![[<même nom>.base]]` et porte, elle,
le rôle, la couleur du graphe et les liens sortants. Champs autorisés, et pas un de plus
(`check_brain.COMPARATIF_ALLOWED`) :

| Champ | Requis | Valeur |
|---|---|---|
| `role` | oui | `comparatif` |
| `nom` | oui | `Comparatif - <thème>`, identique au nom de fichier |
| `categorie` | oui | une valeur du vocabulaire ci-dessous, comme une brique |
| `tags` | non | pioché dans `tags.md`, comme partout |

Ni `famille:` ni `licence_type:` : un comparatif ne se déploie pas. Pas de `pitch:` non plus —
la ligne « On tranche sur : … » du corps le remplace, et elle n'a pas à être indexée.

**Sa `categorie:` est celle qui rassemble le plus de ses membres.** C'est la seule règle
d'arbitrage du rôle, et elle est nécessaire parce qu'un comparatif enjambe volontiers deux
valeurs — `Comparatif - Bases NoSQL` réunit MongoDB (`database/document`), Redis et Cassandra
(`database/cle-valeur`), et il n'existe pas de valeur « NoSQL » : le vocabulaire range par
modèle de données, pas par famille marketing. Deux garde-fous rendent cet arbitrage sans
conséquence : une page `comparatif` ne pèse **jamais** sur le seuil de promotion d'un
sous-domaine (`arbo.ROLES_HORS_SEUIL` — un comparatif n'est pas un membre du comparatif), et
si les deux valeurs candidates mènent à des dossiers différents dont l'un est promu et l'autre
non, la place est **au niveau du domaine**.

> `role:` a remplacé `galaxie:` et `type:` au lot 2. Le premier ne servait qu'à la couleur du
> graphe ; le second ne décrivait que le dossier d'accueil. Les pages de gouvernance
> (`Documentation/`, `AI/`, docs de la racine) ne sont pas des pages du brain : le validateur
> ne les contrôle pas, et leur `role:` ne vient pas de cette liste.

## Axe `famille:` — la nature de la brique (9 valeurs fermées)

Énumération fermée, lue par `check_brain.py` dans ce bloc de code et **là seulement** :

```famille
paquet
plateforme
application
cli
saas
extension
specification
modele
annuaire
```

Le champ est attendu sur `role: brique`, et interdit sur les autres gabarits (`notion`,
`pattern`, `rule` : ceux-là ne documentent pas une brique). `check_brain` refuse en
dur toute valeur hors de ce bloc [R14] mais **accepte un champ vide** : c'est le seul signal
prévu pour « l'arbre n'a pas tranché, à arbitrer ». Une famille inventée est une faute, un champ
vide est une question ouverte.

### Arbre de décision — ORDRE STRICT, première réponse positive gagne

La famille ne se **choisit** pas, elle se **dérive**. On descend les neuf questions dans l'ordre
et on s'arrête à la première réponse « oui ». Aucune question n'appelle un jugement de valeur :
toutes portent sur un fait vérifiable dans le dépôt amont ou dans la fiche.

| # | Question fermée | Si oui |
|---|-----------------|--------|
| F1 | La page décrit-elle une liste de ressources externes plutôt qu'un logiciel ? | `annuaire` |
| F2 | Est-ce une norme, un format ou un protocole, sans implémentation de référence unique ? | `specification` |
| F3 | Le livrable téléchargé est-il un jeu de poids entraînés ? | `modele` |
| F4 | Faut-il un logiciel hôte tiers (IDE, navigateur, agent, SGBD) pour l'exécuter ? | `extension` |
| F5 | L'auto-hébergement est-il impossible (compte chez un tiers obligatoire) ? | `saas` |
| F6 | Un autre **programme**, et pas seulement un humain, en est-il le consommateur nominal (port, API réseau) ? | `plateforme` |
| F7 | Le point d'entrée nominal est-il une interface graphique ? | `application` |
| F8 | S'invoque-t-il en commande shell sans être importé dans du code ? | `cli` |
| F9 | Aucun des précédents | `paquet` |

Si deux branches semblent convenir, ce n'est pas à l'arbitrage de trancher : c'est une **règle de
départage** ci-dessous. Si aucune ne tranche, laisser le champ **vide** et demander — ne pas
forcer une valeur.

### Six règles de départage

Sans elles, l'arbre laisse 35 fiches en suspens sur 336 ; avec elles, aucune.

| # | Règle | Cas qu'elle résout |
|---|-------|--------------------|
| R1 | Si le code est publié et déployable, la famille est `plateforme`, jamais `saas`, même si l'éditeur pousse son offre managée. | Comet, Neptune, Weights & Biases, LangSmith, E2B |
| R2 | Un moteur exécutable en embarqué **et** en serveur est `paquet` si l'installation par défaut ne lance aucun processus. | DuckDB, SQLite, Chroma, LanceDB |
| R3 | La famille suit le **point d'entrée documenté en premier** (README amont, à défaut la fiche). | Uvicorn (`cli`), Ray (`paquet`), pi (`cli`), Mermaid (`extension`), LM Studio (`application`), TensorRT (`paquet`), Web-Check (`application`) |
| R4 | `specification` seulement si la page ne documente **aucune** implémentation de référence. | Gymnasium → `paquet` ; ADBC, Parquet, Avro, Iceberg → `specification` |
| R5 | Le tri se fait sur ce dont l'objet **a besoin pour tourner**, pas sur ce à quoi il ressemble. | TransformerLens, SAELens, nnsight, sentence-transformers → `paquet` |
| R6 | Une sortie destinée à une **machine** et une sortie destinée à un **humain** ne rangent pas pareil (vaut surtout pour `categorie:`, cité ici pour mémoire). | Stirling PDF vs docTR |

### Les 9 valeurs, définition et frontière

| Famille | Définition | Frontière |
|---------|-----------|-----------|
| `paquet` | S'installe dans un projet et s'importe dans du code. | Distinct de `cli` parce que le point d'entrée est un `import`, pas une commande. Distinct de `extension` parce que l'hôte est un projet, pas un logiciel. |
| `plateforme` | Se déploie et tourne en processus qu'un autre **programme** appelle. | Distinct de `application` parce que le consommateur nominal n'est pas un humain. Distinct de `saas` parce qu'elle est auto-hébergeable (R1). |
| `application` | S'utilise par une interface faite pour un humain. | Distinct de `plateforme` parce qu'aucune API réseau n'y est un point d'entrée documenté. |
| `cli` | S'invoque en commande shell sans être importé. | Distinct de `paquet` par le point d'entrée documenté en premier (R3) : `axolotl train` contre `import trl`. |
| `saas` | Compte chez un tiers obligatoire, aucun auto-hébergement. | Distinct de `plateforme` parce que le code n'est pas déployable (R1) — une offre managée à côté d'un dépôt ouvert ne suffit pas. |
| `extension` | Ne s'exécute qu'à l'intérieur d'un hôte tiers. | Distinct de `paquet` parce que l'hôte est un **logiciel** (IDE, navigateur, agent de code, SGBD), pas un projet : `pgvector` sans Postgres et `jupysql` sans Jupyter n'exécutent rien. |
| `specification` | Norme, format ou protocole sans implémentation de référence. | Distinct de `paquet` parce qu'il existe plusieurs implémentations et aucune canonique (R4). |
| `modele` | Le livrable est un jeu de poids entraînés. | Distinct de `paquet` parce qu'on charge des poids, on n'écrit pas d'algorithme : `timm` (collection de backbones) est un `paquet`, `segment-anything` (code + poids officiels) un `modele`. |
| `annuaire` | Liste de ressources externes, pas un logiciel. | Distinct de tout le reste parce que rien ne s'installe, rien ne se déploie, il n'y a pas de version à suivre. |

### `famille: annuaire` n'exonère pas du domaine

Un annuaire n'a pas de domaine évident : `public-apis` liste 1 700 API de 52 secteurs. La règle est
néanmoins : **`categorie:` reste obligatoire, et vaut le domaine du sujet listé**, pas celui de la
forme « annuaire ». Quand l'annuaire couvre plusieurs domaines, il prend celui de l'**intention de
recherche** qui le fait ouvrir, et cet arbitrage s'écrit en clair dans le corps de la fiche.

Motif du refus de l'exonération : `categorie:` est un champ requis contrôlé (`check_brain`), et
`build_mocs.py` groupe par `categorie:` — une page sans catégorie sort des MOC et viole aussitôt
R7 (toute page atteignable depuis un MOC). Une exonération pour 2 pages sur 336 serait une
exception que personne ne retient, au prix d'une page injoignable.

## Axe `categorie:` — le domaine (123 valeurs, 20 préfixes de tête)

`categorie:` répond à **une seule** question : *de quoi la page parle-t-elle ?* Elle ne dit
rien de la nature de l'objet — c'est `famille:` qui la porte. Le vocabulaire est **fermé** et
lu par `check_brain.py` dans le bloc ```domaine ci-dessous, et **là seulement**. Une valeur
hors liste échoue en dur ; catégorie manquante → **demander avant d'inventer**.

Le domaine ne se **choisit** pas plus que la famille : il se **dérive** de l'arbre D1→D14, puis
le sous-domaine se lit dans le bloc, à l'intérieur de la branche retenue.

```domaine
ml/{socle, tabulaire, apprentissage-profond, vision, nlp, series-temporelles, rl,
    anomalie, maintenance, non-supervise, graphe, embeddings, interpretabilite, eval, hyperopt,
    orchestration, plateforme, tracking, serving, monitoring, feature-store, annotation, hub}
llm/{socle, modele, prompt, agents, agent-de-code, assistant, rag, memoire,
     sortie-structuree, text-to-sql, low-code, protocole, passerelle, runtime,
     finetuning, eval, observabilite, outillage}
database/{relationnel, document, cle-valeur, vecteur, series-temporelles, graphe, rdf,
          analytique, recherche, driver, orm, migration, admin}
data/{ingestion, parsing, scraping, tableau, format, orchestration, streaming,
      synthetique, eda, viz, fiabilite, transformation, messagerie, catalogue, industrie, bi}
devtools/{notebook, config, cli, client-api, paquet, test, qualite, validation, projet, documentation, annuaire-standard}
stats/{inference, bayesien, exploratoire, causal, probabilite, experimentation}
signal/{traitement, audio}
math/{optimisation, recherche-operationnelle, algebre-lineaire, information, theorie-apprentissage}
compute/{distribue, gpu, a-la-demande}
storage/{objet}
web/{backend, frontend, api, proxy}
ui/{data-app}
network/{acces-distant, analyse, transfert}
security/{recon, auth, secrets, analyse, ia}
devops/{ci, conteneur, infrastructure, sauvegarde}
observability/{supervision}
automation/{no-code}
docs/{capture, pdf}
media/{ingestion, video}
design/{diagramme, ui}
```

### Arbre de décision `domaine` — ORDRE STRICT, première réponse positive gagne

Comme pour `famille:`, l'ordre est la seule décision de conception : il est pris une fois, écrit
ici, et vaut pour toutes les fiches. C'est lui — et non un arbitrage — qui range `WrenAI`
(text-to-SQL gouverné) en `llm/*` plutôt qu'en `database/*` : D1 passe avant D3, et sans LLM
WrenAI ne produit aucun SQL.

| # | Question fermée | Si oui |
|---|-----------------|--------|
| D1 | L'objet a-t-il besoin d'un **grand modèle de langage** pour fonctionner ? | `llm/*` |
| D2 | Entraîne-t-il, sert-il, suit-il ou explique-t-il un **modèle d'apprentissage** ? | `ml/*` |
| D3 | **Stocke et interroge**-t-il des données de façon persistante ? | `database/*` |
| D4 | **Déplace ou transforme**-t-il des données destinées à une **machine** ? | `data/*` |
| D5 | Calcule-t-il des statistiques, du signal ou de l'optimisation mathématique ? | `stats/*`, `signal/*`, `math/*` |
| D6 | Fournit-il de la **capacité de calcul** ou de **stockage brut** ? | `compute/*`, `storage/*` |
| D7 | Sert-il à **exposer une application** à des utilisateurs ? | `web/*`, `ui/*` |
| D8 | Porte-t-il sur **ce qui circule entre machines** ? | `network/*` |
| D9 | Porte-t-il sur la **sécurité** ou le renseignement ? | `security/*` |
| D10 | Sert-il à **déployer ou surveiller** du logiciel en production ? | `devops/*`, `observability/*` |
| D11 | Sert-il à **fabriquer** du logiciel (écrire, tester, configurer, packager) ? | `devtools/*` |
| D12 | Produit-il un document, un média ou un dessin pour un **humain** ? | `docs/*`, `media/*`, `design/*` |
| D13 | Connecte-t-il des applications **sans code** ? | `automation/*` |
| D14 | Aucun des précédents | **arrêt — demander avant d'inventer** |

### Règles de départage du domaine

| # | Règle | Cas qu'elle résout |
|---|-------|--------------------|
| D-R1 | Le tri D1/D2 se fait sur ce dont l'objet **a besoin pour tourner**, pas sur ce à quoi il ressemble. Une bibliothèque qui inspecte des transformeurs sans appeler de LLM est `ml/*`. | TransformerLens, SAELens, nnsight, interpreto, sentence-transformers → `ml/*` |
| D-R2 | `data/*` = sortie destinée à une **machine** ; `docs/*` = sortie destinée à un **humain**. | Stirling PDF → `docs/pdf` ; docTR, PyMuPDF → `data/parsing` |
| D-R3 | Un classement **lexical** (BM25, TF-IDF) est du stockage-interrogation, pas du NLP : `database/recherche`. Le NLP commence là où il y a un modèle de langue. | bm25s, rank-bm25 → `database/recherche` |
| D-R4 | Un moteur qui **indexe et interroge** est `database/recherche`, même s'il embarque des embeddings ou un pipeline RAG : c'est le stockage qui est son point d'entrée. `database/vecteur` est réservé aux moteurs dont l'unique index est vectoriel. | Marqo, txtai, Vespa, Elasticsearch → `database/recherche` ; Qdrant, Milvus, Weaviate → `database/vecteur` |
| D-R5 | Une bibliothèque qui **cherche des hyperparamètres** est `ml/hyperopt`, même si son moteur d'exécution est distribué : le distribué est son moyen, pas son sujet. | Ray Tune → `ml/hyperopt` (et non `compute/distribue`) |
| D-R6 | Un connecteur qui **rapatrie** des lignes vers un DataFrame est `data/ingestion` ; un `database/driver` transporte du SQL sans construire de table en mémoire. | connectorx → `data/ingestion` ; psycopg2, ADBC → `database/driver` |
| D-R7 | `famille: annuaire` n'exonère pas du domaine (cf. section *famille*). Un annuaire multi-domaines prend le domaine de l'**intention de recherche** qui le fait ouvrir, et l'arbitrage s'écrit en clair dans le corps de la fiche. | public-apis → `web/api` |
| D-R8 | Un moteur analytique dont le **concurrent réel est une plateforme**, et non un autre moteur, se range en `ml/plateforme` et non en `database/analytique`. Le critère est la question que l'arbitrage tranche devant le client, pas la technologie du stockage. | Snowflake → `ml/plateforme` ; ClickHouse et DuckDB restent en `database/analytique` |
| D-R9 | Après D2, une brique `ml/*` qui couvre **à elle seule** la préparation des données, l'entraînement, le déploiement **et** la gouvernance, sous une console et un modèle de droits uniques, est `ml/plateforme`. Si elle ne décrit qu'un **pipeline** et laisse l'infrastructure, le catalogue et les droits au dehors, elle est `ml/orchestration`. | Dataiku, Databricks, DataRobot → `ml/plateforme` ; ZenML, Metaflow, Flyte → `ml/orchestration` |
| D-R10 | Une page dont le **sujet est l'écart au normal** (le score, le seuil, l'évaluation, le jeu de test, une méthode conçue pour l'anomalie) est `ml/anomalie`. Une page dont le sujet est autre (clustering, densité, réduction de dimension) et pour laquelle l'anomalie n'est qu'un **usage possible** reste `ml/non-supervise`. | Isolation Forest, Local Outlier Factor, One-Class SVM, PyOD → `ml/anomalie` ; DBSCAN, hdbscan, Gaussian Mixture Models → `ml/non-supervise` |
| D-R11 | Une page de `ml/*` dont le **but est une panne ou une décision de maintenance** (état de santé, durée de vie résiduelle, diagnostic de défaut, politique et coût) est `ml/maintenance`, même quand son entrée est une série temporelle. Une page qui traite une série sans viser une panne est `ml/series-temporelles` ; une page qui détecte l'anormal sur cette série est `ml/anomalie`. | Maintenance prédictive et RUL → `ml/maintenance` ; ARIMA SARIMA, Prophet → `ml/series-temporelles` ; Time series anomaly detection, STUMPY → `ml/anomalie` |
| D-R12 | Une page de `math/*` dont le **sujet est une situation de décision d'un métier** (stock, plan de production, tournée, planning) et la politique qui la résout est `math/recherche-operationnelle`. Une page dont le sujet est la **méthode** de résolution, quel que soit le problème (descente de gradient, convexité, MIP, solveur), est `math/optimisation`. La prévision de la demande, qui n'est que l'entrée, reste `ml/series-temporelles`. | Modèle du vendeur de journaux, Stock de sécurité et taux de service → `math/recherche-operationnelle` ; Optimisation combinatoire, Programmation linéaire en nombres entiers (MIP), PuLP → `math/optimisation` ; Intermittent demand, Hierarchical forecasting → `ml/series-temporelles` |
| D-R13 | Une page dont le **sujet est la conduite d'un projet de développement** (cycle de vie, spécification, backlog, décisions d'architecture, contexte donné aux agents, revue, versions, mesure) est `devtools/projet`, **même quand la méthode suppose un agent de code** : D1 ne s'applique pas, parce que la méthode vaut aussi sans agent, et que l'agent n'est qu'un des acteurs du projet. Une page dont le sujet est **l'agent lui-même** (le produit qu'on installe, son interface, ses fournisseurs de modèle) reste `llm/agent-de-code`. Une page qui **documente** le projet (écrire, structurer, générer, publier la documentation) est `devtools/documentation`. | Cycle de vie assisté par agent, Boucle de Ralph, Fichiers de contexte pour agents → `devtools/projet` ; BMAD, Spec Kit (l'outil installé) → `llm/agent-de-code` ; Diátaxis et docs-as-code → `devtools/documentation` |
| D-R14 | Un **annuaire** ou une **spécification ouverte** dont le sujet est ce que lisent ou chargent les agents de code (le format d'un fichier de contexte ou de skill, un dépôt qui catalogue des skills) est `devtools/annuaire-standard`, rangé **à part des outils** : la page ne se fait pas passer pour une brique choisissable. Un **jeu de skills** qu'on installe reste `llm/agent-de-code` (c'est un outil) ; la notion qui explique le mécanisme reste `llm/agents` ; un annuaire d'un **autre sujet** suit D-R7. | AGENTS.md - le format, Agent Skills - la spécification, Skills d'Anthropic → `devtools/annuaire-standard` ; Superpowers → `llm/agent-de-code` ; public-apis → `web/api` |

### Frontières disputées, écrites une fois

- `ml/socle` (généraliste, toutes tâches, aucune hypothèse sur le type de données) **distinct de**
  `ml/tabulaire` (spécialisé données en colonnes) : scikit-learn ne suppose rien du type de
  données, XGBoost si.
- `ml/plateforme` (la suite couvre **tout le cycle** — préparation, entraînement, déploiement,
  gouvernance — sous une console unique) **distinct de** `ml/orchestration` (le **pipeline** seul :
  l'infrastructure, le catalogue et les droits restent au dehors — règle D-R9) et de
  `database/analytique` (le **moteur**, tant que son concurrent réel est un autre moteur — règle
  D-R8).
- `ml/anomalie` (l'**écart au normal** est le sujet : score, seuil, évaluation, méthode conçue pour
  l'anomalie — règle D-R10) **distinct de** `ml/non-supervise` (la **structure** des données ;
  l'anomalie n'y est qu'un usage possible), de `ml/series-temporelles` (la série comme objet :
  prévoir, décrire) et de `ml/maintenance` (le but est une **panne** ou une décision
  d'intervenir — règle D-R11).
- `llm/socle` (LangChain, DSPy — on **assemble**) **distinct de** `llm/agents` (on orchestre une
  boucle d'outils) et de `llm/rag` (on indexe et on récupère).
- `llm/runtime` (**servir** le modèle) **distinct de** `llm/passerelle` (**router** vers des
  fournisseurs) et de `llm/outillage` (**décider** quel modèle, sans le servir).
- `data/*` (sortie machine) **distinct de** `docs/*` (sortie humaine) — règle D-R2.
- `devtools/*` (**fabriquer** du logiciel) **distinct de** `devops/*` (le **déployer**) et de
  `observability/*` (le **surveiller** une fois déployé).
- `design/diagramme` (schémas techniques) **distinct de** `design/ui` (interfaces produit) et de
  `data/viz` (graphiques de données).
- `llm/agent-de-code` (assistants et agents de **codage**, quelle que soit leur famille : extension
  d'IDE, CLI, application, plateforme de mémoire d'agent) **distinct de** `llm/agents` (briques
  génériques d'orchestration d'agents, sans spécialisation code) et de `llm/assistant`
  (application LLM prête à déployer pour un utilisateur final non développeur).
- `database/admin` (clients et consoles d'administration de bases) **distinct de** `devtools/*` :
  le sujet est la base, pas la fabrication de logiciel.

### Sous-domaines qui prêtent à confusion

Définitions reprises du vocabulaire historique — celles qui portaient une frontière réelle et
qui survivent sous un nouveau nom. Les autres puces de l'ancienne taxonomie décrivaient des
valeurs disparues et ne sont pas reconduites.

- `database/driver` — pilote / adaptateur bas niveau d'accès à une base (DB-API 2.0, wrapper
  libpq) : psycopg2, ADBC. Distinct de `database/orm` (mapping objet) : le driver transporte le
  SQL, il n'abstrait pas le schéma. Et distinct de `data/ingestion` par D-R6.
- `database/rdf` — **ontologies et RDF** : le modèle de données RDF (triplets, IRI, graphes nommés),
  l'ontologie, SPARQL, OWL et le raisonnement, SHACL, les données liées et les vocabulaires partagés
  (schema.org, SKOS), les moteurs RDF, et la page d'entrée « Graphe de connaissances ». Ouvert le
  2026-10-19 (lot 28), sur demande de floSa de tout regrouper ; libellé « Ontologies et RDF ». Distinct
  de `database/graphe` (le graphe de **propriétés** : Neo4j, Cypher), de `ml/graphe` (**apprendre**
  sur un graphe : plongements, GNN), de `ml/nlp` (le liage d'entités depuis le texte) et de `llm/rag`
  (GraphRAG, un pipeline de retrieval). Les pages voisines suivent la taxonomie : plongements de
  graphe en `ml/graphe`, liage d'entités en `ml/nlp`, interrogation en langage naturel en
  `llm/text-to-sql`.
- `data/ingestion` — **promu en dossier le 2026-09-30** (9 pages : 7 briques, 2 notions). Amener la
  donnée d'une **source** (base, API, fichier, journal) vers sa destination **sans la remodeler** :
  outils d'ingestion (Airbyte, dlt, Apache NiFi), capture de changements (Debezium), collecte de
  logs (Beats, Logstash), et le chargement d'un résultat SQL vers un DataFrame (connectorx, D-R6).
  Distinct de `data/transformation` (dériver des tables de tables déjà chargées), de
  `data/orchestration` (planifier et relancer) et de `data/streaming` (traiter le flux, pas le
  produire).
- `data/scraping` — récupération de données depuis des **pages web** : clients HTTP furtifs
  (empreinte TLS), navigateurs headless, contournement d'anti-bot, parsing HTML. Distinct de
  `data/ingestion` (connecteurs vers des sources structurées ou des API).
- `data/parsing` — extraire du contenu **structuré pour une machine** d'un document, typiquement
  pour du RAG. Distinct de `docs/pdf` (manipuler un document pour un humain — fusion, découpe,
  rotation, signature) par D-R2.
- `data/orchestration` — orchestration de pipelines de **données** en code (DAG, dépendances,
  backfills) : Airflow, Dagster, Prefect. Distinct de `automation/no-code`, qui connecte des
  **applications** par déclencheurs et actions dans un éditeur visuel de nœuds. Et distinct de
  `data/fiabilite`, qui décrit ce qu'un pipeline doit garantir là où l'orchestrateur l'exécute.
- `data/fiabilite` — **ouvert au lot 4.** Ce qui rend une donnée digne de confiance, quel que
  soit l'outil qui la déplace : l'ordre d'assemblage et la rejouabilité (ETL/ELT, idempotence,
  backfill sans doublon), le découpage en couches de raffinage (bronze / silver / gold), les
  contrats passés au consommateur et leur vérification continue, le versionnage des jeux qui
  rend un résultat reproductible. Distinct de `data/orchestration` (l'outil qui **exécute** le
  pipeline — Airflow ne dit pas si le sink est idempotent), de `devtools/validation` (valider
  des objets dans du code Python, pas des jeux de données livrés) et de `data/format` (le
  rangement physique sur disque, qui décide de la vitesse de lecture et non de la confiance).
  **Élargie au lot « transformation & qualité » (2026-09-30)** : la valeur range aussi les
  **outils qui vérifient** un jeu de données livré — Great Expectations, Soda Core, pandera —
  et pas seulement les pages qui décrivent la garantie. Ce qui les sépare de
  `devtools/validation` : ils valident un **jeu de données** (colonnes, volumes, fraîcheur,
  règles métier), pas la forme d'un objet applicatif comme le fait Pydantic.
  **Élargie le 2026-09-30 (conversation 14)** : la valeur range aussi les **outils de
  versionnage** de jeux de données — DVC (des fichiers, à côté de Git) et lakeFS (un dépôt
  d'objets, avec branches et commits). Le time travel d'un **format de table** (Delta Lake,
  Apache Iceberg) reste `data/format` : l'état y est porté par le format lui-même, pas par
  un outil posé de l'extérieur.
- `data/transformation` — **ouvert au lot « transformation & qualité » (2026-09-30).**
  Dériver des tables à partir d'autres tables **par des modèles versionnés** — un `SELECT`
  par modèle, un graphe de dépendances, des matérialisations (vue, table, incrémental) et des
  environnements : dbt Core, SQLMesh. La valeur nomme la **transformation** et non l'ELT,
  qui décrit un ordre d'assemblage (notion, `data/fiabilite`). Distinct de
  `data/orchestration` (l'outil qui **exécute** et planifie le graphe : dbt ne planifie rien
  seul), de `data/ingestion` (rapatrier les lignes, pas les remodeler) et de
  `database/analytique` (le moteur qui exécute le SQL, pas l'outil qui le structure).
- `data/messagerie` — **ouvert au lot « messagerie et brokers » (2026-09-30), sur arbitrage de
  floSa** : aucune valeur ne rangeait un broker de messages. **Transporter et mettre en file**
  des événements ou des tâches entre services, sans les interpréter : brokers en journal ou en
  file (Kafka, Redpanda, NATS, RabbitMQ) et file de tâches qui s'appuie sur un broker (Celery).
  Distinct de `data/streaming` (**traiter** le flux — fenêtres, état, agrégations : Flink —
  pas le transporter), de `data/orchestration` (un orchestrateur planifie un graphe de tâches
  et en suit l'état ; une file de tâches exécute un appel isolé sans connaître le graphe), de
  `data/ingestion` (Debezium *produit* un flux depuis une base, il ne le transporte pas) et de
  `database/cle-valeur` (Redis sert aussi de file, mais son sujet est le stockage). Les
  protocoles industriels de capteurs (MQTT, OPC UA) ne sont pas ici : ils sont rangés en `data/industrie`.
- `data/catalogue` — **ouvert au lot « catalogue et lignage » (2026-09-30), sur arbitrage de
  floSa** : aucune valeur ne rangeait un catalogue de métadonnées ni un outil de lignage.
  **Découvrir, documenter et tracer l'origine des jeux de données** : catalogues de métadonnées
  techniques, métier et opérationnelles (propriétaires, glossaire, classification), et la
  collecte du lignage — spécification d'événements comme OpenLineage, magasins qui les reçoivent.
  Distinct de `data/fiabilite` (ce qui rend une donnée digne de confiance : contrats, qualité,
  versionnage — un catalogue *affiche* un résultat de test, il ne le produit pas), de
  `data/orchestration` (l'outil qui exécute le graphe et *émet* les événements de lignage), de
  `data/transformation` (dbt et SQLMesh calculent leur propre graphe de modèles) et de
  `ml/plateforme` (le catalogue d'une plateforme intégrée, D-R9).
- `data/industrie` — **ouvert au lot « données industrielles » (2026-09-30), sur arbitrage de
  floSa** : aucune valeur ne rangeait un broker MQTT, une pile OPC UA ni un outil de flux
  d'atelier, et la frontière de `data/messagerie` écrivait déjà que MQTT et OPC UA « forment un
  bloc à part ». Choisi contre un 21e préfixe `iot/*` (un dossier racine entier pour cinq pages)
  et contre l'éclatement sur `data/messagerie` et `data/ingestion` (une pile OPC UA n'est pas de
  l'ingestion). **Amener la donnée de l'atelier** (capteurs, automates, machines) jusqu'à un
  système d'information **par les protocoles de l'atelier** : brokers dont le sujet est MQTT et
  Sparkplug B, piles et clients OPC UA, passerelles et outils de flux d'atelier (Node-RED, Telegraf
  en passerelle). Distinct de `data/messagerie` (transporter des événements entre services : un
  broker générique qui parle MQTT par un plugin, RabbitMQ ou NATS, y reste), de `data/ingestion`
  (outils génériques de chargement : Airbyte, NiFi), de `database/series-temporelles` (la base qui
  stocke le résultat), de `network/*` (ce qui circule entre machines, sans modèle de données) et
  de `automation/*` (Node-RED est ici : D4 passe avant D13, il déplace de la donnée machine et non
  des applications SaaS). **Élargie le 2026-10-04, sur arbitrage de floSa** (chantier anomalie et
  maintenance, lot 14) : aussi ce qu'on **calcule** avec la donnée d'atelier pour piloter
  l'exploitation — indicateurs de rendement (OEE) et de fiabilité (MTBF, MTTR, disponibilité) — et
  la GMAO qui tient les ordres de travail ; aucune valeur nouvelle. Un modèle appris sur ces
  données reste en `ml/maintenance` ou `ml/anomalie`. Libellé du dossier : « Données industrielles ».
- `data/bi` — **ouvert au lot « requêtes analytiques et BI » (2026-09-30, conversation 19), sur
  arbitrage de floSa** : aucune valeur ne rangeait un outil de BI auto-hébergé. `data/viz` est
  défini comme « graphiques de données » et ses membres sont des bibliothèques ; `ui/data-app`
  range des applications *écrites* en code. **Un outil de BI servi à des utilisateurs métier** :
  connexions à des bases, modèle de données, requêtes sans code et SQL libre, tableaux de bord
  partagés, droits et authentification (Metabase, Superset). Distinct de `data/viz` (la
  bibliothèque qu'un développeur appelle), de `ui/data-app` (l'application qu'il écrit), de
  `observability/*` (Grafana : métriques et séries techniques) et de `database/analytique` (le
  moteur qui exécute le SQL, pas l'outil qui l'expose). Libellé du dossier : « BI et tableaux de
  bord ».
- `compute/a-la-demande` — capacité de calcul créée et détruite à la demande, facturée à
  l'usage : bacs à sable d'exécution de code **non fiable** (typiquement généré par un LLM,
  isolation microVM) et plateformes scale-to-zero. Distinct de `devops/conteneur` (packaging et
  déploiement d'applications de **confiance**) et de `compute/distribue` (calcul réparti sur
  plusieurs nœuds).
- `math/optimisation` — **minimiser une fonction** : le mécanisme, ses garanties et ses cas
  discrets. Descente de gradient et ses réglages, convexité, courbure, paysage de perte, plus
  la branche discrète (programmation linéaire, MIP, optimisation sous contrainte) et les
  modeleurs et solveurs qui la résolvent. Distinct de `ml/hyperopt` (chercher des
  hyperparamètres, pas minimiser une fonction connue), de `ml/*` (les modèles qui *emploient*
  la descente de gradient — la mécanique est ici, l'architecture est là-bas) et de `stats/*`
  (modélisation statistique). **Élargi au lot 4** : la valeur ne portait que la recherche
  opérationnelle tant qu'elle n'avait qu'une brique.
- `math/recherche-operationnelle` — **ouvert le 2026-10-04**, sur accord de floSa (chantier anomalie,
  maintenance et stocks, lot 11). Le **problème de décision** d'un métier et la politique qui le
  résout : combien commander, quand, avec quel stock de sécurité ; puis, aux lots suivants, planifier,
  ordonnancer, tourner. **Le départage est la règle D-R12** : la question fermée est *la page décrit-elle
  un problème que le métier reconnaît (un stock, un atelier), ou une façon de le résoudre ?* Le vendeur
  de journaux se résout par un quantile, sans solveur : le ranger sous la méthode serait faux. À
  l'inverse le MIP s'applique à un stock comme à un horaire, il ne porte aucun problème en propre — il
  reste en `math/optimisation`, avec [[Optimisation combinatoire]], [[Optimisation sous contrainte]]
  et [[PuLP]] ; aucune page existante n'est déplacée. Distinct de `ml/series-temporelles` : la
  prévision de la demande est l'entrée de la décision, pas la décision. Libellé du dossier :
  « Recherche opérationnelle ». Ce nom était un **alias** du hub [[Optimisation]] ; l'alias est retiré
  pour qu'un lien nu ne désigne pas deux pages (aucun lien ne l'employait). Seul le nom de fichier
  `Recherche opérationnelle.md` est créé, aucun autre fichier de ce nom n'existe.
  **Application aux briques (lot 13, 2026-10-05).** Un **solveur** ou un **modeleur** est une façon de
  résoudre : il va en `math/optimisation`, même taillé pour un seul problème — [[PyVRP]] et [[HGS-CVRP]]
  (tournées) y sont rangés avec [[OR-Tools]], [[HiGHS]], [[Pyomo]], [[CVXPY]] et [[PuLP]], et c'est aussi ce
  qui les fait entrer dans la vue du comparatif des solveurs. Un outil qui **évalue une politique** sans rien
  résoudre, [[SimPy]] (simulation d'un stock ou d'un atelier), va ici : en `math/optimisation` il
  entrerait dans la vue du comparatif des solveurs, qu'il n'a pas lieu d'alimenter.
- `math/algebre-lineaire` — **ouvert au lot 4.** Le langage dans lequel données et modèles sont
  écrits : normes, produits matriciels, projections, décompositions (SVD, valeurs propres). Ce
  sont les objets et leurs propriétés, pas les méthodes qui s'en servent. Distinct de
  `stats/exploratoire`, qui *applique* une décomposition à un tableau de données pour en
  interpréter les axes : `SVD` est la factorisation $A = U\Sigma V^	op$, `PCA` est la méthode
  qui l'emploie — les deux pages existent, et elles ne sont pas dans le même dossier.
- `math/information` — **ouvert au lot 4.** Mesurer l'incertitude d'une loi et l'écart entre
  deux lois : entropie, entropie croisée, divergences (KL, Jensen-Shannon), information
  mutuelle, et le transport optimal avec la distance de Wasserstein qui en est la valeur.
  Rangé ici et non en `math/optimisation` alors que le transport optimal *est* un programme
  linéaire : ce que ces pages produisent est une **mesure d'écart entre distributions**, et
  c'est par là qu'on les cherche. Distinct de `stats/inference`, qui teste un écart sur un
  échantillon plutôt que de le définir.
- `math/theorie-apprentissage` — **ouvert au lot 4.** Pourquoi la généralisation est possible,
  et de quoi elle dépend : PAC learning, dimension de VC, complexité de Rademacher, bornes de
  généralisation, No Free Lunch. La valeur nomme la **théorie** et non « apprentissage » seul,
  qui à côté de `ml/*` se lirait comme apprentissage automatique. Distinct de `ml/eval`, qui
  *mesure* l'erreur d'un modèle donné là où ces pages la **bornent** a priori — et ces bornes
  sont trop lâches pour dimensionner quoi que ce soit, leur intérêt est de dire de quoi la
  généralisation dépend.
- `stats/probabilite` — **ouvert au lot 4.** Théorie des probabilités et processus aléatoires :
  théorèmes de convergence (loi des grands nombres, théorème central limite, inégalités de
  concentration) et processus (chaînes de Markov, Poisson, mouvement brownien). Distinct de
  `stats/inference`, qui *applique* ces résultats à un échantillon pour estimer un paramètre :
  le TCL justifie un intervalle de confiance, il n'en calcule pas. Rangé sous `stats/` et non
  sous `math/` parce que ces pages se justifient toutes par l'inférence — et parce que les
  quatre piliers de « Mathématiques » sont l'algèbre linéaire, l'optimisation, la théorie de
  l'information et la théorie de l'apprentissage, pas la probabilité.
- `stats/causal` — **dossier « Méthodes causales » ouvert le 2026-10-02** (5 pages pesantes,
  libellé retenu par floSa ; « Causalité » écarté, alias de la notion « Inférence causale »).
  Estimer ou retrouver un effet causal quand l'expérience randomisée simple ne suffit pas :
  identification (DAG, backdoor), quasi-expériences (Diff-in-Diff, CausalImpact), effet
  hétérogène par individu (uplift), graphe causal appris des données (découverte causale).
  Distinct de `stats/experimentation` (concevoir et arrêter une expérience contrôlée) et de
  `stats/inference` (conclure d'un échantillon déjà collecté, sans question d'intervention).
- `stats/experimentation` — **ouvert au lot 4.** Concevoir une expérience contrôlée et décider
  quand l'arrêter : randomisation, réduction de variance, arrêt séquentiel, allocation
  dynamique. Distinct de `stats/inference`, qui teste une hypothèse sur un échantillon **déjà
  collecté** : ici la question porte sur le protocole de collecte, pas sur le calcul. Le
  dimensionnement d'un test (« analyse de puissance ») reste en `stats/inference` — c'est une
  propriété du test, employée aussi bien hors expérimentation.
- `stats/exploratoire` — analyse factorielle et descriptive multivariée, tradition « analyse de
  données » (Benzécri, Escofier, Pagès) : PCA, CA, MCA, FAMD, MFA, GPA, PGA, HCPC.
  `Manifold learning` en est **partie au lot 4**, vers `ml/non-supervise` : sa page vise des
  « coordonnées exploitables en aval », pas l'interprétation d'axes, et `PGA` reste ici parce
  que sa variété est **connue d'avance** là où le manifold learning l'**apprend**. Le but est
  d'**interpréter des axes**, pas d'alimenter un modèle en aval. Distinct de `ml/non-supervise`
  (t-SNE/UMAP, ICA, NMF, autoencodeurs), qui vise une représentation utile à une tâche. La
  frontière est réelle mais fine : les deux familles partagent le tag `dimensionality-reduction`.
  Distinct aussi de `data/eda` (profiling automatique d'un jeu de données).
- `ml/plateforme` — **ouvert le 2026-09-10.** Les suites intégrées qui couvrent **tout le cycle**
  — préparation des données, entraînement, déploiement, gouvernance — sous une seule console et un
  seul modèle de droits, et qui se vendent comme le socle unique d'une DSI : [[Dataiku]],
  [[Databricks]], [[DataRobot]], [[Alteryx]], [[AWS SageMaker]], [[Google Cloud Vertex AI]],
  [[Microsoft Azure Machine Learning]], [[Snowflake]]. La **question fermée** qui y mène est celle
  de la règle D-R9, et elle se vérifie sans jugement — on compte les quatre étapes que la brique
  porte elle-même : *tout le cycle, ou seulement le pipeline ?* Distinct de `ml/orchestration`
  (ZenML, Metaflow, Flyte), qui ne décrit qu'un **pipeline** et laisse dehors l'infrastructure, le
  catalogue et les droits — ZenML l'écrit lui-même, « il n'exécute rien lui-même », là où Dataiku
  embarque la préparation, le calcul, le déploiement et les droits. Sans ce départage, les huit
  suites seraient tombées dans `ml/orchestration`, où elles auraient noyé les trois frameworks et
  faussé le comparatif des orchestrateurs. Le libellé du dossier est « Plateformes data & IA » et
  non « Plateformes » seul : ce dernier se lirait comme l'axe `famille:`, dont la valeur
  `plateforme` qualifie des dizaines de briques qui n'ont rien à faire ici — `famille:` dit ce
  qu'une brique **est** techniquement, `categorie:` **de quoi elle parle**.
  - **L'arbitrage Snowflake, écrit une fois pour la prochaine capture d'un moteur analytique.**
    `database/analytique` existait et aurait pu l'accueillir : elle a été **écartée, pas oubliée**.
    Le motif se lit sur la population réelle de la valeur — [[DuckDB]] est embarqué, [[ClickHouse]]
    vise le temps réel, et **ni l'un ni l'autre n'est le concurrent rencontré en clientèle**, où la
    question posée est « Snowflake ou Databricks ? ». S'y ajoute le fait que Snowpark, Cortex et
    Snowflake ML exécutent désormais du code et des modèles **dans** le moteur. D'où la règle D-R8,
    dont le critère est la question que l'arbitrage tranche devant le client, pas la technologie du
    stockage. Un moteur dont le concurrent reste un moteur — le prochain ClickHouse, le prochain
    DuckDB — va donc en `database/analytique` : la branche n'a pas bougé, seul Snowflake en sort.
  - **Le rangement dit où l'on cherche une page, pas à quoi elle ressemble.** C'est pourquoi il est
    doublé d'un câblage que le dossier ne dit pas : Snowflake est en `alternatives:` de ClickHouse
    et de DuckDB **dans les deux sens**, et [[Comparatif - Bases colonnes]] le nomme dans « Ce qui
    départage ». Il n'entre pas dans la **vue** `.base` de ce comparatif, filtrée sur
    `categorie: database/analytique` — c'est la conséquence assumée du rangement, pas un défaut à
    contourner en codant un nom en dur dans le filtre.
- `ml/annotation` — **ouvert le 2026-09-30, sur arbitrage de floSa** (conversation 14,
  [[Label Studio]] et [[CVAT]]). Ce qui produit des **étiquettes** sur des données brutes —
  images, texte, audio, vidéo, séries — avec des humains dans la boucle : interface
  d'annotation, pré-annotation par un modèle, revue et accord entre annotateurs, export vers les
  formats d'entraînement. Rangé sous `ml` et non sous `data` : une étiquette n'existe que pour
  entraîner ou évaluer un modèle supervisé, comme un feature store. Distinct de `data/fiabilite`
  (la confiance dans un jeu **déjà livré** : contrats, qualité, versionnage — annoter **crée** la
  donnée), de `ml/tracking` (suivre des runs et des modèles, pas des étiquettes) et de
  `data/synthetique` (fabriquer des données sans annotateur). Sous le seuil de promotion (3 pages),
  donc pas de dossier propre.
- `ml/eval` — **élargi au lot 4.** Mesurer ce que vaut un modèle : le **protocole** qui rend
  le chiffre honnête (validation croisée, fuite de données, compromis biais-variance) et les
  **métriques** qui disent ce qu'il décrit (classification, régression, ranking, courbes ROC
  et PR, calibration), bibliothèques comprises (accuracy, F1, BLEU, ROUGE). La valeur ne
  portait que les bibliothèques, et excluait explicitement « le concept transverse porté par
  le tag `model-evaluation` » : cette exclusion datait de la disjonction brique/notion que le
  lot 4 supprime, elle est levée. Distinct de `llm/eval` (évaluation d'une **application**
  LLM/RAG/agent — faithfulness, scoring par juge : on juge une réponse, on ne compte pas des
  vrais positifs), et de `math/theorie-apprentissage`, qui **borne** la généralisation a
  priori là où ces pages la **mesurent** sur un modèle donné.
- `ml/socle` — **élargi au lot 4.** Ce qui ne suppose **rien de la nature des données** :
  les régimes d'apprentissage, le cadrage d'un problème (quelle cible, quelle granularité,
  quelles données au moment de la prédiction), les formes de problème (classification,
  régression, multi-sorties, recommandation) et la boîte classique qui les résout —
  linéaires, GLM, GAM, quantile, régularisation, Naive Bayes, k-NN, discriminante, SVM,
  processus gaussiens, perceptron et MLP. La valeur ne portait que les **bibliothèques**
  généralistes (scikit-learn, River) ; elle porte désormais aussi les modèles et le cadrage,
  au même titre. Distinct de `ml/tabulaire` (spécialisé données en **colonnes**) : c'est la
  même frontière qu'avant, lue sur des concepts plutôt que sur des paquets — un arbre de
  décision et l'encodage d'une catégorielle supposent des colonnes, une régression logistique
  non. Distinct de `ml/apprentissage-profond`, qui range le **réseau** comme objet ;
  `Perceptron et MLP` est ici parce que c'est la porte d'entrée classique, pas une
  architecture qu'on entraîne à l'échelle.
- `ml/non-supervise` — **élargi au lot 4, délesté de l'anomalie le 2026-10-02.** L'apprentissage
  **sans cible**, et ses trois usages ensemble : regrouper (clustering, partition, densité, hiérarchie, mélanges, et
  l'évaluation d'un partitionnement), représenter (réduction de dimension du ML — t-SNE/UMAP,
  manifold learning, ICA, NMF), repérer l'anormal (outliers univariés et multivariés,
  isolement, densité locale, enveloppe — ce troisième usage a **quitté la valeur** le 2026-10-02
  pour `ml/anomalie`, voir plus bas, et le texte qui suit décrit l'état du lot 4). La valeur n'était décrite qu'en creux, par la
  frontière de `stats/exploratoire`, et n'y était nommée que par ses méthodes de réduction ;
  ses quatre briques couvraient déjà les trois familles (hdbscan, PyOD, umap-learn, PaCMAP).
  Un seul dossier plutôt que trois valeurs, pour cette raison : les séparer aurait
  recatégorisé des briques sans rien gagner en navigation. Ce qui définit la valeur n'est pas
  une technique, c'est l'absence de cible — donc l'absence de preuve du même type. Distinct
  de `stats/exploratoire` (interpréter des axes) ; la frontière est écrite là-bas et n'a pas
  bougé, seul son tracé est désormais net : les cinq pages qu'elle nommait du côté ML y sont.
- `ml/anomalie` — **ouvert le 2026-10-02**, sur accord de floSa (chantier détection d'anomalies et
  maintenance prédictive, lot 1). Repérer ce qui **s'écarte du normal**, quelle que soit la
  donnée : ponctuel, contextuel, collectif ; outlier, novelty, hors distribution ; du score à la
  décision, et de la décision à l'évaluation. La population existait déjà, éparpillée entre deux
  dossiers : [[PyOD]], [[Isolation Forest]], [[Local Outlier Factor]], [[One-Class SVM]] et les
  deux notions d'outliers dans `ml/non-supervise` ; [[STUMPY]] et [[Time series anomaly detection]]
  dans `ml/series-temporelles`. **Le départage est la règle D-R10** : la question fermée est *la
  page parle-t-elle de l'écart au normal, ou de la structure des données ?* DBSCAN marque du
  bruit et un mélange gaussien donne une vraisemblance basse : tous deux savent signaler
  l'anormal, aucun n'est né pour ça — ils restent en `ml/non-supervise`. Une méthode d'isolement
  ou de densité locale **pensée pour l'anomalie** est ici. Distinct aussi de `ml/series-temporelles`
  (la série comme objet) et de `ml/maintenance` (règle D-R11). Libellé du dossier : « Détection
  d'anomalies », nom unique dans le vault (seuls existent `Comparatif - Détection d'anomalies` et
  l'alias `anomaly detection`).
- `ml/maintenance` — **ouvert le 2026-10-02**, même accord, même chantier. Estimer l'état de santé
  d'une machine et décider quand intervenir : surveillance conditionnelle, indicateurs de santé,
  diagnostic de défauts, durée de vie résiduelle (RUL), politique de maintenance et coût.
  **Le départage est la règle D-R11** : la question fermée est *que veut-on à la fin : une
  prévision, un écart, ou une décision d'intervenir ?* La série temporelle est l'entrée dans les
  trois cas, ce n'est donc pas elle qui range. [[Maintenance prédictive et RUL]] quitte
  `ml/series-temporelles` pour ici. L'**analyse vibratoire**, qui traite un signal et non une
  panne, va en `signal/traitement`. Libellé du dossier : « Maintenance prédictive ». Point à
  noter : la notion [[Maintenance prédictive et RUL]] porte l'alias `Maintenance prédictive`,
  identique au nom du futur hub ; aucun lien nu de ce nom n'existe, la notion n'est pas
  modifiée, et la suppression de cet alias est proposée à floSa.
- `llm/modele` — **ouvert au lot 4.** Ce qu'**est** un modèle de langage, avant toute
  application : ce qu'il ingère ([[Tokenization]]), comment il choisit ce qu'il produit
  ([[Decoding strategies]]), ce qui se mesure sur lui sans tâche applicative
  ([[Perplexity]]), ce que sa taille achète ([[Scaling laws]]) et les deux classes de
  modèles que ce compromis a fait naître — les compacts ([[Small Language Models]]) et
  ceux qui dépensent à l'inférence ([[Reasoning models]]). Range aussi, depuis le
  2026-09-30, les fiches des **familles de modèles à poids ouverts** (`famille: modele` :
  Qwen, Mistral, Gemma, gpt-oss) et la notion de leurs licences
  ([[Licences de modèles open weights]]). Distinct de `ml/embeddings`, dont la sortie est
  un **vecteur** (bge-m3, Qwen3-Embedding) : un modèle qui génère du texte est ici,
  un modèle qui encode du texte en vecteur est là-bas. Distinct de `llm/runtime`, qui
  le **sert** (le mécanisme est ici, la machine qui le fait tourner est là-bas), de
  `llm/finetuning`, qui l'**ajuste**, et de `llm/eval`, qui mesure une **application** :
  la perplexité juge un modèle sur un corpus, pas un produit sur sa tâche.
- `llm/prompt` — **ouvert au lot 4.** Ce qu'on met dans la fenêtre de contexte et comment
  on le formule : l'artisanat de l'instruction ([[Prompt engineering]]), la gestion du
  budget de tokens ([[Context engineering]]), et le fait de demander au modèle d'expliciter
  ses étapes ([[Chain-of-Thought]]). Distinct de `llm/socle` (les frameworks qui assemblent
  tout ça — DSPy optimise des prompts, il n'en écrit pas la théorie), de `llm/memoire` (ce
  qui survit à la session) et de `llm/rag` (ce qui va chercher le contenu à injecter).
- `llm/protocole` — **ouvert au lot 4**, en remplacement de `llm/mcp`. Les protocoles par
  lesquels un modèle ou un agent parle au dehors : vers des outils et des données
  ([[mcp-protocol]], et l'outillage qui l'implémente — [[fastmcp]], [[mcpjam]]), vers
  d'autres agents construits séparément ([[a2a-protocol]]). `llm/mcp` nommait **un**
  protocole et ne pouvait pas accueillir le second sans mentir ; la valeur est retirée du
  bloc et ses deux briques sont recatégorisées. Distinct de `llm/agents` (les
  bibliothèques qui orchestrent une boucle) : ici on décrit un format d'échange, pas du
  code qui tourne.
- `llm/memoire` — mémoire et **contexte** persistants d'un agent : compression du contexte
  envoyé au modèle, élagage, réinjection à la demande, base de faits qui survit à la session.
  Distinct de `llm/observabilite` (mesurer ce qui est envoyé) et de `database/vecteur` (l'index
  qui la stocke éventuellement). **Promue le 2026-10-01** (5 pages, arbitrage de floSa) :
  dossier « Mémoire des agents » — et non « Agent memory », nom de fichier de la notion qu'il
  contient.
- `web/proxy` — **ouvert le 2026-09-30**, arbitrage de floSa. L'intermédiaire qui se place *devant* des
  services pour les exposer : reverse proxy, terminaison TLS, certificats (ACME ou autorité interne),
  répartition de charge, routage par nom d'hôte ou par chemin ([[Traefik]], [[Caddy]], [[Nginx]],
  [[HAProxy]]). Rangé sous `web/` et non sous `network/` parce que D7 (exposer une application) passe
  avant D8 (ce qui circule entre machines) : c'est l'application qu'on expose, pas le paquet qu'on analyse.
  Distinct de `web/backend` (le serveur qui **exécute** l'application — Uvicorn, Flask, FastAPI : le proxy
  ne l'exécute pas, il lui route), de `network/analyse` (observer le trafic, sans le router) et de
  `devops/conteneur` (l'orchestrateur qui livre un ingress par défaut, comme k3s, n'en fait pas un
  proxy). Les passerelles d'API et les VPN ne sont pas rangés ici : aucun n'a de fiche.
- `security/secrets` — **ouvert le 2026-09-30**, arbitrage de floSa. Stocker, distribuer, chiffrer et
  faire tourner les **secrets** d'un système (mots de passe de service, clés d'API, clés de
  chiffrement, certificats) : coffre à secrets, chiffrement de fichiers versionnables. Rangé sous
  `security/` et non sous `database/*` bien que D3 (stocker et interroger) passe avant D9 : un coffre
  n'est pas un SGBD, on n'y range pas de données mais de quoi ouvrir les autres. Distinct de
  `security/auth` (prouver **qui** appelle : fournisseurs d'identité, jetons) et de `devtools/config`
  (charger une configuration applicative, secrète ou non : python-dotenv, Pydantic Settings — qui
  lisent un secret sans le garder).
- `security/analyse` — **ouvert le 2026-09-30**, arbitrage de floSa. Examiner **son propre** code, ses
  dépendances, ses images de conteneurs et ses dépôts avant livraison, pour y trouver un composant
  vulnérable, une faille dans le code ou un secret exposé, et tenir l'inventaire de ce qu'on livre
  (scanners de vulnérabilités, détection de secrets dans le code et l'historique Git, analyse
  statique, suivi de SBOM : [[Trivy]], [[Grype]], [[Gitleaks]], [[Semgrep]], [[Dependency-Track]]).
  Rangé sous `security/` par D9, et non sous `devtools/*` bien que D11 (fabriquer du logiciel)
  semble l'appeler : ces outils ne fabriquent rien, ils jugent ce qui a été fabriqué. Distinct de
  `security/secrets` (**stocker**, distribuer et faire tourner un secret : le coffre et le fichier
  chiffré — détecter un secret déjà fuité dans un dépôt, c'est de l'analyse), de `security/recon`
  (inspecter une cible **depuis l'extérieur**, sans accès à son code : Web-Check) et de
  `security/ia` (la surface d'attaque des systèmes à modèle : les scanners d'injection de prompt
  ou de robustesse d'un LLM en relèvent, pas les scanners de dépendances d'une application qui
  en embarque un). Distinct aussi de `network/analyse` (le trafic, pas le code).
- `network/analyse` — observation et analyse du **trafic** (qui parle à qui, ports, protocoles,
  volumes, alertes). Distinct d'`observability/supervision`, qui instrumente des machines et des
  applications *depuis l'intérieur*.
- `network/transfert` — transfert de fichiers de machine à machine (chiffrement, relais, reprise).
- `network/acces-distant` — **atteindre** une machine ou un service depuis un autre réseau : VPN,
  réseau maillé, tunnel inverse à travers un NAT. Distinct de `web/proxy` (exposer une application au
  public) et de `network/transfert` (déplacer un fichier).
- `security/recon` — reconnaissance d'une cible **depuis l'extérieur**, sans accès privilégié
  (DNS, TLS, en-têtes, technologies détectées), et **renseignement en sources ouvertes** :
  l'ancienne distinction `recon` / `osint` ne portait aucune conséquence, les deux valeurs sont
  fusionnées. Distinct de `security/ia`, qui porte la surface d'attaque des systèmes IA.
- `security/ia` — **ouvert au lot 4.** Surface d'attaque des systèmes qui embarquent un
  modèle, et défenses : injection de prompt directe et indirecte, contournement de
  l'alignement, garde-fous d'entrée et de sortie, agence excessive des outils. Rangé sous
  `security/` et non sous `llm/` bien que D1 semble l'appeler, par arbitrage de floSa du
  2026-09-05 : ces pages portaient `concept/ai` et non `concept/llm` — la famille large
  était déjà un choix — et **la sécurité est une pratique qui traverse les modèles**, pas
  un sous-sujet de l'IA générative. Distinct de `security/recon` (inspecter une cible du
  dehors) et de `llm/observabilite` (mesurer ce qui est envoyé au modèle, sans jugement de
  sécurité).
- `devops/conteneur` — **frontière élargie le 2026-10-01**, arbitrage de floSa, au **registre
  d'images** : le moteur (Docker, Podman), la pile d'une machine (Docker Compose), l'orchestrateur
  (Kubernetes, k3s), le chart (Helm) **et l'endroit où l'image est stockée et distribuée**
  ([[Harbor]], [[Zot]]). Aucune valeur n'avait le registre pour sujet ; celle-ci est la plus
  proche, et `storage/*` (stockage brut d'objets) n'est pas le sujet d'un registre, qui range des
  images adressées par empreinte avec des droits d'accès. Le registre **intégré à une forge**
  (celui de [[GitLab CE]] ou de [[Forgejo]]) reste dans la fiche de la forge. Distinct de
  `devops/infrastructure`, qui décrit la machine, pas ce qu'elle exécute.
- `devops/infrastructure` — **ouvert le 2026-10-01**, arbitrage de floSa. **Décrire et reproduire**
  un serveur ou un parc dans des fichiers versionnés : gestion de configuration ([[Ansible]]),
  provisionnement avec un état ([[OpenTofu]]). Rangé sous `devops/` par D10 (déployer du logiciel en
  production), et non sous `devops/ci` bien que ces outils s'exécutent souvent dans un pipeline :
  `ci` héberge le code et exécute ce qui le construit, `infrastructure` décrit ce qui l'accueille.
  Distinct de `devops/conteneur` (exécuter, orchestrer et héberger des images : un conteneur est
  la charge, pas la machine), de `security/secrets` (stocker et chiffrer les secrets que ces fichiers
  référencent) et de `devtools/config` (configuration **applicative**, pas celle d'un serveur).
  Libellé du dossier : « Infrastructure as code ». Sous le seuil de promotion à l'ouverture : les pages
  restent dans `DevOps/`.
- `devops/sauvegarde` — **ouvert le 2026-12-24**, accord de floSa. Copier des données ou une machine
  pour les **retrouver** après une panne, une erreur ou une attaque : règles de copie, versions, copie
  hors ligne, test de restauration, et les outils qui le font. Rangé sous `devops/` par D10
  (l'exploitation), et non sous `storage/` : D6 vise ce qui **fournit** du stockage, et une seconde
  valeur sous `storage/` aurait déplacé les 14 pages de `Stockage/`. Distinct de `storage/objet`
  (l'endroit où une copie peut atterrir), de `data/fiabilite` (versionner un jeu de données pour
  rejouer un traitement) et de `devops/infrastructure` (reconstruire une machine depuis des fichiers,
  sans ses données). Libellé du dossier : « Sauvegarde et restauration », sous le seuil de promotion à
  l'ouverture : les pages restent dans `DevOps/`.
- `observability/supervision` — surveiller du logiciel **déployé** : métriques, journaux, état
  des machines et des conteneurs, tableaux de bord, alertes. L'ancien découpage
  `log` / `metric` / `trace` / `infra` n'a jamais dépassé une page par valeur ; il est fusionné.
  Distinct de `ml/monitoring` (dérive de modèle).
- `ml/monitoring` — **promu le 2026-09-30** en dossier « Monitoring de modèles » (5 pages pesantes : Evidently, NannyML, Deepchecks et les notions « Data drift » et « Monitoring de modèle en production »). Dérive de données et de concept, estimation de performance sans vérité terrain, suites de tests de validation avant déploiement. Distinct de `observability/supervision` (le logiciel déployé) et de `llm/observabilite` (les appels à un LLM).
- `ml/hyperopt` — **promu le 2026-10-02 sur arbitrage de floSa** en dossier « Recherche d'hyperparamètres » (5 pages pesantes : Hyperopt, Optuna, Ray Tune et les notions « Optimisation d'hyperparamètres » et « Optimisation bayésienne »). Chercher des hyperparamètres, même si le moteur d'exécution est distribué (D-R5). Le libellé ne reprend pas « Optimisation d'hyperparamètres », nom de la notion. Distinct de `math/optimisation` (minimiser une fonction connue).
- `devtools/client-api` — clients d'API : composer, envoyer et tester des requêtes
  HTTP/REST/GraphQL/gRPC, gérer collections et environnements. Distinct de `devtools/test`
  (frameworks de test de code, type pytest).
- `devtools/qualite` — contrôler du code Python **sans l'exécuter**, ou avant qu'il n'entre dans
  l'historique : lint, formatage, vérification statique de types, hooks de pré-commit. Promu le
  2026-10-01 en dossier « Qualité du code » (5 pages pesantes). Distinct de `devtools/test`
  (exécuter le code pour constater son comportement : pytest, Hypothesis), de `security/analyse`
  (analyse statique orientée vulnérabilités et secrets : Semgrep, Gitleaks) et de
  `devtools/validation` (valider des données à l'exécution, pas du code).
- `devtools/projet` — **conduire un projet de développement** : cycle de vie, spécification, backlog,
  décisions d'architecture (ADR, C4), fichiers de contexte pour agents, revue et « terminé »,
  versions et changelog, mesure. Ouvert le 2026-10-07 (lot 17), promu d'emblée en dossier
  « Gestion de projet » (13 notions). Règle D-R13 : la méthode reste ici même si elle suppose un
  agent. Distinct de `llm/agent-de-code` (l'agent lui-même), de `devtools/qualite` et
  `devtools/test` (le code), de `devops/*` (le déploiement) et de `devtools/documentation`.
- `devtools/documentation` — **documenter un projet logiciel** : écrire la documentation dans le
  dépôt, la structurer, la générer depuis le code ou des fichiers texte, la publier. Ouvert le
  2026-10-07 (lot 17), sous le seuil à l'ouverture (une page : la notion « Diátaxis et
  docs-as-code ») ; libellé « Documentation technique ». Distinct de `devtools/projet` (conduire le
  projet), de `docs/*` (document hors dépôt de code : PDF, capture web) et de `design/diagramme`.
- `devtools/annuaire-standard` — les **annuaires et spécifications ouvertes** de l'écosystème des
  agents de code : le format d'un fichier que l'agent lit (AGENTS.md, SKILL.md) et le dépôt qui
  catalogue des skills. Ouvert le 2026-10-07 (lot 23), sous le seuil à l'ouverture (3 pages) ;
  libellé « Annuaires et standards », le dossier n'apparaît qu'à 5 pages pesantes. Règle D-R14.
  Distinct de `llm/agent-de-code` (l'agent et les jeux de skills qu'on installe), de `llm/agents`
  (le mécanisme des skills), de `devtools/projet` (la méthode) et de `public-apis` (`web/api`).
- `docs/capture` — **capture de contenu** externe vers un format texte réutilisable : page web ou
  document converti en Markdown, à l'unité, par un geste manuel. Distinct de `data/scraping`
  (extraction programmatique et à l'échelle).
- `media/ingestion` — ingestion et traitement de médias (vidéo, audio, image) pour donner à un
  assistant IA un **input** multimodal : téléchargement, extraction de frames, transcription.
  Distinct de `media/video` (montage, production, lecture — le média est la finalité) et de
  `signal/*` (traitement du signal comme objet d'étude).

### Les 20 préfixes de tête et leur dossier

Un préfixe = un **dossier de domaine** à la racine, portant une page hub à son nom. Le libellé
vient de la table `CAT_LABEL` de `AI/scripts/build_mocs.py`, dont `DOM_LABEL` de
`AI/scripts/arbo.py` est la copie conforme — c'est cette table qui **dérive le chemin** d'une
page depuis sa `categorie:`. Un préfixe sans libellé sort en anglais capitalisé : **ajouter le
libellé dans les deux tables en même temps que le préfixe**, sinon la dérivation échoue.

`MOC/Categories/` portait ces hubs jusqu'au lot 3 ; le dossier est vide depuis, et les hubs
sont descendus dans l'arbre.

| Préfixe | Dossier de domaine | Portée |
|---------|----------------------|--------|
| `ml` | Machine Learning | entraîner, servir, suivre, expliquer un modèle |
| `llm` | LLM & IA générative | tout ce qui a besoin d'un LLM pour fonctionner |
| `database` | Bases de données | stocker et interroger de façon persistante |
| `data` | Data & pipelines | déplacer et transformer de la donnée pour une machine |
| `devtools` | Outils de développement | fabriquer du logiciel : écrire, tester, configurer, packager |
| `stats` | Statistiques & inférence | inférence, bayésien, exploratoire, causal, probabilité, expérimentation |
| `compute` | Calcul distribué | capacité de calcul : distribué, GPU, à la demande |
| `design` | Design & diagrammes | dessin pour un humain : schémas, interfaces |
| `storage` | Stockage | stockage brut d'objets |
| `web` | Web & API | exposer une application par HTTP |
| `automation` | Automatisation no-code | connecter des applications sans code |
| `media` | Médias | vidéo, audio, image pour un humain |
| `ui` | Interfaces & apps data | interfaces data et démos de modèle |
| `observability` | Observabilité | surveiller du logiciel déployé |
| `security` | Sécurité | sécurité et renseignement, y compris la surface d'attaque des systèmes IA |
| `signal` | Signal & audio | traitement du signal, audio |
| `network` | Réseau | ce qui circule entre machines |
| `devops` | DevOps | déployer du logiciel en production |
| `docs` | Documents | produire un document pour un humain |
| `math` | Mathématiques | les quatre socles : algèbre linéaire, optimisation, théorie de l'information, théorie de l'apprentissage |

## Notions (`role: notion`) — `concept/*`, vocabulaire CLOS le 2026-09-05

**Il n'y a plus de bloc de code ici, et c'est le point d'arrivée du lot 4.** Une notion se
range désormais par son **domaine**, sur exactement le même vocabulaire que les briques : le
bloc `domaine` de la section précédente est le seul qui existe. Le fence `concept/{…}` a été
retiré le jour où sa dernière valeur s'est vidée, et la règle qui l'a fait retirer valait pour
chacune des onze : **une valeur est retirée dès que plus aucune page ne la porte**, parce que
la laisser — même vide — autoriserait une rechute silencieuse, `check_brain` acceptant encore
tout ce que ce document énumère.

La liste ci-dessous est donc un **journal**, plus un vocabulaire : elle dit quand chaque valeur
est morte et où sont parties ses pages.

- `stats` — retiré le 2026-09-05, 37 notions descendues dans « Statistiques & inférence/ ».
- `math` — retiré le 2026-09-05, 26 notions descendues dans « Mathématiques/ ».
- `signal` — retiré le 2026-09-05, 5 notions descendues dans « Signal & audio/ ».
- `ai` — retiré le 2026-09-05, 4 notions descendues dans « Sécurité/ ».
- `data` — retiré le 2026-09-05, en deux temps : 8 notions descendues dans
  « Data & pipelines/ », puis les 5 dernières dans « Bases de données/ » (`ORM`,
  `Migrations de schéma`, `Bases de données vectorielles`, `Index ANN — internes`) et
  « Outils de développement/ » (`Notebooks-as-code`). L'exception écrite ici le
  2026-09-05 — « la valeur reste tant que ces 5 ne sont pas rangées » — est levée : elles
  le sont. Le passage s'est fait **par domaine d'accueil** et non par famille d'origine,
  comme la remontée 15 le suggérait pour les résidus.
- `devops` — retiré le 2026-09-05, et il n'a **jamais** porté de page : l'audit du
  2026-09-02 le listait déjà parmi les 26 valeurs « déclarées mais jamais utilisées ».
  La règle ci-dessus le vise autant qu'une valeur vidée par un lot — une valeur sans page
  autorise une rechute silencieuse, qu'elle ait été vidée ou qu'elle soit née vide.
  L'hypothèse « emplacement réservé » venait de `Documentation/perso/reservoir-v1.md`, qui
  envoie « MLOps & monitoring » vers `concept/ml` **ou** `concept/devops` ; elle ne tient
  pas, parce que le réservoir v1 est hors du vault et que le jour où l'une de ses pages
  reviendra, elle se rangera par son **domaine** comme tout le reste — `ml/monitoring` pour
  la dérive de modèle, `devops/*` pour le déploiement — et non sur un vocabulaire de
  galaxie qui n'existe plus.
- `llm` — retiré le 2026-09-05, 55 notions descendues dans « LLM & IA générative/ » et
  1 dans « Sécurité/ » (`Sandboxing de code généré`). Trois valeurs ouvertes
  (`llm/modele`, `llm/prompt`, `llm/protocole`), une retirée (`llm/mcp`, remplacée),
  six sous-dossiers créés dans le domaine et un dans « Sécurité ».

- `rl` — retiré le 2026-09-05, 17 notions descendues dans
  « Machine Learning/Apprentissage par renforcement/ ». **Aucune valeur ouverte, aucun
  sous-dossier créé, aucun libellé à trancher** — première famille du lot 4 dans ce cas :
  `ml/rl` existait depuis la v2, son dossier depuis le lot 3. Le sous-domaine passe de 6 à
  23 pages sans changer l'ensemble des promotions du vault (42 avant, 42 après).

- `ts` — retiré le 2026-09-05, 13 notions descendues dans
  « Machine Learning/Séries temporelles/ ». Comme `rl` : aucune valeur ouverte, aucun
  sous-dossier créé. Le sous-domaine passe de 7 à 20 pages, promotions du vault
  inchangées (42 avant, 42 après).

- `dl` — retiré le 2026-09-05, 52 notions réparties sur **quatre** valeurs et non une :
  29 en `ml/apprentissage-profond`, 17 en `ml/vision`, 5 en `ml/interpretabilite` et 1 en
  `llm/modele` (`Vision Language Models`). C'est la famille dont la projection
  `concept/<sub>` -> `<dom>/<sub>` était la plus fausse, et la remontée 20 du lot 3
  l'annonçait : la moitié des `concept/dl` décrit des **tâches de vision**, pas des socles
  d'entraînement. **Aucune valeur ouverte, aucun sous-dossier créé, aucun libellé à
  trancher** — les trois dossiers d'accueil existaient depuis le lot 3, et l'ensemble des
  promotions du domaine est identique avant et après (9 et 9). `MOC/Concepts/Deep learning`
  est morte avec la famille, sur la double mesure de la remontée 18, et sa suppression a
  cassé trois wikilinks qui la visaient — réparés vers le hub homonyme, sans changer un
  caractère du texte affiché.

- `ml` — **retiré le 2026-09-05, et c'est la dernière : le vocabulaire `concept/*` n'existe
  plus.** 67 notions, dont 66 restent dans « Machine Learning/ » et une part en
  « Data & pipelines/ » (`EDA automatisée & profiling` -> `data/eda`). **Aucune valeur
  ouverte** — les 67 tombent toutes dans le vocabulaire existant — mais **trois valeurs
  élargies** (`ml/socle`, `ml/eval`, `ml/non-supervise`, cf. leurs frontières ci-dessus) et
  **trois sous-dossiers promus** : « Socle » (2 -> 20), « Évaluation de modèles » (2 -> 10),
  « Non supervisé » (4 -> 22). Le domaine passe de 173 à 240 pages et de 9 à 12
  sous-dossiers, en gardant 17 pages à son niveau. Une page a changé de domaine dans
  l'autre sens : `Manifold learning` quitte `stats/exploratoire` pour `ml/non-supervise`,
  arbitrage laissé ouvert par le pilote et tranché ici. `MOC/Concepts/Machine learning
  (notions)` est morte avec la famille, et `MOC/Concepts/` avec elle.

- `nlp` — retiré le 2026-09-05, 7 notions descendues dans « Machine Learning/NLP/ ».
  Aucune valeur ouverte, aucun sous-dossier créé ; le sous-domaine passe de 6 à 13 pages.
  `MOC/Concepts/NLP (notions)` est morte avec la famille, sur la double mesure de la
  remontée 18 (0 page perdant sa seule porte R7, et `build_mocs.py` ne la régénère plus).

Il n'en reste aucune : la liste ci-dessus est close, et le journal complet.

## Skills perso (`categorie: skill/<sous-domaine>`)

> Réservé aux **skills / extensions** liés à la pratique perso (Claude Code, Obsidian, MCP). Les **outils techniques** (clients GUI, CLI, BDD, frameworks) ne sont PAS ici — ils portent un domaine de l'arbre (cf. *Outils Dev* ci-dessus). `skill/*` n'est pas un domaine : `arbo.DOM_RATTACHE` le range dans « Outils de développement », arbitrage du 2026-09-04.

```
skill/{documents, dev-flow, code-quality, knowledge, data, meta}
```

- `documents` — manipulation PDF, XLSX, DOCX, PPTX
- `dev-flow` — bootstrap, init, package mgmt, API SDK, GitHub
- `code-quality` — review, security, lint, refactor
- `knowledge` — Obsidian, scraping, ingestion de contenu
- `data` — accès DB, query, exploration (skills / connecteurs)
- `meta` — skills sur les skills (creator, eval, debug)

## Champ `domaines:`

Vocabulaire des grandes thématiques transverses → cf. [[themes]] (`data-sci`, `data-eng`, `mlops`, `ml-eng`, `ai-eng`).
