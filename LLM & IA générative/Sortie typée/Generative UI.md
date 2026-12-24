---
role: notion
nom: Generative UI
alias: [GenUI, interfaces génératives, interface générée par le modèle]
categorie: llm/sortie-structuree
domaines: [ai-eng]
tags: [llm, structured-output, agents, streaming]
---

# Generative UI

## Aperçu

- Le modèle ne répond pas seulement par du texte : à l'exécution, il choisit ou compose une **interface** — formulaire, graphique, tableau, carte, voire une page entière — adaptée à la demande.
- Sert aux assistants et aux agents dont la réponse se lit ou s'actionne mieux qu'elle ne se raconte : comparer, saisir, confirmer, explorer.

## Concepts clés

### Trois degrés de liberté
- **Brancher un outil sur un composant** : le modèle appelle un outil, et le résultat est rendu par un composant écrit à l'avance. C'est la définition de l'AI SDK de Vercel.
- **Composer depuis un catalogue** : le modèle émet une description de l'interface (JSON ou langage dédié) limitée aux composants déclarés, et un moteur de rendu l'affiche — A2UI (projet ouvert, dépôt `a2ui-project/a2ui`, né chez Google), [[OpenUI]].
- **Écrire le code** : le modèle produit HTML, CSS et JavaScript sur mesure (Leviathan et al., Google).

### Le flux
- L'interface s'affiche pendant que les tokens arrivent : le format doit se lire **partiellement**. C'est ce qui départage un JSON complet, à parser à la fin, d'un langage pensé pour le flux.

### Qui affiche, et avec quels droits
- **MCP Apps**, extension de [[mcp-protocol]] : un outil déclare une ressource `ui://` en HTML, l'hôte l'affiche dans une iframe isolée, et l'interface peut rappeler des outils à travers l'hôte. Ici l'interface est écrite par l'auteur du serveur, pas par le modèle.
- Décrire l'interface en **données** plutôt qu'en code exécutable borne ce que le modèle peut faire : A2UI en fait un argument pour les agents distants ou non fiables.

## En pratique

- Commencer par le degré le plus contraint qui suffit : des composants branchés sur des outils se testent, une page générée librement non.
- Valider la description avant de l'afficher, comme toute [[Structured outputs|sortie structurée]] : composant inconnu, propriété manquante, action non autorisée.
- Le code généré est du code **non fiable** : bac à sable obligatoire.
- Coût : la description de l'interface consomme des tokens de sortie, et le catalogue des composants des tokens d'entrée.
- Limites relevées par Leviathan et al. sur la génération libre : souvent une minute ou deux par réponse, des erreurs JavaScript, CSS ou HTML occasionnelles, et un résultat en moyenne moins bon que celui d'experts humains, mais au moins comparable dans la moitié des cas.

## Approches voisines & alternatives

- [[Structured outputs]] — le mécanisme dessous : une sortie conforme à un schéma, ici un arbre de composants.
- [[Tool use patterns]] — le déclencheur du degré le plus courant : l'appel d'outil choisit le composant.
- [[mcp-protocol]] — MCP Apps transporte une interface avec le résultat d'un outil.
- [[OpenUI]] — langage et moteurs de rendu pour composer une interface depuis un catalogue.

## Pour aller plus loin

- AI SDK — *Generative User Interfaces* : https://ai-sdk.dev/docs/ai-sdk-ui/generative-user-interfaces
- A2UI : https://a2ui.org
- MCP Apps : https://github.com/modelcontextprotocol/ext-apps
- Leviathan, Valevski, Kalman, Lumen et al. — *Generative UI: LLMs are Effective UI Generators* : https://arxiv.org/abs/2604.09577
