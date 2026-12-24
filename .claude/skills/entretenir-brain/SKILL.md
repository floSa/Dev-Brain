---
name: entretenir-brain
description: |
  Entretien périodique du DevBrain, une fois par mois environ : range les pièges notés depuis
  les projets, revérifie que les outils sont encore vivants, signale les fiches contredites par
  les faits. À utiliser quand l'utilisateur dit « entretiens le brain », « fais le ménage du
  DevBrain », « est-ce que le brain est à jour », « range les retours ». Ne crée pas de fiche
  (enrichir-brain) ; se termine toujours par cloturer-brain.
---

# entretenir-brain

Depuis la racine du DevBrain, dépôt à jour et propre. Quatre étapes, dans l'ordre.
Relever d'abord le nombre d'avertissements : `uv run AI/scripts/check_brain.py | tail -1`.

## 1. Ranger les retours

```bash
python3 .claude/skills/consulter-brain/scripts/brain.py retours
```

Pour chaque fichier de `AI/retours/` : ajouter sa ligne, telle quelle, dans la section
`## Retours` de la fiche nommée. Section absente : la créer en fin de page, après `## Voir aussi`.
Puis `git rm` du fichier rangé, dans le même commit. Un doublon ou une ligne sans cause
vérifiée ne se range pas : le montrer à l'utilisateur. Aucune propagation.

## 2. Revérifier la fraîcheur

```bash
uv run AI/scripts/sonder_amont.py --age-max-jours 30    # long : le lancer en arrière-plan
```

Dernière version, dernier commit, dépôt archivé. Sans jeton. Le résultat va dans
`AI/index/fraicheur.json`, et le bandeau des fiches le reprend à la clôture.

## 3. Lire ce qui a changé

```bash
uv run AI/scripts/check_brain.py --regle amont_concorde
```

Lister les outils **archivés ou abandonnés dont la fiche dit encore `production`**, ceux que
floSa utilise d'abord
(`python3 .claude/skills/consulter-brain/scripts/brain.py projets <nom>`). Proposer pour chacun : `deprecated` et son
remplaçant. `maturite:` appartient à floSa : ne la changer que sur son accord, par
*mode mise à jour* d'`enrichir-brain`.

## 4. Clore

Skill `cloturer-brain`. Puis cinq lignes au plus : retours rangés, fiches revérifiées, outils
morts à trancher, avertissements avant et après.
