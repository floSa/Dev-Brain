# cloturer-brain — le pourquoi des étapes 1 et 2

> Suite de `../SKILL.md`. À lire quand un générateur ou un validateur surprend, ou avant de changer
> l'ordre des commandes. Les règles à suivre sont dans `SKILL.md`.

## Régénérer : ordre et portée des scripts

`build_carte` (ajouté le 2026-10-02) lit les **pages** et aucun artefact : il commute avec
les trois premiers et ne dépend pas de `build_links`. Il passe en dernier par convention.
Il extrait la description d'une ligne de chaque page (pitch, première puce d'Aperçu, ligne
« On tranche sur », Contexte, Principe) : un pitch ou un Aperçu modifié change donc la carte,
et c'est la raison de le relancer à chaque clôture.

**L'ordre compte pour un seul couple, mesuré le 2026-10-01 sur 11 permutations des quatre
scripts : `build_links` doit passer APRÈS `build_mocs`.** La carte des liens lit les
wikilinks que `build_mocs` écrit dans les zones AUTO des hubs ; lancée avant, elle est
composée sur des hubs périmés, et une passe laisse `liens.md` faux (les 4 permutations où
links précède mocs donnent un état différent à l'octet ; les 7 autres, le même).
`build_index`, `build_mocs` et `build_bandeau` sont interchangeables entre eux : même état
final après une seule passe. L'ordre ci-dessus n'est donc pas une obligation
d'index-d'abord — l'index n'est consommé par aucun des trois autres — mais il respecte la
seule contrainte, et c'est celui à suivre. Un ordre défait se rattrape : relancer
l'enchaînement une seconde fois converge toujours (mesuré), et `--check` en est le verdict.

`build_bandeau.py` est entré dans cette liste au **lot 8**, et son absence était un trou :
la règle 9 du §10 — « le bandeau concorde avec le frontmatter » — était déclarée durcissable
et n'était exécutée par rien à la clôture. Un `licence_type:` modifié laissait le bandeau
périmé sans qu'aucune étape ne le dise. Le bandeau est une zone générée, exactement comme la
zone AUTO d'un hub : on le régénère, et la règle devient vraie par construction.

`build_mocs.py` ne remplit plus de dossier `MOC/` — il n'en existe plus depuis la clôture du
lot 4. Il écrit la zone `<!-- AUTO -->` de chaque page `role: hub` de l'arbre et les 6 hubs de
`Métiers/` (depuis `domaines:`). Le **corps** d'un hub, hors zone AUTO, est écrit à la main :
la régénération ne le touche pas, et ne le répare donc pas non plus.

## Valider : ce qui est dur, ce qui ne l'est pas

> **Les dix règles du §10 sont dures depuis le lot 8**, à trois exceptions écrites : la
> règle 4 (voisinage déclaré, R20) reste un avertissement par conception ; la moitié
> `Ressources` de la règle 7 (R23) attend un arbitrage de vocabulaire ; la règle 10 (R26)
> n'est pas scriptable. Les motifs sont dans le code, à côté de chaque règle, et les mesures
> dans `AI/migration/lot-8-durcissement.md`. Une violation dure nouvelle sous R15, R18, R19,
> R21, R23 ou R24 n'est donc pas un faux positif à contourner : c'est une écriture
> incomplète.
