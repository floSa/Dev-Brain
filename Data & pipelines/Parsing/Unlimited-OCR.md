---
role: brique
nom: Unlimited-OCR
alias: [Unlimited OCR, Unlimited OCR 2, Unlimited-OCR-2, baidu Unlimited-OCR]
pitch: "Modèle vision-langage OCR de Baidu (environ 3,3 milliards de paramètres pour la version 2) qui lit toutes les pages d'un long document en une seule requête, en gardant un coût d'attention borné ; code et poids MIT, GPU NVIDIA."
categorie: data/parsing
famille: modele
domaines: [data-eng, ai-eng]
licence_type: open-source
maturite: beta
langage: Python
alternatives: ["[[olmOCR]]", "[[Surya]]"]
complements: []
tags: [ocr, document-parsing, pdf, vision-language, gpu, self-hosted]
url_docs: https://huggingface.co/baidu/Unlimited-OCR-2
url_repo: https://github.com/baidu/Unlimited-OCR
---

# Unlimited-OCR

<!-- AUTO:BANDEAU:START -->
<!-- AUTO:BANDEAU:END -->

## Définition

Modèle OCR de **Baidu** qui transcrit un document de nombreuses pages en **une seule requête**,
au lieu de le découper page par page : le modèle peut ainsi raccorder ce qui passe d'une page à
l'autre. La première version (juin 2026) part de DeepSeek-OCR et remplace l'attention du décodeur
par une fenêtre glissante avec références (R-SWA), qui garde le cache de clés-valeurs constant.
La version 2 (octobre 2026) borne en plus le nombre de jetons d'image consultés (SR-SWA), pour des
documents de centaines de pages. C'est un VLM : il peut **réécrire** ce qu'il lit.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Long document à lire d'un bloc, avec des tableaux ou paragraphes qui enjambent les pages | Pas de GPU NVIDIA : les chemins documentés passent par CUDA |
| Poids et code sous MIT, à héberger chez soi | Lecture littérale exigée : un VLM peut réécrire ce qu'il lit |
| Serveur SGLang avec API compatible OpenAI pour traiter en lot | Pile figée et pointue : versions précises de PyTorch et Transformers, roue SGLang fournie par le dépôt |
| | Projet jeune, sans version publiée sur GitHub, passé en version 2 quatre mois après la première |

## Mise en œuvre

- Installation — dépendances épinglées par le README (`torch`, `transformers`), ou environnement Python 3.10 avec la roue SGLang du dossier `wheel/`
- Point d'entrée — `model.infer_multi(...)` avec Transformers (`trust_remote_code=True`), ou `python -m sglang.launch_server --model-path baidu/Unlimited-OCR-2`
- Prérequis — GPU NVIDIA ; l'éditeur teste sur un A800 de 80 Go et ne publie pas de minimum
- Exécution — en local : Transformers pour essayer, SGLang pour servir
- Coût — gratuit (MIT) ; une offre hébergée existe sur Baidu AI Cloud

## Écosystème

### Alternatives

- [[olmOCR]] — Toolkit d'Ai2 qui convertit PDF et images en Markdown avec un modèle vision-langage de 7 milliards de paramètres affiné pour l'OCR : tableaux, équations et ordre de lecture, traitement en lot sur GPU via vLLM ; code et poids Apache 2.0, GPU obligatoire. — travaille page par page.
- [[Surya]] — Boîte à outils OCR de Datalab à base d'un modèle vision-langage de 650 millions de paramètres : texte, mise en page avec ordre de lecture et tableaux d'une page en plus de 90 langues ; code Apache-2.0, poids sous OpenRAIL-M modifiée (gratuit sous 5 M$ de revenu ou de financement), servi par vLLM ou llama.cpp.

## Ressources

- Dépôt — https://github.com/baidu/Unlimited-OCR
- Documentation — https://huggingface.co/baidu/Unlimited-OCR-2
- Papier — https://arxiv.org/abs/2606.23050 (Unlimited OCR Works, Baidu, 2026)
- Papier — https://arxiv.org/abs/2610.39308 (Unlimited OCR Works 2, Baidu, 2026)

## Voir aussi

- [[Parsing]] — le hub du dossier
- [[OCR classique vs modèles vision-langage pour documents]] — quand un modèle vision-langage, et comment il échoue
- [[OCR]] — la notion de base
- [[Comparatif - Parsing de documents]] — ce qui départage les outils du dossier
