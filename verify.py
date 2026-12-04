import json
import zipfile
from pathlib import Path

p = Path(__file__).parent / "capas"
for f in sorted(p.glob("*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    print(f"{f.name}: {len(d['techniques'])} tecnicas")

z = zipfile.ZipFile(Path(__file__).parent / "ATTACK_ComercioElectronico_Figueroa_Chile.zip")
print("ZIP:", z.namelist())
pdf = Path(__file__).parent / "ATTACK_ComercioElectronico_Figueroa_Chile.pdf"
print("PDF size KB:", round(pdf.stat().st_size / 1024, 1))

s6 = {t["techniqueID"] for t in json.loads((p / "FIN6_G0037.json").read_text(encoding="utf-8"))["techniques"]}
s7 = {t["techniqueID"] for t in json.loads((p / "FIN7_G0046.json").read_text(encoding="utf-8"))["techniques"]}
s13 = {t["techniqueID"] for t in json.loads((p / "FIN13_G1016.json").read_text(encoding="utf-8"))["techniques"]}
for tid in ["T1053.005", "T1021.001", "T1047", "T1005", "T1547.001"]:
    print(tid, sum([tid in s6, tid in s7, tid in s13]))
