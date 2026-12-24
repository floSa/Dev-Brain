---
role: notion
nom: Test d'intrusion
alias: [pentest, penetration testing, test de pénétration, tests d'intrusion, pentesting]
categorie: security/analyse
domaines: [infra-ops, ai-eng]
tags: [vulnerability-scanning, recon, agents]
---

# Test d'intrusion

## Aperçu

- Un **test d'intrusion** (*pentest*) imite un attaquant, avec l'accord du propriétaire, pour trouver les failles avant lui.
- Il répond à une question qu'un outil automatique traite mal : **jusqu'où irait quelqu'un de motivé, en combinant plusieurs petites faiblesses ?**
- Sans accord écrit, le même geste est une attaque.

## Concepts clés

### Les étapes
Le [NIST](https://csrc.nist.gov/pubs/sp/800/115/final), l'institut américain des normes, en décrit quatre :

1. **Préparation** : fixer le but, les limites et les règles, puis obtenir l'accord écrit. Aucun test à ce stade.
2. **Découverte** : dresser la carte de la cible (machines, services, versions) et la rapprocher des failles connues.
3. **Attaque** : vérifier qu'une faille supposée est réelle en l'exploitant, dans les limites convenues. Chaque accès gagné peut relancer la découverte.
4. **Rapport** : tout au long du test, noter ce qui est fait. À la fin, dire ce qui a été trouvé, la gravité et comment corriger.

Le rapport est le vrai produit. Un test dont personne ne corrige les résultats n'a rien amélioré.

### L'autorisation écrite
- En France, entrer sans droit dans un système informatique est un délit, même sans rien casser : trois ans de prison et 100 000 euros d'amende au maximum dans le cas de base ([code pénal, article 323-1](https://www.legifrance.gouv.fr/codes/id/LEGISCTA000006149839/2026-02-02)).
- L'accord doit venir de celui qui a le pouvoir de le donner. Pour un site hébergé chez un tiers, vérifier aussi les règles de l'hébergeur.
- Il précise les cibles, les dates, ce qui est interdit et qui appeler en cas de problème. Le NIST appelle ce document les **règles d'engagement**.

### Scan de failles ou test d'intrusion

| | Scan de failles | Test d'intrusion |
|---|---|---|
| Fait par | un outil | une personne, aidée d'outils |
| Méthode | compare les versions et les réglages à une base de failles connues | cherche à entrer pour de vrai |
| Résultat | une longue liste, avec des fausses alertes | peu de failles, prouvées, et leur effet réel |
| Rythme | souvent, automatisé | de temps en temps, sur un périmètre choisi |
| Risque | faible, mais peut ralentir un service | peut casser un service ou abîmer des données |

Le scan passe d'abord. Payer un expert pour découvrir des mises à jour oubliées est du gaspillage.

## En pratique

### Ce qu'apportent les agents IA
Un **agent** est un modèle de langage qui utilise des outils en boucle. Appliqué ici, il enchaîne la découverte et les essais presque seul.

- **Les résultats deviennent sérieux.** Dans une [étude](https://arxiv.org/abs/2512.09882) menée sur le réseau d'une université (environ 8 000 machines), l'agent ARTEMIS a fini deuxième face à dix professionnels. 82 % de ses signalements étaient valides.
- **Le coût baisse.** Une version de cet agent revenait à 18 dollars l'heure, contre 60 pour un professionnel selon les auteurs.
- **Les limites sont connues.** Il produit plus de fausses alertes que les humains et peine avec les interfaces graphiques. Une [autre étude](https://arxiv.org/abs/2602.17622) (2026) note que les agents jugent mal la difficulté d'une piste, et s'entêtent.
- Ces chiffres viennent de peu d'essais. Ils montrent une tendance, pas une garantie.

Un agent n'enlève aucune obligation : l'accord écrit reste nécessaire, et une personne répond de ce qu'il fait. Son périmètre se borne par des barrières réseau, pas seulement par une consigne écrite.

### Tester ses propres applications
- Viser une copie de l'application, jamais la production, avec des données fictives.
- Commencer par les scanners ([[Trivy]], [[Semgrep]]), corriger, puis lancer un outil comme [[Strix]].
- Reproduire soi-même chaque faille annoncée avant de la croire.
- Refaire le test après correction.

### Ce qu'un test ne dit pas
Il montre ce qui a été trouvé, dans ce périmètre et ce temps. Ne rien trouver ne prouve pas que le système est sûr.

## Approches voisines & alternatives

- [[Strix]] — des agents IA qui testent une application et prouvent les failles.
- [[Comparatif - Scanners de sécurité]] — les outils automatiques à passer avant.
- [[Web-Check]] — voir ce qu'un site montre de l'extérieur, sans l'attaquer.
- [[Détection d'intrusion]] — l'autre côté : repérer l'attaque pendant qu'elle a lieu.
- [[garak]] — chercher les faiblesses d'un modèle de langage, une autre cible.

## Pour aller plus loin

- NIST SP 800-115, *Technical Guide to Information Security Testing and Assessment*, 2008 : https://csrc.nist.gov/pubs/sp/800/115/final
- Lin et al., *Comparing AI Agents to Cybersecurity Professionals in Real-World Penetration Testing*, ICLR 2026 : https://arxiv.org/abs/2512.09882
- Deng et al., *What Makes a Good LLM Agent for Real-world Penetration Testing?*, 2026 : https://arxiv.org/abs/2602.17622
