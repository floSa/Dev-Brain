# enrichir-brain — créer une valeur de catégorie

> Suite de `../SKILL.md`, à lire seulement dans ce cas. Texte déplacé tel quel le 2026-12-23.

## Procédure — nouvelle valeur de catégorie

Déclencheur : `ou.py` sort en **code 2 ou 3**, ou l'arbre D1→D14 de `taxonomie.md` ne range pas
le sujet. **Ne jamais créer une valeur de catégorie sans l'accord de floSa** : elle change la
forme de l'arbre, et les trois valeurs les plus récentes (`data/messagerie`, `security/analyse`,
`data/catalogue`) portent toutes « sur arbitrage de floSa » dans leur message de commit.

1. **Proposer, puis attendre.** Une proposition tient en quatre lignes : la valeur (`<préfixe>/<sous>`, préfixe existant — un **nouveau préfixe** est un nouveau dossier racine, hors de cette procédure : le signaler et demander) ; la **frontière** (ce qui la distingue de chaque valeur voisine, avec la règle D-Rn qui tranche) ; le **libellé** du sous-dossier ; les tags. Préférer un sous-domaine sous un préfixe existant à un préfixe neuf (`data/messagerie`, `data/catalogue`).
2. **Poser le libellé.** Il ne sert que si le seuil est franchi, mais il se déclare dès l'ouverture : un seuil franchi sans libellé fait échouer la dérivation (`ou.py` code 4). Il ne redouble ni le nom du domaine parent (« Analyse de vulnérabilités » et non « Analyse de sécurité »), ni le nom d'une notion ou d'une page existante — le hub du dossier sera `<Libellé>.md`, nom unique dans le vault à la casse près :
   ```bash
   find . -iname "<Libellé>.md" -not -path "./.git/*" -not -path "./.claude/*"   # doit ne rien rendre
   ```
3. **Écrire les fichiers de vocabulaire — tous, ils bougent ensemble.**

   | Fichier | Rôle | Ce qu'on y écrit |
   |---|---|---|
   | `brain.yml` | **source machine** : c'est lui qui rend la valeur légale (R14, dure) | `axes.rangement.prefixes[<préfixe>].sous.<sous>` avec `libelle:`, `motif:` (date, arbitrage, collision évitée) et `frontiere:`. Rien ne contrôle le `motif:`, mais toutes les valeurs ouvertes récemment le portent : sans lui, le choix d'un libellé ne se relit pas |
   | `Documentation/general/taxonomie.md` | documentation lue par floSa, **non lue par le validateur** | la valeur dans le bloc de code ` ```domaine `, à sa place dans l'ordre du préfixe ; **le compte** en tête de fichier (« 110 valeurs ») et dans le titre de la section *Axe `categorie:`* ; la frontière, dans *Sous-domaines qui prêtent à confusion* |
   | `Documentation/general/tags.md` | vocabulaire fermé, lu par le validateur (R4) | seulement si de nouveaux tags : une ligne (tag en backticks, puis son sens et sa frontière) dans l'unique tableau *Vocabulaire*, à côté des tags du même sujet (colonne 1 en backticks, kebab-case, anglais, singulier). Un tag se **propose** à floSa, il ne s'invente pas |

   Piège mesuré : oublier `taxonomie.md` **ne casse aucun validateur** (`vocabulaires.taxonomie.genere: true`), donc la documentation ment sans que rien ne le dise. Le contrôle est humain : `grep -c "<valeur>" Documentation/general/taxonomie.md` doit rendre ≥ 1, et le compte doit avoir bougé de 1.
4. **Vérifier la dérivation** : `uv run .claude/skills/enrichir-brain/ou.py "<valeur>"` sort en code 0, et sa ligne `issue` dit ce qu'on attend (sous le seuil, ou promotion à signaler).
5. **Ne pas toucher au bloc `axes.rangement.mesure:`.** C'est un relevé daté écrit à la main (dernière mise à jour 2026-09-10) : `valeurs_declarees`, `sous_libelles_declares`, `sous_domaines_promus`… **Aucun script ne le régénère et aucun ne le lit** (recherché dans le kit figé : seules les mesures *par règle* sont exploitées, par `brainkit mesurer`). Il est périmé — au 2026-09-30 le manifeste déclare 116 valeurs quand le bloc en annonce 110 — et le corriger est un travail à part, pas un effet de bord d'une capture. Ne pas s'y fier pour un compte.
6. **Série de commits, vocabulaire en premier.** Les trois fichiers de vocabulaire ont leur commit, qui précède les pages qui portent la valeur ; la série se pousse d'un bloc (cf. *Règles d'usage* et `cloturer-brain`, étape 4). Message : la valeur, la frontière, le libellé et son motif, l'arbitrage de floSa, et le compte d'avertissements **mesuré sur l'état précédent**.
