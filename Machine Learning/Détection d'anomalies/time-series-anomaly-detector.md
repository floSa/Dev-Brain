---
role: brique
nom: time-series-anomaly-detector
alias: [microsoft/anomaly-detector, anomaly_detector, Microsoft Anomaly Detector open source, MVAD UVAD]
pitch: "Bibliothèque Python open source de Microsoft, issue des algorithmes du service Azure AI Anomaly Detector — détecteurs univariés (résidu spectral, ESD, z-score) et détecteur multivarié à attention sur graphe, exécutés en local ; dépôt archivé et retiré avec le service, plus maintenu."
categorie: ml/anomalie
famille: paquet
licence_type: open-source
maturite: deprecated
langage: Python
alternatives: ["[[aeon]]", "[[Orion]]"]
complements: []
tags: [timeseries, multivariate, deep-learning, thresholding]
url_docs: 
url_repo: https://github.com/microsoft/anomaly-detector
---

# time-series-anomaly-detector

<!-- AUTO:BANDEAU:START -->
> Bibliothèque Python open source de Microsoft, issue des algorithmes du service Azure AI Anomaly Detector — détecteurs univariés (résidu spectral, ESD, z-score) et détecteur multivarié à attention sur graphe, exécutés en local ; dépôt archivé et retiré avec le service, plus maintenu.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Librairie Python | open-source | en bibliothèque, rien à héberger | deprecated | dépôt archivé · 2026-12-09 |
<!-- AUTO:BANDEAU:END -->

## Définition

Paquet PyPI `time-series-anomaly-detector` (dépôt `microsoft/anomaly-detector`, module
Python `anomaly_detector`). Microsoft y a publié les algorithmes qui servaient le service
managé Azure AI Anomaly Detector. Deux familles : un détecteur **univarié**
(`UnivariateAnomalyDetector`, avec des variantes sur série entière ou sur dernier point, un
modèle à résidu spectral, un filtre ESD, un z-score, une détection de période) et un
détecteur **multivarié** (`MultivariateAnomalyDetector`, réseau à attention sur graphe
entraîné sous PyTorch, selon l'arXiv 2009.02040). Tout s'exécute en local : le code ne
contient aucun appel au service Azure, et le dépôt ne mentionne Azure que dans son fichier
`SECURITY.md`. L'interface reprend celle de l'API REST (granularité, période, codes
d'erreur, bornes de longueur de série). À ne pas confondre avec `microsoft/anomalydetector`,
dépôt distinct et plus ancien, qui ne porte que le code SR-CNN (dernier push en 2022).

**Abandonnée** : le dépôt est archivé et son README le dit « retired », le service Azure
ayant été arrêté le 2026-10-01. **Où aller** : [[aeon]] pour une bibliothèque de production
maintenue ; [[Orion]] pour des détecteurs profonds, au statut encore expérimental. Aucun des
deux ne reprend à l'identique le détecteur à attention sur graphe de Microsoft.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Un projet dépend du service Azure retiré et a besoin des mêmes algorithmes en local, le temps de migrer | **Tout nouveau projet** : dépôt archivé, plus de correctif → [[aeon]] ou [[Orion]] |
| | Aucune documentation hors README : l'usage se lit dans le code et dans `anomaly-detector-sample-code.ipynb` |
| Détection multivariée sur des signaux de machine (jusqu'à 300 signaux dans le service, d'après sa documentation ; limite de la bibliothèque non vérifiée) avec un modèle à attention sur graphe | Pas un remplacement terme à terme : l'hébergement, la mise à l'échelle et l'authentification de l'API disparaissent, il faut les rebâtir |
| Séries de métriques avec saisonnalité : détection de période, bornes attendues, marges | Dépendances serrées : NumPy <2, pandas ≤2.2.3, SciPy <1.13, Python 3.10 à 3.12 ; PyTorch et MLflow sont tirés d'office |
| | Tester plusieurs détecteurs sur des séries labellisées → [[Orion]], [[DeepOD]] ou [[TSB-AD]] |
| | Une solution managée sans code reste voulue : l'offre de Microsoft est désormais dans Fabric (Real-Time Intelligence, en préversion), qui suppose une capacité Fabric |

## Mise en œuvre

- Installation — `uv add time-series-anomaly-detector` (extension Cython compilée ; roues publiées pour Python 3.10 à 3.12, Linux x86_64 et Windows seulement — ailleurs, compilation depuis les sources)
- Point d'entrée — API Python `anomaly_detector.UnivariateAnomalyDetector`, `EntireAnomalyDetector`, `LatestAnomalyDetector`, `MultivariateAnomalyDetector` ; le multivarié s'entraîne par `fit` puis s'interroge par `predict`
- Prérequis — Python ≥3.10 ; PyTorch et MLflow pour le multivarié ; aucun compte ni clé Azure
- Exécution — local, CPU ou GPU selon PyTorch ; le détecteur univarié valide 12 à 8 640 points par appel
- Coût — gratuit, MIT ; aucune infrastructure côté cœur

## Écosystème

### Alternatives

- [[aeon]] — Boîte à outils Python compatible scikit-learn pour l'apprentissage sur séries temporelles — classification, régression, clustering, prévision, segmentation et anomalies ; son module d'anomalies est modeste (une quinzaine de détecteurs fenêtrés ou à distance, aucun réseau profond) : l'intérêt est de rester dans la même API que le reste.
- [[Orion]] — Bibliothèque Python du Data to AI Lab (MIT) de détection d'anomalies non supervisée sur séries temporelles — pipelines « vérifiés » prêts à l'emploi (AER, TadGAN, LSTM à seuil dynamique, autoencodeurs, matrix profile…), benchmark intégré, statut officiel pre-alpha.
- Azure AI Anomaly Detector — service managé Microsoft retiré le 2026-10-01, sans fiche dans le brain (hors périmètre : propriétaire).

## Ressources

- Dépôt — README, exemple, tests : https://github.com/microsoft/anomaly-detector (archivé)
- Dépôt — paquet PyPI : https://pypi.org/project/time-series-anomaly-detector/
- Papier — Réseau à attention sur graphe (Zhao et al., ICDM 2020) : https://arxiv.org/abs/2009.02040
- Papier — SR-CNN, « Time-Series Anomaly Detection Service at Microsoft » (Ren et al., KDD 2019) : https://arxiv.org/abs/1906.03821
- Article — Annonce du retrait du service : https://learn.microsoft.com/en-us/azure/ai-services/anomaly-detector/overview

## Voir aussi

- [[Anomalies multivariées par apprentissage profond]] — la notion de son détecteur à attention sur graphe
- [[Time series anomaly detection]] — la notion du dossier qu'il outille
- [[Score et seuil d'alerte]] — comment passer d'un score à une alerte (sévérité, seuil dynamique)
- [[Maintenance prédictive et RUL]] — l'usage cité par Microsoft pour le détecteur multivarié
- [[Comparatif - Détection d'anomalies en séries temporelles]] — ce qui le départage des autres bibliothèques
- [[Évaluer une détection d'anomalies]] — les métriques pour juger ses détections
