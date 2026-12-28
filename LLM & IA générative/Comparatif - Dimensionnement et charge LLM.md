---
role: comparatif
nom: Comparatif - Dimensionnement et charge LLM
categorie: llm/outillage
tags: [hardware-sizing, local-llm, benchmark]
---

# Comparatif - Dimensionnement et charge LLM

> On tranche sur : **avant ou après** avoir un serveur. Avant, on **calcule** quel modèle tient sur la machine (llmfit, whichllm, gguf-parser). Après, on **mesure** combien d'utilisateurs il supporte (GuideLLM, AIPerf, EvalScope). Aucun des deux groupes ne remplace l'autre, et aucun ne dit si les réponses sont bonnes.

![[Comparatif - Dimensionnement et charge LLM.base]]

## Ce qui départage

### Quel modèle tient sur la machine

- [[llmfit]] — le plus **complet** : interface plein écran, catalogue large, simulation d'une autre machine, plan de grappe (en préversion) et `llmfit bench` pour remplacer l'estimation par une mesure. Sa note de qualité mélange taille, famille et bancs publics. **À l'essai** (banc local, décembre 2026, trois modèles) : mémoire prédite de -21 % à +50 %, vitesse de -60 % à 0 %, classement inverse de la qualité mesurée. Il propose des candidats, il ne choisit pas.
- [[whichllm]] — le plus **explicite sur la preuve** : classement tiré de bancs publics récents, avec le niveau de confiance affiché, et comparaison de cartes avant achat. Encore déclaré « Beta ». Estime une conversation, pas une foule.
- [[gguf-parser]] — la **calculette** : la mémoire d'un fichier GGUF précis, lu à distance, selon le contexte, les séquences parallèles et le découpage entre GPU. Ne détecte pas la machine et ne recommande rien.

### Combien d'utilisateurs le serveur supporte

- [[GuideLLM]] — le **départ le plus simple** : un profil `sweep` parcourt les paliers et s'arrête à la saturation. Linux et macOS seulement, options encore mouvantes (0.x).
- [[AIPerf]] — le plus **réaliste** : traces rejouées, sessions d'agents, débit utile sous contrainte, télémétrie GPU, Kubernetes. Plus long à prendre en main.
- [[EvalScope]] — le seul à mesurer **aussi la qualité** ; `--sla-auto-tune` rend directement la plus haute charge qui respecte la limite de latence (essayé). Pour viser une application et non un modèle, il faut une passerelle ou un adaptateur.

**Tester le modèle seul ne suffit pas.** Même banc, même limite (95 % des réponses en 30 s) : au moins 8 demandes simultanées pour chacun des trois modèles seuls (réponses de 200 jetons), mais 1, 4 et 1 pour l'application entière, dont une question lit 20 000 à 30 000 jetons en plusieurs appels.

Essayés : llmfit et EvalScope. whichllm, gguf-parser, GuideLLM et AIPerf sont décrits d'après leur documentation.

### Cités sans fiche

- **hf-mem** (MIT) — mémoire d'un modèle Hugging Face en safetensors, GGUF ou ONNX, poids et cache KV compris. Le complément de gguf-parser pour [[vLLM]] ; mémoire seulement.
- **llm-checker** — voisin de llmfit centré sur [[Ollama]]. Sa licence NPDL-1.0 **interdit la vente**, la distribution payante et le service hébergé payant ; l'usage et la redistribution gratuite restent permis.
- **llama-benchy** (MIT) — vitesse selon la **profondeur de contexte**, dans le style de `llama-bench`, sur tout point d'accès compatible OpenAI.
- **genai-bench** (MIT, projet SGLang) — test de charge avec rapport Excel et prix ; même place que GuideLLM, projet plus petit (0.0.x).
- **LLMPerf** — **dépôt archivé**, dernier envoi de code en décembre 2024 : à ne plus choisir, malgré sa présence dans beaucoup de guides.

État relevé le 2026-12-28 dans les dépôts et leurs fichiers de licence.

## Voir aussi

- [[Choisir le plus petit modèle qui suffit]] — la démarche complète : taille, qualité, charge, suivi.
- [[Dimensionner la mémoire d'un serveur LLM]] · [[Plafond de débit d'un GPU (roofline)]] — le calcul à la main derrière ces outils.
- [[Comparatif - Exécution & serving LLM]] — choisir le serveur lui-même.
- [[Comparatifs]] — le hub qui réunit tous les comparatifs du brain, groupés par domaine.
