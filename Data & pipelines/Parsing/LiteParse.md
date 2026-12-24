---
role: brique
nom: LiteParse
alias: [liteparse, run-llama/liteparse]
pitch: "Parseur de documents local de LlamaIndex (Apache-2.0, cœur Rust) : texte positionné, Markdown et JSON à boîtes englobantes depuis PDF, Office et images, OCR sélectif sur CPU ; liaisons Python, Node et WASM."
categorie: data/parsing
famille: paquet
licence_type: open-source
maturite: production
langage: Rust
alternatives: ["[[LlamaParse]]", "[[Docling]]", "[[pdf-inspector]]"]
complements: []
tags: [document-parsing, pdf, ocr, rag]
url_docs: https://developers.llamaindex.ai/liteparse/
url_repo: https://github.com/run-llama/liteparse
---

# LiteParse

<!-- AUTO:BANDEAU:START -->
> Parseur de documents local de LlamaIndex (Apache-2.0, cœur Rust) : texte positionné, Markdown et JSON à boîtes englobantes depuis PDF, Office et images, OCR sélectif sur CPU ; liaisons Python, Node et WASM.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Librairie Rust | open-source | en bibliothèque, rien à héberger | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Outil autonome de parsing de documents publié par LlamaIndex, distinct du service cloud
[[LlamaParse]] : tout tourne sur la machine, sans appel à un LLM. Un cœur Rust extrait le texte
des PDF avec PDFium, reconstruit la mise en page sur une grille et rend du texte, du Markdown ou
du JSON avec boîtes englobantes ; il produit aussi des captures de pages pour un agent. Les
formats Office passent d'abord par LibreOffice. L'OCR n'est appliqué qu'aux pages qui en ont
besoin : Tesseract embarqué par défaut, un serveur HTTP (EasyOCR, PaddleOCR ou autre) au choix,
ou les petits modèles maison **OCRia-nano**, facultatifs, sur processeur seul. Une détection de
complexité permet de trier les documents avant de les parser.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Alimenter un RAG ou un agent en texte positionné, sans GPU et sans que les documents sortent | Tableaux denses, multi-colonnes, graphiques, manuscrit ou scans difficiles : le README renvoie lui-même vers [[LlamaParse]] |
| Gros volumes de PDF numériques à traiter vite | Formules mathématiques sur des pages scannées : non reconnues, même avec OCRia-nano |
| Même moteur depuis Python, Node, Rust ou le navigateur | Extraire les données d'un graphique : le score du banc de l'éditeur sur cette catégorie est proche de zéro |
| Citer la source exacte d'un passage grâce aux boîtes englobantes | Se fier aux classements publiés : les bancs sont exécutés par l'éditeur |

## Mise en œuvre

- Installation — `pip install liteparse`, `npm i -g @llamaindex/liteparse` ou `cargo install liteparse`
- Point d'entrée — la commande `lit` (`lit parse`), ou la bibliothèque ; un skill d'agent est aussi fourni
- Prérequis — LibreOffice pour les formats Office ; `lit models pull ocria-nano` pour les modèles OCR de l'éditeur
- Exécution — en local, sur CPU ; un mode à processus ouvriers parallélise et coupe un parse trop long
- Coût — gratuit, Apache-2.0

## Écosystème

### Alternatives

- [[LlamaParse]] — Service managé de parsing de documents (LlamaCloud) : extraction agentique par LLM des PDF complexes, tableaux et schémas vers du Markdown propre prêt pour le RAG ; API à crédits, non open-source. — le service cloud du même éditeur, payant en crédits.
- [[Docling]] — Bibliothèque de conversion de documents d'IBM Research : compréhension fine de la mise en page et des tableaux (PDF, DOCX, PPTX…), export Markdown / HTML / JSON et intégrations gen AI ; modèles légers exécutables en local.
- [[pdf-inspector]] — Bibliothèque et CLI Rust qui classent un PDF (texte natif, scanné, mixte) en quelques dizaines de millisecondes et en extraient le texte positionné vers du Markdown, pour ne router vers l'OCR que les pages qui en ont besoin ; bindings Python, Node et WASM.

## Ressources

- Documentation — https://developers.llamaindex.ai/liteparse/
- Dépôt — https://github.com/run-llama/liteparse

## Voir aussi

- [[Parsing]] — le hub du dossier
- [[Comparatif - Parsing de documents]] — ce qui départage les outils du dossier
- [[Couche de texte d'un PDF contre OCR]] — la notion : quand lire le texte natif, quand passer par l'OCR
