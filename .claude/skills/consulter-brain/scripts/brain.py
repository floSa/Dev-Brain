#!/usr/bin/env python3
"""brain.py — lire le DevBrain depuis n'importe quel projet, et y déposer un piège rencontré.

    brain.py chercher "détecter des anomalies sur des capteurs" [--role brique] [--max 8]
    brain.py voir Chroma [--section "Prendre si"] [--entier]
    brain.py projets [Chroma]
    brain.py noter --brique Chroma --projet RAG-X --symptome "…" --correctif "…" [--pousser]
    brain.py retours [Chroma]

Bibliothèque standard seulement. Seul `noter` écrit, et seulement dans `AI/retours/`.
Avant de répondre, le dépôt se met à niveau de GitHub (avance rapide, au plus toutes les 10 min).
Le DevBrain est cherché dans cet ordre : --vault, DEVBRAIN_PATH, le dépôt qui contient
ce script, puis les emplacements habituels de floSa (WSL, Linux, Windows).
"""
from __future__ import annotations

import argparse
import datetime as dt
import difflib
import json
import math
import os
import re
import subprocess
import sys
import time
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

TEMOIN = Path("AI") / "index" / "brain-index.json"
NOMS = ("Dev-Brain", "DevBrain")


# ------------------------------------------------------------------ où est le DevBrain
def est_vault(p) -> bool:
    return bool(p) and (Path(p).expanduser() / TEMOIN).exists()


def trouve_vault(arg: str | None = None) -> Path:
    # Un chemin donné explicitement n'est jamais remplacé en silence.
    if arg is not None:
        if est_vault(arg):
            return Path(arg).expanduser()
        sys.exit(f"Chemin donné invalide : {arg} (pas de {TEMOIN.as_posix()} dessous). Redemander le chemin.")
    maison = Path.home()
    essais: list = [os.environ.get("DEVBRAIN_PATH")]
    essais += list(Path(__file__).resolve().parents)
    # le projet courant est souvent rangé dans la même arborescence que le DevBrain
    essais += [p / "Productivite" / n for p in Path.cwd().parents for n in NOMS]
    for base in ("mes_projets", "Projets", "Documents/Projets", "Documents/Obsidian Claude Code", "."):
        essais += [maison / base / "Productivite" / n for n in NOMS] + [maison / base / n for n in NOMS]
    for e in essais:
        if est_vault(e):
            return Path(e).expanduser()
    sys.exit("DevBrain introuvable. Demander son chemin à l'utilisateur, puis relancer avec "
             "--vault <chemin>, ou définir DEVBRAIN_PATH.")


def mettre_a_jour(vault: Path, forcer: bool = False) -> str:
    """Avance rapide depuis GitHub. Rend un avertissement si la copie est en retard ou si on n'a pas pu le vérifier.

    Une copie suivie par Syncthing (`.stfolder`) n'est pas touchée : le Mini-PC s'en charge.
    """
    if not (vault / ".git").is_dir() or (vault / ".stfolder").exists():
        return ""
    env = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_SSH_COMMAND": "ssh -o BatchMode=yes -o ConnectTimeout=5"}

    def g(*c: str) -> subprocess.CompletedProcess:
        return subprocess.run(["git", "-C", str(vault), *c], capture_output=True, text=True, encoding="utf-8",
                              errors="replace", env=env, timeout=15)
    try:
        if g("symbolic-ref", "--short", "HEAD").stdout.strip() != "main":
            return ""
        vu = vault / ".git" / "FETCH_HEAD"
        injoignable = False
        if forcer or not vu.exists() or time.time() - vu.stat().st_mtime > 600:
            injoignable = g("fetch", "-q", "origin", "main").returncode != 0
        retard = int(g("rev-list", "--count", "HEAD..origin/main").stdout or 0)
        if retard and g("merge", "-q", "--ff-only", "origin/main").returncode == 0:
            retard = 0
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return "DevBrain : GitHub injoignable, la copie locale est peut-être en retard."
    if retard:
        return f"DevBrain EN RETARD de {retard} commit(s) sur GitHub : travail local non commité ou non poussé. Le dire à l'utilisateur."
    return "DevBrain : GitHub injoignable, la copie locale est peut-être en retard." if injoignable else ""


def charge_index(vault: Path) -> list[dict]:
    return json.loads((vault / TEMOIN).read_text(encoding="utf-8"))["pages"]


# ------------------------------------------------------------------ recherche en langage courant
VIDES = set("""a ai au aux avec ce ces cette comment d dans de des du elle en entre est et etre faire faut il je
l la le les leur ma mes moi mon ne nos notre ou par pas plus pour qu que quel quelle quels quoi sa sans se ses si
son sont sur ta tes tout tous toute tres un une utiliser veux vers vos votre y outil outils meilleur meilleure""".split())
LITTERAL = .7   # poids de la question telle quelle face à un sens reconnu
POIDS = {"nom": 6.0, "alias": 5.0, "tags": 3.0, "pitch": 3.0, "chemin": 1.5, "corps": 1.0}


def plat(s: str) -> str:
    return unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()


def racine(m: str) -> str:
    """Racinisation grossière, suffisante pour rapprocher singulier/pluriel et familles de mots."""
    for fin in ("issements", "issement", "ations", "ation", "ements", "ement", "ments", "ment", "euses", "euse",
                "eurs", "eur", "antes", "ante", "ants", "ant", "ees", "ee", "es", "er", "ir", "re", "s", "e", "x"):
        if m.endswith(fin) and len(m) - len(fin) >= 4:
            return m[: -len(fin)]
    return m


def mots(s: str) -> list[str]:
    return [racine(m) for m in re.findall(r"[a-z0-9]+", plat(s)) if len(m) > 1 and m not in VIDES]


def lexique() -> list[tuple[list[list[str]], str]]:
    """`lexique.txt` : mots courants -> termes des fiches. Fichier absent : recherche littérale seule."""
    try:
        lignes = Path(__file__).with_name("lexique.txt").read_text(encoding="utf-8").splitlines()
    except OSError:
        return []
    regles = [l.split("=", 1) for l in lignes if "=" in l and not l.startswith("#")]
    return [([d.split() for d in plat(g).split(",")], t) for g, t in regles]


def traduit(question: str) -> list[str]:
    """Les termes techniques que la question décrit sans les nommer."""
    lus = re.findall(r"[a-z0-9]+", plat(question))
    present = lambda d: any(m in (d, d + "s") or (len(d) >= 4 and m.startswith(d)) for m in lus)
    return [t.strip() for groupes, t in lexique() if any(all(map(present, g)) for g in groupes)]


def corps(vault: Path, p: dict) -> str:
    try:
        t = (vault / p["path"]).read_text(encoding="utf-8")
    except OSError:
        return ""
    t = re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)
    t = re.sub(r"<!-- AUTO.*?START -->.*?<!-- AUTO.*?END -->", "", t, flags=re.S)
    # les renvois (Voir aussi, Ressources) citent les voisins : ils brouilleraient le classement
    return re.split(r"^## (?:Voir aussi|Ressources|Écosystème)", t, maxsplit=1, flags=re.M)[0]


def resume(vault: Path, p: dict) -> str:
    """Le pitch, sinon la première phrase utile : notions et comparatifs n'ont pas de pitch."""
    t = p.get("pitch") or next((l for l in corps(vault, p).splitlines()
                                if re.match(r"(?:[-*>] )?[*\[\w]", l) and len(l) > 30), "")
    return re.sub(r"\s+", " ", re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]|\*\*|^[->] ", r"\1", t)).strip()


def classe(vault: Path, pages: list[dict], question: str) -> list[tuple[float, dict]]:
    """BM25 sur le corps, plus un bonus par champ de l'en-tête et le lexique des mots courants. Aucun modèle, aucun index à tenir."""
    # la question telle quelle, puis chaque sens reconnu par le lexique : autant de classements ajoutés
    sens = [list(dict.fromkeys(mots(x))) for x in (question, *traduit(question))]
    q = list(dict.fromkeys(m for l in sens for m in l))
    if not q:
        return []
    docs, df, champs = [], Counter(), []
    for p in pages:
        c = Counter(mots(corps(vault, p)))
        ch = {"nom": set(mots(p.get("nom") or "")), "alias": set(mots(" ".join(map(str, p.get("alias") or [])))),
              "tags": set(mots(" ".join(map(str, p.get("tags") or [])))), "pitch": set(mots(p.get("pitch") or "")),
              "chemin": set(mots(p["path"]))}
        docs.append(c)
        champs.append(ch)
        for m in q:
            if c[m] or any(m in s for s in ch.values()):
                df[m] += 1
    n, moy = len(pages), sum(sum(c.values()) for c in docs) / max(1, len(pages))
    total = [0.0] * n
    for i, termes in enumerate(sens):
        notes = []
        for c, ch in zip(docs, champs):
            long, s, vus = sum(c.values()), 0.0, 0
            for m in termes:
                idf = math.log(1 + (n - df[m] + .5) / (df[m] + .5))
                tf = c[m]
                x = tf * 2.2 / (tf + 1.2 * (.25 + .75 * long / moy)) if tf else 0
                b = max((POIDS[k] for k, v in ch.items() if m in v), default=0)
                vus += bool(x or b)
                s += idf * (x + b)
            notes.append(s * vus / max(1, len(termes)))   # une page qui couvre toute la question passe devant
        haut = max(notes) or 1
        for j, s in enumerate(notes):
            total[j] += s / haut * (1 if i else LITTERAL)
    res = [(s, p) for s, p in zip(total, pages) if s]
    return sorted(res, key=lambda t: -t[0])


# ------------------------------------------------------------------ ce que les projets utilisent déjà
IGNORES = {"node_modules", "_hors_git", "dist", "build", "site-packages", "__pycache__"}


def projets(vault: Path) -> dict[str, set[str]]:
    """dépendance ou image Docker (normalisée) -> dépôts voisins du DevBrain qui la déclarent."""
    base = vault.resolve().parent.parent
    usage: dict[str, set[str]] = defaultdict(set)
    if base == Path.home() or not (base / "Productivite").exists():
        return usage      # pas l'arborescence habituelle : ne pas parcourir tout le disque
    for dossier, sous, fichiers in os.walk(base):
        d = Path(dossier)
        prof = len(d.relative_to(base).parts)
        sous[:] = [] if prof >= 5 else [s for s in sous if s not in IGNORES and not s.startswith(".")]
        if d == vault.resolve():
            sous[:] = []
            continue
        depot = next((x.name for x in (d, *d.parents) if x != base and (x / ".git").exists()), None)
        if not depot:
            continue
        for f in fichiers:
            motif = None
            if f == "pyproject.toml" or re.fullmatch(r"requirements.*\.txt", f):
                motif = r"""^\s*["']?([A-Za-z0-9][A-Za-z0-9._-]+)(?:\[[^\]]*\])?\s*(?:[=<>~!;"',]|$)"""
            elif re.fullmatch(r"(docker-)?compose.*\.ya?ml", f):
                motif = r"^\s*image:\s*[\"']?(?:[^\s\"':]*/)?([A-Za-z0-9._-]+)"
            if motif:
                try:
                    t = (d / f).read_text(encoding="utf-8", errors="ignore")
                except OSError:
                    continue
                for m in re.findall(motif, t, re.M):
                    if cle(m) == "minio" and "compose" not in f:
                        continue      # la librairie Python `minio` est un client S3 générique, pas le serveur
                    usage[cle(m)].add(depot)
    return usage


def cle(s: str) -> str:
    return re.sub(r"[-_. ]+", "-", plat(str(s))).strip("-")


def projets_de(p: dict, usage: dict[str, set[str]]) -> list[str]:
    if p.get("role") not in (None, "brique"):
        return []      # une notion (« OCR ») n'est pas une dépendance, même si un service porte son nom
    noms = {cle(p.get("nom") or "")} | {cle(a) for a in (p.get("alias") or [])}
    return sorted(set().union(*(usage.get(n, set()) for n in noms)))


# ------------------------------------------------------------------ retours d'expérience
def lit_retours(vault: Path, brique: str | None = None) -> list[tuple[str, str]]:
    out = []
    for f in sorted((vault / "AI" / "retours").glob("20*.md")):
        t = f.read_text(encoding="utf-8")
        b = re.search(r"^brique: (.+)$", t, re.M)
        ligne = re.search(r"^- 20\d\d-.*$", t, re.M)
        if ligne and (brique is None or (b and cle(b.group(1)) == cle(brique))):
            out.append((b.group(1) if b else "?", ligne.group(0)))
    return out


# Le dépôt DevBrain est public : rien de privé ne doit y entrer.
PRIVE = [(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", "une adresse e-mail"),
         (r"\b(?:10|127|172\.(?:1[6-9]|2\d|3[01])|192\.168)(?:\.\d{1,3}){2,3}\b", "une adresse IP privée"),
         (r"\b(?:sk-|ghp_|gho_|github_pat_|gsk_|hf_|AKIA|xox[bap]-)[\w-]{8,}", "une clé d'accès"),
         (r"(?i)\b(?:password|mot de passe|passwd|token|secret)\s*[:=]\s*\S+", "un secret"),
         (r"(?:/home/|/Users/|C:\\Users\\)\w+", "un chemin personnel")]


def trouve_page(pages: list[dict], nom: str) -> dict | None:
    c = cle(nom)
    return (next((p for p in pages if cle(p["nom"]) == c), None)
            or next((p for p in pages if c in {cle(a) for a in (p.get("alias") or [])}), None))


def proches_de(pages: list[dict], nom: str) -> list[str]:
    noms = {cle(p["nom"]): p["nom"] for p in pages}
    return [noms[c] for c in difflib.get_close_matches(cle(nom), noms, 4, .75)]


def cmd_noter(vault: Path, pages: list[dict], a) -> int:
    p = trouve_page(pages, a.brique)
    if not p:
        proches = ", ".join(proches_de(pages, a.brique) or [x["nom"] for _, x in classe(vault, pages, a.brique)[:5]])
        sys.exit(f"« {a.brique} » n'a pas de fiche. Proches : {proches or 'aucune'}. "
                 "Reprendre avec un nom exact, ou proposer la fiche (enrichir-brain).")
    un = lambda s: re.sub(r"\s+", " ", s).strip().rstrip(".")
    texte = f"{un(a.symptome)} : {un(a.correctif)}. (projet {un(a.projet)})"
    for motif, quoi in PRIVE:
        if re.search(motif, texte):
            sys.exit(f"Refusé : le texte contient {quoi}, et le DevBrain est public. Reformuler sans.")
    date = a.date or dt.date.today().isoformat()
    dt.date.fromisoformat(date)
    slug = "-".join(re.findall(r"[a-z0-9]+", plat(a.symptome))[:6])
    f = vault / "AI" / "retours" / f"{date}-{cle(p['nom'])}-{slug}.md"
    if f.exists():
        print(f"Déjà noté : {f.relative_to(vault)}")
        return 0
    f.parent.mkdir(parents=True, exist_ok=True)
    source = f"source: {un(a.source)}\n" if a.source else ""
    f.write_text(f"---\nbrique: {p['nom']}\nprojet: {un(a.projet)}\n{source}---\n\n- {date} — {texte}\n", encoding="utf-8")
    rel = f.relative_to(vault).as_posix()
    print(f"Noté : {rel}")
    if a.pousser:
        g = lambda *c: subprocess.run(["git", "-C", str(vault), *c], capture_output=True, text=True)
        # commits locaux d'un autre travail : un push les enverrait avec, peut-être à moitié faits
        en_cours = [x for x in g("diff", "--name-only", "@{u}...HEAD").stdout.splitlines() if not x.startswith("AI/retours/")]
        g("add", "--", rel)
        r = g("commit", "-m", f"retour({p['nom']}): {un(a.symptome)[:60]}", "--", rel)
        if r.returncode:
            sys.exit(f"Noté mais pas commité : {(r.stderr or r.stdout).strip()[-300:]}")
        if en_cours:
            print(f"Commité, PAS poussé : d'autres commits locaux attendent ({len(en_cours)} fichier(s)). Le dire à l'utilisateur.")
            return 0
        r = g("push")
        pourquoi = " ".join(l for l in r.stderr.splitlines() if not l.startswith("hint:"))[-200:]
        print("Commité et poussé." if not r.returncode else
              f"Commité, PAS poussé : {pourquoi}\nLe dire à l'utilisateur. La copie a divergé ou GitHub est injoignable : "
              "voir cloturer-brain (divergence), jamais --force ni rebase.")
    return 0


# ------------------------------------------------------------------ commandes
def cmd_chercher(vault: Path, pages: list[dict], a) -> int:
    gardes = [p for p in pages if p.get("role") != "hub" and (not a.role or p.get("role") == a.role)
              and (not a.categorie or (p.get("categorie") or "").startswith(a.categorie))]
    res = classe(vault, gardes, a.question)
    if not res:
        print("Rien dans le DevBrain. Reformuler (autre mot, terme anglais), sinon le dire : « hors DevBrain ».")
        return 1
    if sens := traduit(a.question):
        print("Compris aussi comme : " + " ; ".join(sens))
    elif len(mots(a.question)) > 4:
        print("Phrase longue non traduite : si rien ne convient, relancer avec 2 à 4 termes techniques.")
    usage = projets(vault)
    for s, p in res[: a.max]:
        u, r = projets_de(p, usage), lit_retours(vault, p["nom"])
        plus = "".join([" | DÉPRÉCIÉ" if p.get("maturite") == "deprecated" else "",
                        f" | déjà dans : {', '.join(u[:4])}{f' (+{len(u) - 4})' if len(u) > 4 else ''}" if u else "", f" | {len(r)} retour(s)" if r else ""])
        pitch = resume(vault, p)
        print(f"- [{p['role']}] {p['nom']}{plus}\n  {pitch[:170]}{'…' if len(pitch) > 170 else ''}\n  {p['path']}")
    return 0


def cmd_voir(vault: Path, pages: list[dict], a) -> int:
    p = trouve_page(pages, a.nom)
    if not p:
        print(f"Pas de page « {a.nom} ». Proches : {', '.join(proches_de(pages, a.nom)) or 'aucune'}. "
              f"Essayer aussi : chercher \"{a.nom}\"")
        return 1
    t = (vault / p["path"]).read_text(encoding="utf-8")
    if not a.entier:
        voulues = [a.section] if a.section else ["Définition", "Aperçu", "En pratique", "Prendre si", "Limites", "Pièges",
                                                 "Retours", "Ce qui départage", "Les critères", "Par critère", "Principe",
                                                 "MUST", "Contexte", "Stack", "Décisions clés", "Choisir"]
        # la ligne « On tranche sur » d'un comparatif précède le premier titre
        tete = "" if a.section else "".join(l + "\n\n" for l in t.splitlines() if l.startswith("> On tranche"))
        blocs = re.split(r"(?=^## )", re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S), flags=re.M)
        t = tete + "".join(b for b in blocs if any(plat(b[3:].split("\n")[0]).startswith(plat(v)) for v in voulues if b.startswith("## ")))
        t = t or "(section absente ; titres : " + ", ".join(b[3:].split("\n")[0] for b in blocs if b.startswith("## ")) + ")"
    u = projets_de(p, projets(vault))
    print(f"# {p['nom']} — {p['role']}, {p.get('maturite') or 'maturité non renseignée'} — {p['path']}")
    if u:
        print("Déjà dans tes projets : " + ", ".join(u))
    print(t.strip())
    for _, l in lit_retours(vault, p["nom"]):
        print("Retour en attente de rangement : " + l[2:])
    return 0


def cmd_projets(vault: Path, pages: list[dict], a) -> int:
    usage = projets(vault)
    if a.nom:
        p = trouve_page(pages, a.nom)
        l = projets_de(p, usage) if p else sorted(usage.get(cle(a.nom), []))
        print(f"{a.nom} : " + (", ".join(l) if l else "aucun projet ne le déclare")
              + (f"\nFiche : {p['path']}" if p else "\nPas de fiche à ce nom dans le DevBrain"))
        return 0
    l = sorted(((projets_de(p, usage), p["nom"]) for p in pages if p.get("role") == "brique"), key=lambda t: (-len(t[0]), t[1]))
    for u, nom in l:
        if u:
            print(f"{len(u):3} {nom} : {', '.join(u[:6])}{'…' if len(u) > 6 else ''}")
    return 0


def cmd_retours(vault: Path, _p, a) -> int:
    l = lit_retours(vault, a.nom)
    for b, t in l:
        print(f"[{b}] {t[2:]}")
    print(f"{len(l)} retour(s) en attente de rangement")
    return 0


def main() -> int:
    commun = argparse.ArgumentParser(add_help=False)
    commun.add_argument("--vault", default=argparse.SUPPRESS)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vault")
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("chercher", parents=[commun])
    c.add_argument("question")
    c.add_argument("--role", choices=["brique", "notion", "comparatif", "pattern", "rule"])
    c.add_argument("--categorie")
    c.add_argument("--max", type=int, default=8)
    v = sub.add_parser("voir", parents=[commun])
    v.add_argument("nom")
    v.add_argument("--section")
    v.add_argument("--entier", action="store_true")
    for n in ("projets", "retours"):
        sub.add_parser(n, parents=[commun]).add_argument("nom", nargs="?")
    n = sub.add_parser("noter", parents=[commun])
    for o in ("brique", "projet", "symptome", "correctif"):
        n.add_argument(f"--{o}", required=True)
    n.add_argument("--source", help="fichier du projet où c'est documenté")
    n.add_argument("--date", help="AAAA-MM-JJ, aujourd'hui par défaut")
    n.add_argument("--pousser", action="store_true", help="commite ce seul fichier et pousse")
    a = ap.parse_args()
    vault = trouve_vault(getattr(a, "vault", None))
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")   # console Windows
        sys.stderr.reconfigure(encoding="utf-8")
    if avis := mettre_a_jour(vault, forcer=a.cmd == "noter"):
        print(avis, file=sys.stderr)
    return globals()[f"cmd_{a.cmd}"](vault, charge_index(vault), a)


if __name__ == "__main__":
    raise SystemExit(main())
