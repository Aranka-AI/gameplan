"""Vult het Personal Plan-template van Aranka in Business.

Gebruik:
    python3 vul_personal_plan.py gegevens.json "Personal Plan 2027 - Naam.xlsx"

Het template staat in ../assets/personal-plan-template.xlsx (naast deze map).

gegevens.json:
{
  "naam": "Sanne",
  "jaar": 2027,
  "drie_jaar": {
    "home": "...",
    "business_persoonlijk": "...", "business_zakelijk": "...",
    "financieel_persoonlijk": "...", "financieel_zakelijk": "...",
    "mindset_persoonlijk": "...", "mindset_zakelijk": "...",
    "metime": "...",
    "milestones_persoonlijk": "...", "milestones_zakelijk": "..."
  },
  "een_jaar": { ...dezelfde sleutels... }
}

Een sleutel die ontbreekt of leeg is, blijft een leeg vak.
"""
import json
import sys
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Font

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "personal-plan-template.xlsx"
VAKKEN = {  # sleutel: (kolom, rij in het blok 3 jaar); het blok 1 jaar ligt 9 rijen lager
    "home": ("B", 4),
    "business_persoonlijk": ("B", 5), "business_zakelijk": ("F", 5),
    "financieel_persoonlijk": ("B", 6), "financieel_zakelijk": ("F", 6),
    "mindset_persoonlijk": ("B", 7), "mindset_zakelijk": ("F", 7),
    "metime": ("B", 8),
    "milestones_persoonlijk": ("B", 9), "milestones_zakelijk": ("F", 9),
}


def main(gegevens_pad, uit_pad):
    g = json.loads(Path(gegevens_pad).read_text(encoding="utf-8"))
    wb = openpyxl.load_workbook(TEMPLATE)
    ws = wb["Personal Plan INVULLEN"]
    jaar, naam = int(g["jaar"]), g.get("naam", "").strip()
    ws["A1"].value = f"PERSONAL PLAN {jaar}" + (f" · {naam}" if naam else "")
    ws["A2"].value = f"3 jaar · eind {jaar + 2}"
    ws["A11"].value = f"1 jaar · eind {jaar}"
    for blok, verschuiving in (("drie_jaar", 0), ("een_jaar", 9)):
        teksten = g.get(blok, {})
        for sleutel, (k, r) in VAKKEN.items():
            c = ws[f"{k}{r + verschuiving}"]
            tekst = (teksten.get(sleutel) or "").strip()
            c.value = tekst or None
            c.font = Font(name="Verdana", size=10)
            c.alignment = Alignment(wrap_text=True, vertical="top", horizontal="left", indent=1)
    onbekend = {s for b in ("drie_jaar", "een_jaar") for s in g.get(b, {})} - set(VAKKEN)
    if onbekend:
        sys.exit(f"Onbekende sleutels: {', '.join(sorted(onbekend))}")
    wb.active = wb.sheetnames.index("Personal Plan INVULLEN")
    wb.save(uit_pad)
    print(f"opgeslagen: {uit_pad}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
