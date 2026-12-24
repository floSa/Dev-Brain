---
name: consulter-brain
description: |
  À lancer EN PREMIER, avant tout grep dans les projets et toute recherche web, dès qu'il faut
  choisir ou comparer un outil, une librairie, un service ou une architecture : « quel outil pour
  X », « qu'est-ce que je devrais prendre », « est-ce que j'utilise déjà Y dans mes projets »,
  « que dit le brain sur Z ». Une commande interroge le DevBrain (1 200 fiches : outils, notions,
  comparatifs, pièges vécus) et liste les projets qui utilisent déjà chaque outil. Sert aussi après
  un bug causé par un outil et résolu : « note ce piège », « retiens ça ». Cadrer tout un projet :
  planifier-projet. Écrire une fiche : enrichir-brain.
---

# consulter-brain

Un script, bibliothèque standard seulement. Remplacer `S` par le dossier de ce fichier.
Sous Windows, `python` au lieu de `python3`.

```bash
python3 S/scripts/brain.py chercher "chunking RAG" [--role comparatif] [--max 5]
python3 S/scripts/brain.py voir Chroma [--section "Mise en œuvre"] [--entier]
python3 S/scripts/brain.py projets Chroma      # quels dépôts de floSa l'utilisent déjà
python3 S/scripts/brain.py retours [Chroma]    # pièges notés, pas encore rangés dans une fiche
```

DevBrain introuvable : demander son chemin, puis `--vault <chemin>` ou `DEVBRAIN_PATH`.

## Consulter

1. **Traduire la demande en 2 à 4 termes techniques** avant de chercher, français ou anglais.
   « Mon agent oublie tout » → `"mémoire long terme agent"`. Mesuré sur 100 questions écrites à
   l'aveugle : la bonne page est dans les cinq premières 50 fois sur 50 en termes techniques,
   27 fois sur 50 avec la phrase telle quelle. La ligne « Compris aussi comme » montre comment
   le script a traduit une phrase courante : si elle est à côté, reformuler.
2. Rien de pertinent : un second essai avec d'autres mots. Toujours rien : le dire, et marquer
   la réponse **hors DevBrain**. Ne jamais présenter une connaissance générale comme venant du brain.
3. Pour un choix, ouvrir d'abord le **comparatif** s'il en sort un, puis 2 ou 3 fiches au plus avec `voir`.
4. Répondre court : le choix, la raison, la page citée. Signaler un outil **déjà dans ses
   projets** : à qualité égale, il passe devant. Ne pas proposer un outil `DÉPRÉCIÉ` sans le dire.

Une façon de parler courante qui rate sa page : la signaler ; elle s'ajoute, dans le vault, en une
ligne de `scripts/lexique.txt` (mode d'emploi en tête du fichier).

Ne pas charger `AI/index/brain-index.json` ni `liens.md` : 1 Mo chacun. Le script les lit à ta place.

## Retenir un piège

Quand un bug venait d'un outil et qu'il est résolu, avec une cause **vérifiée** : montrer la
ligne à l'utilisateur, puis la noter dès qu'il est d'accord ou s'il l'a demandé.

```bash
python3 S/scripts/brain.py noter --brique Chroma --projet Mon-Projet \
  --symptome "collection vide après redémarrage du conteneur" \
  --correctif "monter un volume sur /data" --source documentation/journal.md --pousser
```

- Une ligne qui servira à un autre projet. Pas une faute de frappe, pas un bug du projet lui-même.
- Bug entre deux outils : le noter une fois, sous celui qui porte le correctif.
- **Le DevBrain est public.** Ni client, ni secret, ni adresse, ni chemin personnel. Le script
  bloque les cas évidents ; relire reste obligatoire.
- Le script écrit un fichier dans `AI/retours/`. `entretenir-brain` le range ensuite dans la fiche.

## Ne jamais

Écrire ailleurs dans le DevBrain depuis un projet. Une fiche à créer ou corriger se propose,
et se fait avec `enrichir-brain`, dans le vault.
