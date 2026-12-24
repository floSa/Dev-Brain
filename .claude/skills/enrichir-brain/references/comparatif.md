# enrichir-brain — la ligne P3, le comparatif

> Suite de `../SKILL.md`, étape 7. À lire pour créer un comparatif ou toucher aux liens qui le visent.

- **P3 — le comparatif.** Depuis le lot 5 il est en **deux fichiers de même nom** : la
  page `role: comparatif`, qui porte le corps et les liens, et le `.base` qu'elle embarque,
  qui ne porte que la requête. Les deux se traitent, et pas de la même façon.

  - **Le `.base` — automatique.** S'il filtre par `categorie` (le cas normal), la nouvelle
    brique **entre toute seule** dans la vue : rien à faire, le vérifier suffit. S'il filtre
    par liste de noms codée en dur ou par chemin, **elle n'entrera jamais** : le signaler
    (`check_brain` le sort en `[WARN] R8d`). Ne jamais ajouter un nom à la main dans un
    filtre par catégorie.
  - **La page — à écrire.** Une brique entrée dans la vue sans puce dans `## Ce qui
    départage` est une ligne du tableau que rien n'explique. Ajouter **une** puce
    `- [[<Brique>]] — <ce qui la distingue des autres membres>` : pas son pitch, qui est
    déjà dans la colonne du tableau, et **rien qui ne se lise pas dans sa fiche** (au lot 5,
    les 45 puces du pilote sortent toutes de `## Pourquoi`, et 38 sur 45 de `## Pièges`).
    Relire aussi la ligne « On tranche sur : … » : une brique qui ouvre un critère neuf
    peut la périmer.
  - **Le lien, lui, ne se touche pas.** Une fiche qui cite `[[Comparatif - <thème>]]` en
    lien **nu** vise la page, jamais le `.base` — la page a le même stem. Repointer vers
    `[[<thème>.base]]` serait une régression (lot 5, remontée 2).

  Aucun comparatif dans le dossier et ≥ 2 briques de la catégorie → en proposer un, page
  **et** `.base` (`check_brain` le réclame déjà en `[WARN] R8a`). **Un comparatif créé a un
  consommateur que le dossier ne rend pas** — le seul de toute la table : le hub
  `Comparatifs/Comparatifs.md`, qui les réunit tous et n'est dans le rayon d'aucune
  insertion, puisqu'il vit à la racine.

  - **`Home.md`** — son compte « N comparatifs » est écrit à la main : l'augmenter.
  - **Le hub — généré.** Sa zone AUTO se remplit depuis `role: comparatif` : `cloturer-brain`
    la régénère, rien à écrire à la main. Une liste tenue à la main mentirait dès ce
    comparatif-ci.
  - **Le lien retour — à écrire, et c'est lui qui compte.** La nouvelle page se clôt par :

    ```markdown
    ## Voir aussi

    - [[Comparatifs]] — le hub qui réunit tous les comparatifs du brain, groupés par domaine.
    ```

    Sans lui, le hub cite le nouveau comparatif et le nouveau comparatif ne cite personne :
    il reste un nœud rouge isolé dans la grappe de son domaine, exactement l'état que le
    hub a corrigé le 2026-09-06. C'est le **lien retour** qui fait la galaxie, pas la liste.
