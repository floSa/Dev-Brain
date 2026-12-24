---
role: brique
nom: Wireshark
alias: [wireshark, tshark, wireshark/wireshark]
pitch: "Analyseur de paquets de référence (GPL-2.0, C) : capture en direct ou lecture de fichiers, dissection protocole par protocole, filtres d'affichage et statistiques, avec TShark en ligne de commande."
categorie: network/analyse
famille: application
licence_type: open-source
hosted: [self]
maturite: production
langage: C
scaling: single-node
alternatives: ["[[Sniffnet]]"]
complements: []
tags: [networking, traffic-analysis]
url_docs: https://www.wireshark.org/docs/wsug_html_chunked/
url_repo: https://gitlab.com/wireshark/wireshark
---

# Wireshark

<!-- AUTO:BANDEAU:START -->
> Analyseur de paquets de référence (GPL-2.0, C) : capture en direct ou lecture de fichiers, dissection protocole par protocole, filtres d'affichage et statistiques, avec TShark en ligne de commande.

| Nature | Licence | Exécution | Maturité | Fraîcheur |
|---|---|---|---|---|
| Application C | open-source | self-hébergé · mono-nœud | production | amont non sondé |
<!-- AUTO:BANDEAU:END -->

## Définition

Analyseur de paquets réseau : il capture ce qui passe sur une interface (Ethernet, Wi-Fi,
Bluetooth, USB, selon le matériel et le système) ou ouvre un fichier de capture produit
ailleurs, et détaille chaque paquet couche par couche grâce à ses dissecteurs de protocoles.
**TShark** fait le même travail en ligne de commande, avec le même code de dissection et de
filtrage ; `editcap` retouche les fichiers de capture. Le projet est porté par la Wireshark
Foundation ; le dépôt de référence est sur GitLab, GitHub n'en est qu'un miroir.

La branche **5.0** ajoute l'attribution d'un paquet au processus qui l'a émis ou reçu sur la
machine de capture : option `--process-info`, sous Windows, Linux et macOS, enregistrée dans le
fichier pcapng. Dans Wireshark, l'identifiant et le nom du processus sont
enregistrés par défaut ; en mode `full`, le chemin, la ligne de commande et l'utilisateur le sont
aussi. `editcap --discard-process-info` les retire avant de partager une capture.

## Prendre si / Écarter si

| Prendre si | Écarter si |
|---|---|
| Comprendre un échange protocole par protocole : poignée de main, retransmissions, champs d'en-tête | Seulement savoir qui consomme la bande passante et vers où → [[Sniffnet]] |
| Relire un fichier pcap fourni par une équipe réseau ou produit par `tcpdump` | Détecter des intrusions : Wireshark n'alerte pas, il observe |
| Capturer sur un serveur sans écran avec TShark, puis analyser ailleurs | Lire le contenu de flux chiffrés sans les clés |
| Déboguer l'implémentation d'un protocole | Ouvrir des captures d'origine inconnue sans tenir le logiciel à jour : les dissecteurs sont une surface d'attaque, la 5.0.1 en corrige de nombreuses failles |

## Mise en œuvre

- Installation — installeurs officiels Windows et macOS ; paquets des distributions Linux et BSD
- Point d'entrée — interface graphique Qt, ou `tshark` en ligne de commande
- Prérequis — Npcap sous Windows, libpcap ailleurs ; des droits de capture, à accorder à `dumpcap` plutôt que de lancer toute l'application en administrateur
- Exécution — sur le poste, en local
- Coût — gratuit, GPL-2.0 ou ultérieure

## Écosystème

### Alternatives

- [[Sniffnet]] — Moniteur de trafic réseau en Rust avec interface graphique multiplateforme : qui parle à qui, ports, protocoles, volumes, filtres, notifications et import/export PCAP. — la vue par hôte et par programme, sans dissection.

## Ressources

- Documentation — https://www.wireshark.org/docs/wsug_html_chunked/
- Documentation — https://www.wireshark.org/docs/relnotes/wireshark-5.0.0.html
- Documentation — https://wiki.wireshark.org/CaptureSetup/CapturePrivileges
- Dépôt — https://gitlab.com/wireshark/wireshark

## Voir aussi

- [[Réseau]] — le hub du domaine
- [[Analyse du trafic réseau]] — la notion : paquets ou flux, où écouter, ce que le chiffrement laisse voir
