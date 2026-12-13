"""Vult het jaarplan-template van Aranka in Business met de gegevens uit het gesprek.

Gebruik:
    python3 vul_jaarplan.py gegevens.json "Jaarplan 2027 - Naam.xlsx"

Het template staat in ../assets/jaarplan-template.xlsx (naast deze map).
Na het vullen drukt het script per maand omzet, kosten en winst af, zelf uitgerekend
uit de gegevens. Vergelijk dat met je eigen berekening.

gegevens.json:
{
  "jaar": 2027,
  "producten": [
    {"naam": "Masterclass Salespage", "categorie": "gratis", "timing": "elke maand live",
     "aantal_jaar": 900, "opmerking": "aanname: 75 aanmeldingen per maand"},
    {"naam": "Copy Club", "categorie": "kern", "prijs": 1997, "timing": "elke maand",
     "opmerking": ""}
  ],
  "begroting": {"1": {"Copy Club": 2}, "2": {"Copy Club": 3}},
  "kosten": {"1": 1800, "2": 1800},
  "teksten": {"1": {"actie": "...", "doen": "..."}}
}

categorie: gratis, instap, kern, premium of extra (bestaande klanten en termijnen).
prijs: exclusief btw. Bij termijnen de prijs van één termijn.
aantal_jaar: alleen voor gratis producten (verwachte aanmeldingen); betaalde producten
tellen hun aantal zelf op uit de begroting per maand.
"""
import json
import sys
import copy
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "jaarplan-template.xlsx"
CAT_RIJEN = {"gratis": range(3, 8), "instap": range(9, 14), "kern": range(15, 20),
             "premium": range(21, 26), "extra": range(27, 32)}
KWARTAAL_START = (1, 42, 83, 124)
MAAND_KOLOM = ("C", "K", "S")  # begroting: product, aantal, prijs, omzet = C D E F
REAL_KOLOM = ("G", "O", "W")


def kol(letter, plus):
    from openpyxl.utils import column_index_from_string, get_column_letter
    return get_column_letter(column_index_from_string(letter) + plus)


def maandplek(maand):
    m = int(maand) - 1
    return KWARTAAL_START[m // 3], MAAND_KOLOM[m % 3], REAL_KOLOM[m % 3]


def main(gegevens_pad, uit_pad):
    g = json.loads(Path(gegevens_pad).read_text(encoding="utf-8"))
    wb = openpyxl.load_workbook(TEMPLATE)
    of, jp = wb["OFFER SUITE"], wb["JAARPLAN"]

    # Offer Suite
    of["A26"].value = "Extra: bestaande klanten en termijnen"
    of["F1"].value = "Opmerking"
    of["F1"]._style = copy.copy(of["E1"]._style)
    of.column_dimensions["F"].width = 40
    plek = {}
    vrij = {k: list(v) for k, v in CAT_RIJEN.items()}
    for p in g["producten"]:
        cat = p["categorie"]
        if not vrij.get(cat):
            sys.exit(f"Geen plek meer in categorie {cat} (maximaal 5 producten per categorie).")
        r = vrij[cat].pop(0)
        plek[p["naam"]] = r
        of[f"A{r}"].value = p["naam"]
        of[f"B{r}"].value = p.get("timing") or None
        of[f"D{r}"].value = p.get("prijs", 0) or 0
        if cat == "gratis":
            of[f"C{r}"].value = p.get("aantal_jaar") or None
        else:
            of[f"C{r}"].value = (f'=IF(A{r}="",0,SUMIF(JAARPLAN!C:C,A{r},JAARPLAN!D:D)'
                                 f'+SUMIF(JAARPLAN!K:K,A{r},JAARPLAN!L:L)'
                                 f'+SUMIF(JAARPLAN!S:S,A{r},JAARPLAN!T:T))')
        if p.get("opmerking"):
            of[f"F{r}"].value = p["opmerking"]
            of[f"F{r}"].alignment = Alignment(wrap_text=True, vertical="top")

    betaald = [p["naam"] for p in g["producten"] if p["categorie"] != "gratis"]
    if len(betaald) > 20:
        sys.exit("Meer dan 20 betaalde producten past niet in een maand van het jaarplan.")

    # Jaarplan: per maand dezelfde productregels, naam en prijs uit de Offer Suite
    for maand in range(1, 13):
        s, b, w = maandplek(maand)
        aantallen = g.get("begroting", {}).get(str(maand), {})
        for i, naam in enumerate(betaald):
            r, ro = s + 2 + i, plek[naam]
            for k in (b, w):
                jp[f"{k}{r}"].value = f"='OFFER SUITE'!A{ro}"
                jp[f"{kol(k, 2)}{r}"].value = f"='OFFER SUITE'!D{ro}"
            jp[f"{kol(b, 1)}{r}"].value = aantallen.get(naam) or None
        onbekend = set(aantallen) - set(betaald)
        if onbekend:
            sys.exit(f"Maand {maand}: onbekende producten in de begroting: {', '.join(onbekend)}")
        kosten = g.get("kosten", {}).get(str(maand))
        jp[f"{kol(b, 3)}{s + 24}"].value = kosten if kosten is not None else None
        tekst = g.get("teksten", {}).get(str(maand), {})
        for rij, sleutel in ((s + 26, "actie"), (s + 29, "doen")):
            if tekst.get(sleutel):
                c = jp[f"{b}{rij}"]
                c.value = tekst[sleutel]
                c.alignment = Alignment(wrap_text=True, vertical="top", horizontal="left")

    wb.save(uit_pad)

    # Eigen controle, los van Excel
    prijs = {p["naam"]: p.get("prijs", 0) or 0 for p in g["producten"]}
    namen = ["jan", "feb", "mrt", "apr", "mei", "jun", "jul", "aug", "sep", "okt", "nov", "dec"]
    t_o = t_k = 0
    print("maand   omzet    kosten   winst")
    for maand in range(1, 13):
        omzet = sum(prijs[n] * a for n, a in g.get("begroting", {}).get(str(maand), {}).items())
        kosten = g.get("kosten", {}).get(str(maand)) or 0
        t_o += omzet
        t_k += kosten
        print(f"{namen[maand - 1]:5} {omzet:9.0f} {kosten:9.0f} {omzet - kosten:9.0f}")
    print(f"totaal {t_o:8.0f} {t_k:9.0f} {t_o - t_k:9.0f}")
    print(f"opgeslagen: {uit_pad}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
