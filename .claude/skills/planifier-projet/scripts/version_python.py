#!/usr/bin/env python3
"""version_python.py — la version de Python la plus récente que des packages acceptent vraiment.

    version_python.py torch pandas paddleocr
    version_python.py --projet .            # lit les dépendances du pyproject.toml

Rien n'est installé : `uv pip compile` résout chaque package, version de Python par version de
Python. Un package bloque dans deux cas : aucune version précompilée, ou — plus sournois — uv se
rabat en silence sur une vieille version. Le second se voit en comparant avec les autres Python.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

VERSIONS = ("3.15", "3.14", "3.13", "3.12")  # la plus récente stable en tête


def nom(besoin: str) -> str:
    return re.sub(r"[-_.]+", "-", re.split(r"[\s\[<>=!~;@]", besoin.strip(), maxsplit=1)[0]).lower()


def resout(besoins: list[str], python: str) -> dict[str, str] | None:
    """Les versions retenues, ou None si rien ne convient."""
    r = subprocess.run(
        ["uv", "pip", "compile", "-", "-q", "--no-config", "--no-header", "--no-annotate",
         "--only-binary", ":all:", "--python-version", python],
        input="\n".join(besoins), capture_output=True, text=True, timeout=120, check=False)
    if r.returncode:
        if "No solution found" not in r.stderr or "not found in the package registry" in r.stderr:  # réseau, nom inconnu… : ce n'est pas un verdict
            sys.exit(f"uv a échoué pour {besoins} sous Python {python} :\n{r.stderr.strip()}")
        return None
    return {nom(l): l.split("==")[1].split()[0] for l in r.stdout.splitlines() if "==" in l}


def cle(version: str) -> tuple[int, ...]:
    return tuple(int(x) for x in re.findall(r"\d+", version))


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("packages", nargs="*")
    p.add_argument("--projet", type=Path)
    a = p.parse_args()
    besoins = list(a.packages)
    if a.projet:
        besoins += tomllib.loads((a.projet / "pyproject.toml").read_text(encoding="utf-8"))["project"].get("dependencies", [])
    if not besoins:
        p.error("donner des packages, ou --projet <dossier>")

    with ThreadPoolExecutor(8) as pool:
        futurs = {(b, v): pool.submit(resout, [b], v) for b in besoins for v in VERSIONS}
        seuls = {k: f.result() for k, f in futurs.items()}
        ensemble = dict(zip(VERSIONS, pool.map(lambda v: resout(besoins, v), VERSIONS)))

    retenue = None
    for v in VERSIONS:
        blocages = []
        for b in besoins:
            trouvees = {w: seuls[b, w][nom(b)] for w in VERSIONS if seuls[b, w]}
            if not trouvees:
                continue  # jamais précompilé : ne départage pas les versions de Python
            meilleure = max(trouvees.values(), key=cle)
            if v not in trouvees:
                blocages.append(f"{nom(b)} (rien de précompilé)")
            elif cle(trouvees[v])[:2] < cle(meilleure)[:2]:
                blocages.append(f"{nom(b)} (bloqué en {trouvees[v]}, ailleurs {meilleure})")
        jamais = [b for b in besoins if not any(seuls[b, w] for w in VERSIONS)]
        if not blocages and not jamais and ensemble[v] is None:
            blocages.append("ces packages ne vont pas ensemble")
        print(f"Python {v} : " + ("OK" if not blocages else "non — " + ", ".join(blocages)))
        if not blocages and retenue is None:
            retenue = v
    if jamais:
        print("À vérifier à l'installation (jamais précompilé) : " + ", ".join(map(nom, jamais)))
    print(f"\n=> Python {retenue}" if retenue else "\n=> aucune version ne convient à tous : voir les blocages")
    return 0 if retenue else 1


if __name__ == "__main__":
    raise SystemExit(main())
