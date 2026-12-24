---
role: brique
nom: Obscura
alias: [obscura, h4ckf0r0day/obscura]
pitch: "Navigateur headless écrit en Rust (Apache-2.0) pour agents et extraction web — exécute le JavaScript avec V8, sans processus Chromium, et se pilote par Puppeteer, Playwright (CDP), en ligne de commande ou en serveur MCP."
categorie: data/scraping
famille: cli
domaines: [data-eng, ai-eng]
licence_type: open-source
maturite: beta
langage: Rust
os: "Windows, macOS, Linux"
alternatives: ["[[Playwright]]"]
complements: []
tags: [web-scraping, agents, mcp]
url_docs: https://github.com/h4ckf0r0day/obscura/tree/main/docs
url_repo: https://github.com/h4ckf0r0day/obscura
---

# Obscura

<!-- AUTO:BANDEAU:START -->
> Navigateur headless écrit en Rust (Apache-2.0) pour agents et extraction web — exécute le JavaScript avec V8, sans processus Chromium, et se pilote par Puppeteer, Playwright (CDP), en ligne de commande ou en serveur MCP.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| CLI Rust | open-source | en ligne de commande, rien à héberger | beta | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Un moteur de navigateur indépendant, et non une surcouche de Chrome : mise en page, captures d'écran et export PDF sont les siens. Il expose le protocole CDP, donc un script Puppeteer ou Playwright s'y connecte. Il bloque par défaut les adresses privées (protection SSRF). Des archives distinctes ajoutent un mode *stealth* (empreinte, blocage de traqueurs). Version 0.2.9 du 2026-12-10, licence Apache-2.0 ; une offre hébergée est annoncée, moteur ouvert inchangé.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Beaucoup de pages à lire avec JavaScript, sans le poids d'un Chrome par worker | Il faut un rendu fidèle à Chrome : le CSS rare, certaines API Web et les médias peuvent différer |
| Donner un navigateur à un agent par MCP | Des tests de bout en bout multi-navigateurs → [[Playwright]] |
| Un binaire unique ou une petite image Docker, sans Chrome ni Node.js | Compter sur les chiffres de vitesse annoncés sans les mesurer sur ses propres pages |
| Garder ses scripts Puppeteer ou Playwright existants | Le mode *stealth* contourne des défenses : vérifier les conditions du site et le cadre légal |

## Mise en œuvre

- Installation — Binaire des releases, ou `docker run` de l'image `h4ckf0r0day/obscura` avec `OBSCURA_CDP_TOKEN`
- Point d'entrée — `obscura fetch`, `obscura scrape`, `obscura serve --port 9222`, `obscura mcp`
- Prérequis — Sous Linux, glibc 2.35 ou plus (Ubuntu 22.04) pour les archives ; Rust stable pour compiler, plus CMake et Clang pour la variante *stealth*
- Exécution — En local ou en conteneur ; publier le port CDP sur la boucle locale seulement
- Coût — Gratuit, Apache-2.0

## Écosystème

### Alternatives

- [[Playwright]] — Automatisation de navigateur headless (Chromium, Firefox, WebKit) via une API unique : exécute le JavaScript des pages, persiste l'état de session (cookies, storage) et attend le rendu automatiquement. — le vrai Chromium, Firefox ou WebKit ; Obscura échange de la fidélité contre de la légèreté.

## Ressources

- Documentation — https://github.com/h4ckf0r0day/obscura/tree/main/docs
- Dépôt — https://github.com/h4ckf0r0day/obscura

## Voir aussi

- [[Web scraping]] — la notion
- [[Scraping]] — le hub du dossier
- [[Comparatif - Scraping]] — ce qui départage les briques du dossier
- [[Agents de navigation web]] — la notion : comment un agent pilote un navigateur
