# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""build_couleurs.py — colore l'arborescence d'Obsidian selon le `role:` de chaque page, sans plugin.

    uv run AI/scripts/build_couleurs.py            # réécrit la zone AUTO de roles.css
    uv run AI/scripts/build_couleurs.py --check    # n'écrit rien, sort en 2 s'il reste un écart

Obsidian ne met pas le frontmatter dans le HTML de l'explorateur : seul le CHEMIN y est, dans
`data-path`. Tant que briques et notions vivaient dans deux dossiers (`Dev/`, `Wiki/`), une règle
par dossier suffisait. Depuis la v3 elles partagent le dossier de leur sujet, donc le chemin ne dit
plus la nature : ce script lit `role:` dans chaque page et écrit la liste des chemins.

À relancer quand une page est créée, déplacée, ou change de `role:` ou de `maturite:` ;
`cloturer-brain` le fait à son étape 1.
"""
from __future__ import annotations

import sys
from pathlib import Path

import yaml

VAULT = Path(__file__).resolve().parents[2]
CSS = VAULT / ".obsidian" / "snippets" / "roles.css"
DEBUT, FIN = "/* AUTO:START */", "/* AUTO:END */"
HORS = {"AI", "Documentation", "Templates", "Projects", "docs"}
ROLES = ("hub", "comparatif", "brique", "notion", "pattern", "rule")


def frontmatter(page: Path) -> dict:
    texte = page.read_text(encoding="utf-8")
    if not texte.startswith("---\n"):
        return {}
    return yaml.safe_load(texte[4:].split("\n---", 1)[0]) or {}


def selecteurs(chemins: list[str]) -> str:
    propre = (c.replace("\\", "\\\\").replace('"', '\\"') for c in sorted(chemins))
    return ",\n".join(f'  [data-path="{c}"]' for c in propre)


def zone() -> str:
    par_role: dict[str, list[str]] = {r: [] for r in ROLES}
    abandonnes: list[str] = []
    for page in VAULT.rglob("*.md"):
        chemin = page.relative_to(VAULT)
        if chemin.parts[0] in HORS or chemin.parts[0].startswith("."):
            continue
        fm = frontmatter(page)
        if fm.get("role") in par_role:
            par_role[fm["role"]].append(chemin.as_posix())
            if fm.get("maturite") == "deprecated":
                abandonnes.append(chemin.as_posix())
    blocs = [
        f"/* {role} : {len(chemins)} */\n:is(.nav-file-title, .workspace-tab-header):is(\n"
        f"{selecteurs(chemins)}\n) {{ --role-color: var(--role-{role}); }}"
        for role, chemins in par_role.items() if chemins
    ]
    if abandonnes:
        blocs.append(f"/* outils abandonnés : {len(abandonnes)} */\n.nav-file-title:is(\n"
                     f"{selecteurs(abandonnes)}\n) .nav-file-title-content "
                     "{ text-decoration: line-through; opacity: 0.55; }")
    return "\n\n".join(blocs)


def main() -> int:
    ancien = CSS.read_text(encoding="utf-8")
    if ancien.count(DEBUT) != 1 or ancien.count(FIN) != 1:
        sys.exit(f"{CSS} : balises {DEBUT} … {FIN} absentes ou en double.")
    avant, reste = ancien.split(DEBUT)
    apres = reste.split(FIN)[1]
    nouveau = f"{avant}{DEBUT}\n{zone()}\n{FIN}{apres}"
    if nouveau == ancien:
        print("OK — les couleurs de l'arborescence sont à jour.")
        return 0
    if "--check" in sys.argv[1:]:
        print("ÉCART — relancer : uv run AI/scripts/build_couleurs.py")
        return 2
    CSS.write_text(nouveau, encoding="utf-8", newline="\n")
    print("OK — couleurs de l'arborescence réécrites.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
