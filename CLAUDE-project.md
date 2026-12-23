---
nom: CLAUDE-project
role: gouvernance
created: 2026-05-20
modified: 2026-12-23
tags: [meta]
---

# Brancher un projet existant sur le DevBrain

Un projet neuf passe par le skill `planifier-projet`, qui écrit son `AGENTS.md`. Pour un projet qui
existe déjà, copier le bloc ci-dessous dans son `AGENTS.md` ou son `CLAUDE.md`. Rien d'autre : ni
serveur MCP, ni copie du DevBrain. Le skill `consulter-brain` suffit, il est installé par
« mets à jour mes projets ».

```markdown
## DevBrain

- Avant d'ajouter un outil, une librairie ou un service : skill `consulter-brain`. Citer la page lue,
  marquer « hors DevBrain » ce qui n'en vient pas.
- Après un bug causé par un outil et résolu : le noter avec le même skill.
- Aucune autre écriture dans le DevBrain depuis ce projet.
```

Skill absent de l'agent : le script s'appelle directement,
`python3 <DevBrain>/.claude/skills/consulter-brain/scripts/brain.py --help`.
