# enrichir-brain — le dossier d'accueil en détail

> Suite de `../SKILL.md`. À lire quand `ou.py` annonce un franchissement de seuil, un effet de bord
> ou un résultat surprenant.

## Quand l'insertion promeut un dossier

Quand l'issue est **FRANCHIT LE SEUIL** : l'insertion fait passer un sous-domaine à 5 pages
pesantes et **promeut** un dossier. Ce n'est plus une insertion, c'est une réorganisation :

1. toutes les pages de la valeur descendent dans le dossier par `git mv`, **comparatif et `.base` compris** ;
2. il prend un hub `<Libellé>.md` (nom unique dans le vault), sur le modèle d'un hub voisin, qui se termine
   par les deux lignes `<!-- AUTO:START -->` et `<!-- AUTO:END -->` : sans elles le hub reste vide, et ni
   `check_brain` ni `check_arbo` ne le voient ;
3. à la main : le corps du hub parent, et la ligne du domaine dans `Home.md` (compte et sous-domaine).

Le libellé est déjà lu dans `brain.yml`,
`axes.rangement.prefixes[<préfixe>].sous.<valeur>.libelle` — **il ne se cherche plus dans
`SUB_LABEL`, qui n'existe plus**. **Le signaler à floSa avant de le faire.** Le plafond
(`plafond_promotion`) est déjà appliqué par le script : un sous-domaine ne se promeut pas s'il
ne laisse aucune page au niveau du domaine.

## Ce que `ou.py` garantit

Ce que le script garantit, parce que l'ancien (un `role == "brique"` écrit en dur, lu dans
l'index) ne le garantissait pas — mesuré : il rendait le dossier du domaine pour
`stats/bayesien`, `math/information` et `math/theorie-apprentissage`, trois valeurs déjà
promues, et ratait la promotion de `data/catalogue` :

- **Mêmes règles que `check_arbo.py`.** Les rôles qui pèsent sur le seuil sont lus dans le manifeste : aujourd'hui **brique et notion** ; ni comparatif, ni hub, ni pattern, ni rule. Aucune liste n'est recopiée dans le script, et il refuse de répondre (code 5) si son calcul diverge de celui du kit.
- **Population lue dans les fichiers**, pas dans `brain-index.json` : l'index n'est régénéré qu'à la clôture, une page écrite plus tôt dans la même session lui est invisible.
- **La page à insérer compte**, avec son rôle (`--role`, défaut `brique`) : un comparatif inséré ne fait franchir aucun seuil, une notion oui.
- **Il signale les effets de bord** : lever le plafond d'un domaine peut promouvoir une *autre* valeur (essayer `automation/autre`), et le hub d'un dossier promu ne peut pas reprendre le nom d'un fichier existant.
