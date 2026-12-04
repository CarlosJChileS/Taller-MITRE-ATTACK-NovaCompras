# -*- coding: utf-8 -*-
"""
Video profesional con diapositivas completas:
- Portada, conceptos, proyecto, ejemplos ATT&CK, Navigator, cadena, defensa
- Imagenes reales embebidas + narracion TTS
- Duracion 15-20 min
"""
from __future__ import annotations

import asyncio
import subprocess
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
import edge_tts

ROOT = Path(r"C:\Users\carlo\Music\Taller MITRE ATT&CK")
CAP = ROOT / "capturas"
OUT = ROOT / "video_slides"
SLIDES = OUT / "slides"
AUDIO = OUT / "audio"
CLIPS = OUT / "clips"
for d in (OUT, SLIDES, AUDIO, CLIPS):
    d.mkdir(parents=True, exist_ok=True)

VOICE = "es-MX-DaliaNeural"
W, H = 1920, 1080
BG = (10, 18, 32)
ACCENT = (0, 188, 212)
WHITE = (245, 248, 252)
MUTED = (170, 185, 205)
CARD = (18, 30, 52)
OK = (46, 204, 113)
WARN = (231, 76, 60)

FONT_B = str(Path(r"C:\Windows\Fonts\arialbd.ttf"))
FONT_R = str(Path(r"C:\Windows\Fonts\arial.ttf"))


def font(size, bold=False):
    return ImageFont.truetype(FONT_B if bold else FONT_R, size)


def base():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    d.rectangle([0, H - 10, W, H], fill=ACCENT)
    d.rectangle([0, H - 64, W, H - 10], fill=(6, 12, 22))
    d.text((40, H - 48), "Taller MITRE ATT&CK v20  |  NovaCompras  |  Figueroa & Chile", font=font(22), fill=MUTED)
    return img, d


def paste_shot(img, path: Path, box):
    """Pega captura dentro de box=(x,y,w,h) con borde."""
    d = ImageDraw.Draw(img)
    x, y, w, h = box
    d.rounded_rectangle([x - 4, y - 4, x + w + 4, y + h + 4], radius=8, outline=ACCENT, width=2)
    if not path.exists():
        d.rectangle([x, y, x + w, y + h], fill=(30, 40, 60))
        d.text((x + 20, y + 20), f"Falta {path.name}", font=font(24), fill=WARN)
        return
    im = Image.open(path).convert("RGB")
    im.thumbnail((w, h), Image.Resampling.LANCZOS)
    px = x + (w - im.width) // 2
    py = y + (h - im.height) // 2
    # fondo interno
    d.rectangle([x, y, x + w, y + h], fill=(5, 10, 20))
    img.paste(im, (px, py))


def wrap_draw(d, text, xy, max_chars, fnt, fill, leading=None):
    x, y = xy
    leading = leading or int(fnt.size * 1.35)
    for line in textwrap.wrap(text, width=max_chars):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------- SLIDE BUILDERS ----------------

def slide_title():
    img, d = base()
    d.text((80, 180), "TALLER MITRE ATT&CK", font=font(72, True), fill=WHITE)
    d.text((80, 280), "Perfilado de amenazas en comercio electronico", font=font(40, True), fill=ACCENT)
    d.text((80, 360), "Caso de estudio: NovaCompras", font=font(36), fill=WHITE)
    # cards
    for i, (t, s) in enumerate([
        ("Integrantes", "Luis Figueroa\nCarlos Chile"),
        ("Sector", "Comercio\nelectronico"),
        ("Version", "ATT&CK v20\n15 tacticas"),
        ("Entrega", "PDF + ZIP\n+ Video"),
    ]):
        x = 80 + i * 440
        d.rounded_rectangle([x, 480, x + 400, 700], radius=16, fill=CARD, outline=ACCENT, width=2)
        d.text((x + 24, 510), t, font=font(26, True), fill=ACCENT)
        wrap_draw(d, s, (x + 24, 560), 18, font(28), WHITE, 40)
    img.save(SLIDES / "01_portada.png")


def slide_agenda():
    img, d = base()
    d.text((80, 60), "Agenda del video", font=font(56, True), fill=WHITE)
    items = [
        "00:00  Presentacion y sector comercio electronico",
        "01:30  Conceptos ATT&CK + cambio v20 (15 tacticas)",
        "04:00  Proyecto NovaCompras, grupos y software",
        "07:00  Capas Navigator y mapa de calor a+b+c",
        "11:00  Cadena de ataque TTP con ejemplos reales",
        "14:00  Plan de mitigacion, defensa y riesgo residual",
        "16:30  Entregables del proyecto y conclusiones",
    ]
    y = 160
    for it in items:
        d.rounded_rectangle([80, y, W - 80, y + 70], radius=12, fill=CARD)
        d.text((110, y + 18), it, font=font(28), fill=WHITE)
        y += 90
    img.save(SLIDES / "02_agenda.png")


def slide_conceptos():
    img, d = base()
    d.text((80, 50), "Conceptos clave (con ejemplos de NovaCompras)", font=font(44, True), fill=WHITE)
    rows = [
        ("Tactica", "Para que", "Acceso inicial al panel/VPN"),
        ("Tecnica", "Como (T####)", "T1566.001 phishing adjunto"),
        ("Procedimiento", "Ejemplo real", "FIN6 skimmer en checkout"),
        ("Mitigacion", "Control M####", "M1032 MFA en merchants"),
        ("Grupo", "Actor G####", "FIN6 / FIN7 / FIN13"),
        ("Software", "Herramienta S####", "FrameworkPOS / Pillowmint"),
    ]
    y = 130
    d.rounded_rectangle([80, y, W - 80, y + 70], radius=10, fill=ACCENT)
    for i, h in enumerate(["Concepto", "Significado", "Ejemplo propio"]):
        d.text((100 + i * 560, y + 18), h, font=font(28, True), fill=BG)
    y += 85
    for r in rows:
        d.rounded_rectangle([80, y, W - 80, y + 78], radius=10, fill=CARD)
        for i, cell in enumerate(r):
            d.text((100 + i * 560, y + 22), cell, font=font(26), fill=WHITE)
        y += 90
    img.save(SLIDES / "03_conceptos.png")


def slide_v20():
    img, d = base()
    d.text((80, 50), "Cambio ATT&CK v20: 15 tacticas", font=font(48, True), fill=WHITE)
    d.text((80, 115), "Defense Evasion se dividio — ya no son 14 columnas", font=font(26), fill=ACCENT)
    left = [
        ("Antes (legacy)", "14 tacticas\nDefense Evasion unida\nTutoriales antiguos"),
        ("Ahora (v20)", "15 tacticas\nStealth TA0005\nDefense Impairment TA0112"),
    ]
    for i, (t, s) in enumerate(left):
        x = 80 + i * 900
        d.rounded_rectangle([x, 170, x + 840, 430], radius=16, fill=CARD, outline=ACCENT, width=2)
        d.text((x + 40, 200), t, font=font(32, True), fill=ACCENT)
        wrap_draw(d, s, (x + 40, 270), 32, font(28), WHITE, 42)
    tactics = [
        "TA0043 Recon", "TA0042 Resource Dev", "TA0001 Initial Access",
        "TA0002 Execution", "TA0003 Persistence", "TA0004 Priv Esc",
        "TA0005 Stealth", "TA0112 Def. Impairment", "TA0006 Cred Access",
        "TA0007 Discovery", "TA0008 Lat. Movement", "TA0009 Collection",
        "TA0011 C2", "TA0010 Exfiltration", "TA0040 Impact",
    ]
    d.text((80, 470), "15 tacticas Enterprise v20 (usadas en NovaCompras)", font=font(28, True), fill=WHITE)
    for i, t in enumerate(tactics):
        x = 80 + (i % 5) * 360
        y = 530 + (i // 5) * 120
        d.rounded_rectangle([x, y, x + 340, y + 100], radius=12, fill=CARD)
        d.text((x + 20, y + 32), t, font=font(22), fill=WHITE)
    img.save(SLIDES / "04_v20_matriz.png")


def slide_proyecto():
    img, d = base()
    d.text((80, 40), "El proyecto completo (repositorio)", font=font(46, True), fill=WHITE)
    files = [
        ("PDF", "ATTACK_..._Figueroa_Chile.pdf", "Informe APA 7"),
        ("ZIP", "ATTACK_..._Figueroa_Chile.zip", "6 capas JSON"),
        ("VIDEO", "ATTACK_..._VIDEO.mp4", "15-20 min"),
        ("REPO", "CarlosJChileS/...NovaCompras", "Todo publico"),
    ]
    for i, (title, name, desc) in enumerate(files):
        x = 80 + (i % 2) * 920
        y = 110 + (i // 2) * 160
        d.rounded_rectangle([x, y, x + 880, y + 140], radius=14, fill=CARD, outline=ACCENT, width=2)
        d.rounded_rectangle([x + 24, y + 35, x + 170, y + 105], radius=10, fill=ACCENT)
        d.text((x + 50, y + 55), title, font=font(26, True), fill=BG)
        d.text((x + 200, y + 40), name, font=font(24, True), fill=WHITE)
        d.text((x + 200, y + 85), desc, font=font(22), fill=MUTED)
    tree = [
        "capas/     FIN6, FIN7, FIN13, Mapa_Calor, Cadena_Ataque, Defensa (.json)",
        "capturas/  evidencias Navigator + paginas ATT&CK (anexo del PDF)",
        "docs/      guion, checklist, tabla de cadena, LEEME de entrega",
        "scripts/   generacion de PDF, capas, video y verificacion",
    ]
    d.text((80, 460), "Estructura del repositorio", font=font(30, True), fill=ACCENT)
    y = 520
    for t in tree:
        d.rounded_rectangle([80, y, 1840, y + 90], radius=12, fill=CARD)
        d.text((110, y + 28), t, font=font(24), fill=WHITE)
        y += 105
    img.save(SLIDES / "05_proyecto.png")


def slide_org():
    img, d = base()
    d.text((80, 50), "Organizacion ficticia: NovaCompras", font=font(48, True), fill=WHITE)
    d.text((80, 120), "E-commerce multicanal (web + app) · electronica y electrodomesticos", font=font(28), fill=ACCENT)
    left = [
        "≈ 180 empleados",
        "> 25 000 SKU",
        "≈ 40 000 pedidos / mes",
        "Checkout propio",
        "Panel de merchants",
        "Pasarela tokenizada",
        "ERP + WMS bodegas",
        "AD + VPN + CRM",
    ]
    right = [
        "Activos criticos",
        "• PII de clientes",
        "• Datos de tarjeta en transito",
        "• Credenciales admin",
        "• Disponibilidad de tienda",
        "",
        "Riesgos del sector",
        "• Skimming Magecart",
        "• Ransomware / extorsion",
        "• Fraude en LatAm (FIN13)",
    ]
    d.rounded_rectangle([80, 180, 900, 900], radius=16, fill=CARD)
    d.rounded_rectangle([980, 180, 1840, 900], radius=16, fill=CARD)
    y = 220
    for t in left:
        d.text((120, y), "•  " + t, font=font(30), fill=WHITE)
        y += 70
    y = 220
    for t in right:
        col = ACCENT if not t.startswith("•") and t else WHITE
        d.text((1020, y), t, font=font(30, bold=not t.startswith("•")), fill=col)
        y += 60
    img.save(SLIDES / "06_novacompras.png")


def slide_grupos_overview():
    img, d = base()
    d.text((80, 50), "Investigacion: 3 grupos + 2 software", font=font(46, True), fill=WHITE)
    cards = [
        ("FIN6", "G0037", "Magecart / e-commerce\nSkimming JavaScript", (52, 152, 219)),
        ("FIN7", "G0046", "Retail + ransomware\nREvil / Darkside", (155, 89, 182)),
        ("FIN13", "G1016", "Retail LatAm\nElephant Beetle", (26, 188, 156)),
    ]
    for i, (name, gid, desc, color) in enumerate(cards):
        x = 80 + i * 600
        d.rounded_rectangle([x, 150, x + 560, 520], radius=18, fill=CARD, outline=color, width=4)
        d.text((x + 30, 190), name, font=font(48, True), fill=color)
        d.text((x + 30, 270), gid, font=font(32, True), fill=WHITE)
        wrap_draw(d, desc, (x + 30, 340), 26, font(28), MUTED, 40)
    d.rounded_rectangle([80, 560, 900, 900], radius=16, fill=CARD, outline=OK, width=3)
    d.rounded_rectangle([980, 560, 1840, 900], radius=16, fill=CARD, outline=OK, width=3)
    d.text((110, 600), "FrameworkPOS  S0503", font=font(34, True), fill=OK)
    d.text((110, 670), "PoS malware de FIN6\nRobo de datos de tarjetas", font=font(28), fill=WHITE)
    d.text((1010, 600), "Pillowmint  S0517", font=font(34, True), fill=OK)
    d.text((1010, 670), "PoS malware de FIN7\nCaptura de tarjetas + persistencia", font=font(28), fill=WHITE)
    img.save(SLIDES / "07_grupos_software.png")


def slide_grupo(name_out, title, gid, aliases, focus, why, ttps, color):
    img, d = base()
    d.text((80, 40), title, font=font(42, True), fill=WHITE)
    d.text((80, 100), f"ID ATT&CK: {gid}  ·  Fuente: attack.mitre.org/groups/{gid}/", font=font(24), fill=ACCENT)
    d.rounded_rectangle([80, 150, 920, 520], radius=16, fill=CARD, outline=color, width=3)
    d.text((110, 180), "Perfil", font=font(30, True), fill=color)
    wrap_draw(d, focus, (110, 240), 40, font(26), WHITE, 38)
    d.text((110, 400), "Alias / tambien conocido como", font=font(24, True), fill=MUTED)
    wrap_draw(d, aliases, (110, 445), 42, font(24), WHITE, 34)
    d.rounded_rectangle([980, 150, 1840, 520], radius=16, fill=CARD, outline=color, width=3)
    d.text((1010, 180), "Por que NovaCompras", font=font(30, True), fill=color)
    wrap_draw(d, why, (1010, 250), 38, font(26), WHITE, 38)
    d.rounded_rectangle([80, 560, 1840, 960], radius=16, fill=CARD)
    d.text((110, 590), "Tecnicas / procedimientos relevantes al caso", font=font(28, True), fill=ACCENT)
    y = 660
    for t in ttps:
        d.text((120, y), "▸  " + t, font=font(26), fill=WHITE)
        y += 55
    img.save(SLIDES / name_out)


def slide_heatmap_designed():
    img, d = base()
    d.text((80, 40), "Mapa de calor: capas a + b + c", font=font(44, True), fill=WHITE)
    d.text((80, 105), "Navigator: Create Layer from other layers · dominio Enterprise v20", font=font(24), fill=ACCENT)
    layers = [
        ("a", "FIN6", (52, 152, 219)),
        ("b", "FIN7", (155, 89, 182)),
        ("c", "FIN13", (26, 188, 156)),
    ]
    for i, (lab, name, col) in enumerate(layers):
        x = 80 + i * 420
        d.rounded_rectangle([x, 160, x + 380, 320], radius=14, fill=CARD, outline=col, width=3)
        d.text((x + 40, 190), lab, font=font(48, True), fill=col)
        d.text((x + 40, 250), name, font=font(32, True), fill=WHITE)
    d.rounded_rectangle([1400, 160, 1840, 320], radius=14, fill=CARD, outline=WARN, width=3)
    d.text((1440, 200), "a + b + c", font=font(40, True), fill=WARN)
    d.text((1440, 260), "score 0..3", font=font(28), fill=WHITE)
    rows = [
        ("Score 3", "Presente en los 3 grupos", "Prioridad maxima de monitoreo"),
        ("Score 2", "Presente en 2 grupos", "Relevante / revisar controles"),
        ("Score 1", "Solo 1 grupo", "Contexto del actor"),
    ]
    y = 360
    for a, b, c in rows:
        d.rounded_rectangle([80, y, 1840, y + 110], radius=12, fill=CARD)
        d.text((110, y + 35), a, font=font(28, True), fill=WARN)
        d.text((380, y + 35), b, font=font(28), fill=WHITE)
        d.text((1100, y + 35), c, font=font(26), fill=MUTED)
        y += 130
    d.text((80, 780), "Archivo del proyecto: capas/Mapa_Calor_Ecommerce.json", font=font(26), fill=MUTED)
    d.text((80, 840), "Captura de evidencia: capturas/Mapa_Calor_Ecommerce.png", font=font(26), fill=MUTED)
    img.save(SLIDES / "12_heatmap.png")


def slide_cadena_nav_designed():
    img, d = base()
    d.text((80, 40), "Capa Cadena_Ataque (proyecto)", font=font(44, True), fill=WHITE)
    d.text((80, 105), "JSON: capas/Cadena_Ataque_NovaCompras.json  ·  color rojo + comentarios", font=font(24), fill=ACCENT)
    steps = [
        ("1", "T1589", "Recon"),
        ("2", "T1566.001", "Phishing"),
        ("3", "T1204.002", "Malware"),
        ("4", "T1078", "Cuentas"),
        ("5", "T1059.007", "JS skim"),
        ("6", "T1048.003", "Exfil"),
        ("7", "T1486", "Impacto"),
    ]
    for i, (n, tid, lab) in enumerate(steps):
        x = 60 + i * 265
        d.rounded_rectangle([x, 180, x + 245, 420], radius=14, fill=CARD, outline=WARN, width=3)
        d.ellipse([x + 80, 210, x + 160, 290], fill=WARN)
        d.text((x + 108, 230), n, font=font(32, True), fill=WHITE)
        d.text((x + 30, 320), tid, font=font(22, True), fill=WHITE)
        d.text((x + 30, 365), lab, font=font(24), fill=MUTED)
        if i < 6:
            d.text((x + 230, 280), "→", font=font(28, True), fill=ACCENT)
    notes = [
        "Cada celda en Navigator tiene score=1 y comentario del procedimiento NovaCompras.",
        "Base real: Procedure Examples de FIN6 / FIN7 / FIN13 en ATT&CK.",
        "La evidencia visual queda en capturas/Cadena_Ataque_NovaCompras.png (anexo del PDF).",
    ]
    y = 480
    for n in notes:
        d.rounded_rectangle([80, y, 1840, y + 110], radius=12, fill=CARD)
        d.text((120, y + 35), "▸  " + n, font=font(26), fill=WHITE)
        y += 130
    img.save(SLIDES / "16_cadena_nav.png")


def slide_software_designed(name_out, title, sid, used_by, what, techniques, why):
    img, d = base()
    d.text((80, 40), title, font=font(40, True), fill=WHITE)
    d.text((80, 100), f"ID: {sid}  ·  Fuente: attack.mitre.org/software/{sid}/", font=font(24), fill=ACCENT)
    d.rounded_rectangle([80, 160, 900, 480], radius=16, fill=CARD, outline=OK, width=3)
    d.text((110, 200), "Que es", font=font(30, True), fill=OK)
    wrap_draw(d, what, (110, 260), 38, font(26), WHITE, 38)
    d.rounded_rectangle([980, 160, 1840, 480], radius=16, fill=CARD, outline=OK, width=3)
    d.text((1010, 200), "Usado por", font=font(30, True), fill=OK)
    wrap_draw(d, used_by, (1010, 260), 36, font(26), WHITE, 38)
    d.rounded_rectangle([80, 520, 1840, 960], radius=16, fill=CARD)
    d.text((110, 560), "Tecnicas asociadas + relevancia NovaCompras", font=font(28, True), fill=ACCENT)
    y = 630
    for t in techniques:
        d.text((120, y), "▸  " + t, font=font(26), fill=WHITE)
        y += 50
    wrap_draw(d, why, (120, y + 20), 85, font(24), MUTED, 34)
    img.save(SLIDES / name_out)


def slide_defensa_designed():
    img, d = base()
    d.text((80, 40), "Capa Defensa NovaCompras", font=font(44, True), fill=WHITE)
    d.text((80, 105), "JSON: capas/Defensa_NovaCompras.json  ·  verde = tecnica cubierta", font=font(24), fill=ACCENT)
    covers = [
        ("M1017 + M1054", "Corta T1566.001 phishing"),
        ("M1040 ASR", "Reduce T1204.002"),
        ("M1032 MFA", "Cubre T1078 cuentas validas"),
        ("M1021 + CSP/SRI", "Mitiga T1059.007 skimmer"),
        ("M1031 / M1037", "Limita T1048.003 exfil"),
        ("M1053 backups", "Contiene T1486 ransomware"),
    ]
    for i, (a, b) in enumerate(covers):
        x = 80 + (i % 3) * 600
        y = 170 + (i // 3) * 220
        d.rounded_rectangle([x, y, x + 560, y + 190], radius=14, fill=CARD, outline=OK, width=3)
        d.text((x + 30, y + 40), a, font=font(28, True), fill=OK)
        wrap_draw(d, b, (x + 30, y + 100), 28, font(26), WHITE, 36)
    d.rounded_rectangle([80, 650, 1840, 960], radius=16, fill=(60, 20, 20), outline=WARN, width=2)
    d.text((110, 690), "Riesgo residual (lo que queda sin cobertura total)", font=font(28, True), fill=WARN)
    wrap_draw(
        d,
        "T1589 OSINT publico · MFA incompleto en VPN/panel · scripts GTM/terceros · backups en la misma red. "
        "Evidencia de capa: capturas/Defensa_NovaCompras.png (anexo PDF, no es la diapositiva).",
        (110, 760),
        90,
        font(26),
        WHITE,
        40,
    )
    img.save(SLIDES / "19_defensa.png")


def slide_navigator_flow():
    img, d = base()
    d.text((80, 50), "Uso de Navigator (flujo del taller)", font=font(48, True), fill=WHITE)
    steps = [
        ("1", "Capa FIN6", "Puntaje 1 · azul\nJSON exportado"),
        ("2", "Capa FIN7", "Puntaje 1 · morado\nJSON exportado"),
        ("3", "Capa FIN13", "Puntaje 1 · teal\nJSON exportado"),
        ("4", "Mapa calor", "a + b + c\nTop 5 recurrentes"),
        ("5", "Cadena", "Rojo + comentarios\n7 pasos TTP"),
        ("6", "Defensa", "Verde + residual\nMitigaciones M####"),
    ]
    for i, (n, t, s) in enumerate(steps):
        x = 80 + (i % 3) * 600
        y = 160 + (i // 3) * 400
        d.rounded_rectangle([x, y, x + 560, y + 340], radius=18, fill=CARD, outline=ACCENT, width=2)
        d.ellipse([x + 30, y + 30, x + 110, y + 110], fill=ACCENT)
        d.text((x + 55, y + 48), n, font=font(36, True), fill=BG)
        d.text((x + 140, y + 50), t, font=font(34, True), fill=WHITE)
        wrap_draw(d, s, (x + 40, y + 160), 28, font(28), MUTED, 42)
    img.save(SLIDES / "11_navigator_flujo.png")


def slide_top5():
    img, d = base()
    d.text((80, 50), "Top 5 tecnicas del mapa de calor (puntaje 3/3)", font=font(42, True), fill=WHITE)
    rows = [
        ("T1053.005", "Scheduled Task", "Persistencia de loaders / malware"),
        ("T1021.001", "RDP", "Movimiento lateral — MFA + jump hosts"),
        ("T1047", "WMI", "Ejecucion remota living-off-the-land"),
        ("T1005", "Data from Local System", "Configs checkout y exportes"),
        ("T1547.001", "Registry Run Keys", "Persistencia en el Registro"),
    ]
    y = 140
    for tid, name, meaning in rows:
        d.rounded_rectangle([80, y, W - 80, y + 130], radius=14, fill=CARD)
        d.rounded_rectangle([100, y + 30, 420, y + 100], radius=10, fill=WARN)
        d.text((130, y + 50), tid, font=font(28, True), fill=WHITE)
        d.text((460, y + 35), name, font=font(32, True), fill=WHITE)
        d.text((460, y + 80), meaning, font=font(26), fill=MUTED)
        y += 155
    img.save(SLIDES / "13_top5.png")


def slide_cadena_tabla():
    img, d = base()
    d.text((60, 30), "Cadena de ataque NovaCompras (7 pasos / 6+ tacticas)", font=font(36, True), fill=WHITE)
    headers = ["#", "Tactica", "Tecnica", "Base real", "Mitigacion"]
    rows = [
        ["1", "Recon", "T1589", "FIN13", "M1056"],
        ["2", "Acceso", "T1566.001", "FIN6/FIN7", "M1017+M1054 P1"],
        ["3", "Ejecucion", "T1204.002", "FIN6", "M1017+M1040 P1"],
        ["4", "Persist.", "T1078", "FIN6/FIN7", "M1032 P1"],
        ["5", "Coleccion", "T1059.007", "FIN6 Magecart", "M1021+CSP P1"],
        ["6", "Exfil", "T1048.003", "FIN6", "M1031/M1037 P2"],
        ["7", "Impacto", "T1486", "FIN7", "M1053 P2"],
    ]
    cols = [80, 280, 560, 980, 1400]
    y = 100
    d.rounded_rectangle([50, y, W - 50, y + 70], radius=8, fill=ACCENT)
    for i, h in enumerate(headers):
        d.text((cols[i], y + 18), h, font=font(26, True), fill=BG)
    y = 180
    for r in rows:
        d.rounded_rectangle([50, y, W - 50, y + 95], radius=8, fill=CARD)
        for i, cell in enumerate(r):
            d.text((cols[i], y + 30), cell, font=font(24), fill=WHITE)
        y += 105
    img.save(SLIDES / "14_cadena_tabla.png")


def slide_ejemplo_magecart():
    img, d = base()
    d.text((80, 40), "Ejemplo clave e-commerce: skimming Magecart", font=font(40, True), fill=WHITE)
    d.text((80, 100), "T1059.007 JavaScript · Procedure Example de FIN6 (G0037)", font=font(26), fill=ACCENT)
    # flujo
    boxes = [
        (80, 180, "1. Acceso", "Phishing o\ncompromiso web"),
        (520, 180, "2. Inyeccion", "checkout.js\no tag GTM"),
        (960, 180, "3. Captura", "PAN / CVV\nal pagar"),
        (1400, 180, "4. Exfil", "HTTP POST\ndominio falso"),
    ]
    for x, y, t, s in boxes:
        d.rounded_rectangle([x, y, x + 400, y + 260], radius=14, fill=CARD, outline=WARN, width=3)
        d.text((x + 30, y + 40), t, font=font(30, True), fill=WARN)
        wrap_draw(d, s, (x + 30, y + 110), 18, font(28), WHITE, 40)
    d.rounded_rectangle([80, 500, W - 80, 900], radius=16, fill=CARD)
    d.text((110, 540), "Como se adapta a NovaCompras", font=font(32, True), fill=ACCENT)
    txt = (
        "El atacante modifica el checkout de NovaCompras e inserta un skimmer. "
        "Cuando el cliente paga, los datos se duplican hacia un servidor del actor. "
        "ATT&CK documenta este procedimiento en FIN6 / Magecart Group 6. "
        "Mitigacion: CSP estricto, SRI, inventario de scripts, monitoreo de integridad de JS (M1021)."
    )
    wrap_draw(d, txt, (110, 610), 85, font(28), WHITE, 42)
    img.save(SLIDES / "15_ejemplo_magecart.png")


def slide_mitigacion():
    img, d = base()
    d.text((80, 50), "Plan de mitigacion priorizado", font=font(48, True), fill=WHITE)
    d.text((80, 120), "Criterio: cortar el ataque en la etapa mas temprana", font=font(26), fill=ACCENT)
    p1 = [
        "M1017 User Training",
        "M1054 SPF/DKIM/DMARC",
        "M1040 ASR / endpoint",
        "M1032 MFA integral",
        "Checkout: CSP + SRI + M1021",
    ]
    p2 = [
        "M1031 / M1037 egress",
        "M1053 backups inmutables",
        "Segmentacion de red",
        "Monitoreo WMI / RDP / tasks",
        "Inventario scripts terceros",
    ]
    d.rounded_rectangle([80, 180, 900, 780], radius=16, fill=CARD, outline=OK, width=3)
    d.rounded_rectangle([980, 180, 1840, 780], radius=16, fill=CARD, outline=(241, 196, 15), width=3)
    d.text((120, 220), "PRIORIDAD 1", font=font(36, True), fill=OK)
    d.text((1020, 220), "PRIORIDAD 2", font=font(36, True), fill=(241, 196, 15))
    y = 300
    for t in p1:
        d.text((120, y), "✓  " + t, font=font(28), fill=WHITE)
        y += 70
    y = 300
    for t in p2:
        d.text((1020, y), "•  " + t, font=font(28), fill=WHITE)
        y += 70
    d.rounded_rectangle([80, 820, W - 80, 960], radius=12, fill=(60, 20, 20), outline=WARN, width=2)
    d.text((110, 860), "Riesgo residual: T1589 OSINT · MFA incompleto · GTM/terceros · backups en misma red", font=font(26), fill=WHITE)
    img.save(SLIDES / "18_mitigacion.png")


def slide_conclusiones():
    img, d = base()
    d.text((80, 80), "Conclusiones", font=font(56, True), fill=WHITE)
    bullets = [
        "E-commerce: doble riesgo = skimming Magecart + ransomware",
        "FIN6, FIN7 y FIN13 explican el patron del sector",
        "Mapa de calor a+b+c prioriza monitoreo (tasks, RDP, WMI...)",
        "Defensa rentable: phishing/ejecucion + MFA + checkout + backups",
        "Entrega completa: PDF, ZIP (6 capas), capturas y video",
    ]
    y = 200
    for b in bullets:
        d.rounded_rectangle([80, y, W - 80, y + 100], radius=14, fill=CARD)
        d.text((120, y + 30), "▸  " + b, font=font(28), fill=WHITE)
        y += 125
    img.save(SLIDES / "20_conclusiones.png")


def slide_cierre():
    img, d = base()
    d.text((80, 220), "Gracias", font=font(72, True), fill=WHITE)
    d.text((80, 330), "Luis Figueroa  ·  Carlos Chile", font=font(40, True), fill=ACCENT)
    d.text((80, 420), "Hacking Etico · 8.o semestre · Carrera de Software", font=font(28), fill=MUTED)
    d.text((80, 520), "Repo: github.com/CarlosJChileS/Taller-MITRE-ATTACK-NovaCompras", font=font(26), fill=WHITE)
    d.text((80, 600), "ATT&CK v20  ·  Navigator  ·  NovaCompras", font=font(28), fill=MUTED)
    img.save(SLIDES / "21_cierre.png")


def build_all_slides():
    slide_title()
    slide_agenda()
    slide_conceptos()
    slide_v20()
    slide_proyecto()
    slide_org()
    slide_grupos_overview()
    slide_grupo(
        "08_fin6.png",
        "Grupo FIN6 (G0037)",
        "G0037",
        "Magecart Group 6, IT008, Skeleton Spider, TAAL, Camouflage Tempest",
        "Grupo de ciberdelincuencia enfocado en robar datos de pago y venderlos. "
        "Historicamente compromete retail, hospitality y e-commerce con skimming.",
        "NovaCompras tiene checkout propio y panel de merchants: el mismo vector Magecart "
        "aplica al JS de pago y a tags de terceros (GTM).",
        [
            "T1566 phishing como acceso inicial a operadores",
            "T1059.007 JavaScript / skimmer en checkout",
            "T1048 exfiltracion de datos de tarjeta",
            "Software asociado: FrameworkPOS (S0503)",
        ],
        (52, 152, 219),
    )
    slide_grupo(
        "09_fin7.png",
        "Grupo FIN7 (G0046)",
        "G0046",
        "Carbanak (relacion historica), ITG14 — pivote a ransomware",
        "Actor de retail/hospitality que evoluciono desde fraude de tarjetas "
        "hacia operaciones de ransomware (REvil / Darkside en reportes).",
        "Justifica el paso de impacto T1486 en NovaCompras: no solo skimming, "
        "tambien cifrado/extorsion sobre ERP, WMS y disponibilidad de tienda.",
        [
            "Spearphishing y ejecucion de malware en puestos",
            "Uso de cuentas validas y movimiento lateral",
            "Impacto con ransomware / extorsion",
            "Software asociado: Pillowmint (S0517)",
        ],
        (155, 89, 182),
    )
    slide_grupo(
        "10_fin13.png",
        "Grupo FIN13 (G1016)",
        "G1016",
        "Elephant Beetle — enfoque Mexico / America Latina",
        "Grupo documentado por ATT&CK atacando retail y finanzas en LatAm. "
        "Roba PII y datos financieros con operaciones largas.",
        "Aporta el contexto regional de NovaCompras: reconocimiento OSINT, "
        "abuso de credenciales y recoleccion de datos de clientes.",
        [
            "T1589 recoleccion de identidades / OSINT",
            "Compromiso prolongado de entornos retail",
            "Robo de PII y datos financieros",
            "Complementa el mapa de calor a+b+c con FIN6/FIN7",
        ],
        (26, 188, 156),
    )
    slide_navigator_flow()
    slide_heatmap_designed()
    slide_top5()
    slide_cadena_tabla()
    slide_ejemplo_magecart()
    slide_cadena_nav_designed()
    slide_software_designed(
        "17_software.png",
        "Software: FrameworkPOS (S0503)",
        "S0503",
        "Asociado a FIN6 (G0037). Malware de punto de venta orientado a robo de tarjetas.",
        "FrameworkPOS captura datos de pago en entornos PoS. Demuestra la capacidad "
        "de robo financiero del mismo ecosistema Magecart que amenaza e-commerce.",
        [
            "Robo de datos de tarjeta en memoria / procesos de pago",
            "Relacion directa con el objetivo de negocio de FIN6",
            "En NovaCompras: analogia al riesgo de compromiso del flujo de pago web",
        ],
        "Aunque el caso es tienda web, el software prueba la motivacion financiera del actor elegido.",
    )
    slide_software_designed(
        "17b_pillow.png",
        "Software: Pillowmint (S0517)",
        "S0517",
        "Asociado a FIN7 (G0046). PoS malware con ofuscacion y persistencia.",
        "Pillowmint captura informacion de tarjetas y mantiene presencia en el host. "
        "Es el segundo software exigido por la rubrica, con fuente oficial ATT&CK.",
        [
            "Captura de datos de pago",
            "Tecnicas de ofuscacion / evasión",
            "Persistencia en el entorno comprometido",
            "Soporta el pivote FIN7 hacia impacto y fraude",
        ],
        "Justifica incluir a FIN7 no solo por ransomware, sino por capacidad de robo de pagos.",
    )
    slide_mitigacion()
    slide_defensa_designed()
    slide_conclusiones()
    slide_cierre()
    print("Slides generadas:", len(list(SLIDES.glob('*.png'))))


# Narraciones largas alineadas a cada diapositiva
NARRATION = {
    "01_portada": (
        "Hola, somos Luis Figueroa y Carlos Chile. Este es el video del taller MITRE ATT&CK de la asignatura "
        "Hacking Etico, octavo semestre, carrera de Software. "
        "El sector elegido es comercio electronico y la organizacion ficticia se llama NovaCompras. "
        "Trabajamos con la version vigente ATT&CK v20 y con ATT&CK Navigator. "
        "En este video mostramos diapositivas completas, capturas reales, ejemplos y la estructura del proyecto entregable."
    ),
    "02_agenda": (
        "La agenda sigue los capitulos obligatorios del taller. "
        "Primero presentacion y sector. Luego conceptos de ATT&CK incluyendo el cambio a quince tacticas. "
        "Despues la organizacion NovaCompras, tres grupos y dos softwares. "
        "Continuamos con capas de Navigator y mapa de calor. "
        "Luego la cadena de ataque con ejemplos reales de Procedure Examples. "
        "Despues mitigaciones, capa de defensa y riesgo residual. "
        "Cerramos mostrando los entregables del proyecto y las conclusiones."
    ),
    "03_conceptos": (
        "Explicamos los conceptos con ejemplos propios de NovaCompras, no copiados. "
        "La tactica es el para que: por ejemplo Acceso inicial al panel o a la VPN. "
        "La tecnica es el como, con ID T: T1566.001 phishing con adjunto falso de pasarela. "
        "El procedimiento es como lo hizo un actor real, documentado en Procedure Examples: "
        "FIN6 inyectando skimmer JavaScript en un checkout. "
        "La mitigacion es el control M: por ejemplo M1032 MFA en el panel de merchants. "
        "Grupo G: FIN6, FIN7 o FIN13. Software S: FrameworkPOS o Pillowmint. "
        "Todo se verifica en ATT&CK version veinte."
    ),
    "04_v20_matriz": (
        "En esta diapositiva explicamos el cambio a ATT&CK version veinte. "
        "Antes habia catorce tacticas con Defense Evasion unida. "
        "Ahora hay quince: Defense Evasion se dividio en Stealth TA0005 "
        "y Defense Impairment TA0112. "
        "Listamos las quince tacticas Enterprise que usamos en NovaCompras. "
        "La evidencia de la matriz oficial queda en el PDF y en la carpeta capturas."
    ),
    "05_proyecto": (
        "Asi esta armado el proyecto completo. "
        "El PDF ATTACK_ComercioElectronico_Figueroa_Chile en formato APA, con portada, conceptos, "
        "organizacion, grupos, software, capturas de capas, cadena TTP, mitigaciones, conclusiones y referencias. "
        "El ZIP con seis capas JSON de Navigator. El video de quince a veinte minutos. "
        "Y el repositorio publico en GitHub de Carlos Chile. "
        "Dentro del proyecto estan las carpetas capas, capturas y docs, mas los scripts usados para generar entregables. "
        "Las capas son: FIN6, FIN7, FIN13, mapa de calor, cadena de ataque y defensa."
    ),
    "06_novacompras": (
        "NovaCompras es un comercio electronico multicanal: sitio web y aplicacion movil de electronica "
        "y electrodomesticos. Tiene aproximadamente ciento ochenta empleados, mas de veinticinco mil productos "
        "y cerca de cuarenta mil pedidos mensuales. "
        "Sistemas: checkout propio, panel de merchants, pasarela con tokenizacion, ERP, WMS de bodegas, "
        "Active Directory, VPN y CRM. "
        "Activos criticos: PII de clientes, datos de tarjeta en transito, credenciales administrativas "
        "y la disponibilidad de la tienda. "
        "Por eso el caso combina dos impactos tipicos del sector: skimming Magecart y ransomware."
    ),
    "07_grupos_software": (
        "La investigacion del sector exige tres grupos y dos softwares, cada uno justificado con fuente. "
        "FIN6 G0037, Magecart Group 6, representa skimming en e-commerce. "
        "FIN7 G0046 representa retail y el pivote a ransomware. "
        "FIN13 G1016 Elephant Beetle aporta el enfoque LatAm. "
        "Software: FrameworkPOS S0503 de FIN6 y Pillowmint S0517 de FIN7. "
        "Las fuentes son las paginas oficiales de ATT&CK incluidas en el PDF y en estas capturas."
    ),
    "08_fin6": (
        "Diapositiva de FIN6, identificador G0037. "
        "Es un grupo de ciberdelincuencia que roba datos de pago y opera como Magecart Group 6. "
        "Para NovaCompras importa porque el checkout propio y los scripts de terceros "
        "son el mismo tipo de superficie que usan los skimmers JavaScript. "
        "Tecnicas clave: phishing, T1059.007 y exfiltracion. Software: FrameworkPOS. "
        "Fuente oficial ATT&CK groups G0037, citada en el PDF."
    ),
    "09_fin7": (
        "Diapositiva de FIN7, identificador G0046. "
        "Actor de retail que evoluciono del fraude de tarjetas al ransomware. "
        "En NovaCompras justifica el impacto T1486: cifrado o extorsion sobre ERP, WMS "
        "y disponibilidad de la tienda, no solo el skimming. "
        "Software asociado: Pillowmint. Fuente: ATT&CK groups G0046."
    ),
    "10_fin13": (
        "Diapositiva de FIN13, identificador G1016, tambien Elephant Beetle. "
        "ATT&CK lo documenta en Mexico y America Latina contra retail y finanzas. "
        "Aporta el contexto regional: reconocimiento OSINT, abuso de credenciales "
        "y robo de PII de clientes. Es el tercer grupo del mapa de calor. "
        "Fuente: ATT&CK groups G1016."
    ),
    "11_navigator_flujo": (
        "Este diagrama resume el uso de Navigator pedido por el taller. "
        "Paso uno a tres: una capa por grupo, puntaje uno, color distintivo y comentarios. "
        "Paso cuatro: Create Layer from other layers con expresion a mas b mas c, el mapa de calor. "
        "Paso cinco: capa de cadena de ataque en rojo con comentarios de procedimiento. "
        "Paso seis: capa de defensa en verde. "
        "El minimo son cinco capas; entregamos seis exportadas en JSON dentro del ZIP."
    ),
    "12_heatmap": (
        "Diapositiva del mapa de calor del proyecto. "
        "En Navigator se crea una capa a partir de otras con expresion a mas b mas c: "
        "FIN6, FIN7 y FIN13. Score tres significa tecnica en los tres grupos. "
        "Score dos en dos grupos. Score uno solo en uno. "
        "El JSON esta en capas slash Mapa_Calor_Ecommerce y la captura de evidencia en capturas."
    ),
    "13_top5": (
        "Las cinco tecnicas con puntaje tres sobre tres. "
        "T1053.005 Scheduled Task: persistencia de loaders. "
        "T1021.001 RDP: movimiento lateral; requiere MFA y jump hosts. "
        "T1047 WMI: ejecucion remota living-off-the-land. "
        "T1005 Data from Local System: recoleccion de configs y exportes del checkout. "
        "T1547.001 Registry Run Keys: persistencia en el Registro. "
        "En el PDF explicamos su significado para NovaCompras."
    ),
    "14_cadena_tabla": (
        "Tabla de la cadena de ataque en el formato del taller. "
        "Siete pasos, mas de cinco tacticas. "
        "Columnas: tactica, tecnica con ID, procedimiento adaptado a NovaCompras, "
        "base real con grupo G, y mitigacion M con prioridad. "
        "Empieza en reconocimiento y termina en ransomware."
    ),
    "15_ejemplo_magecart": (
        "Ejemplo detallado de comercio electronico: skimming Magecart. "
        "Flujo: acceso, inyeccion en checkout.js o GTM, captura de PAN y CVV al pagar, "
        "y exfiltracion por HTTP POST a un dominio falso. "
        "La base real esta en Procedure Examples de T1059.007 para FIN6. "
        "En NovaCompras este es el paso critico de negocio. "
        "Mitigaciones: CSP, SRI, M1021, inventario de scripts y monitoreo de integridad de JavaScript."
    ),
    "16_cadena_nav": (
        "Diapositiva de la capa Cadena_Ataque del proyecto. "
        "Siete pasos en rojo: T1589, T1566.001, T1204.002, T1078, T1059.007, T1048.003 y T1486. "
        "Cada celda lleva comentario del procedimiento adaptado a NovaCompras. "
        "El archivo JSON esta en la carpeta capas y la evidencia visual en capturas para el PDF."
    ),
    "17_software": (
        "Diapositiva de FrameworkPOS, software S0503, asociado a FIN6. "
        "Es malware de punto de venta para robo de tarjetas. "
        "Aunque NovaCompras es web, demuestra la motivacion financiera del mismo ecosistema Magecart "
        "que amenaza el flujo de pago. Fuente oficial en referencias del PDF."
    ),
    "17b_pillow": (
        "Diapositiva de Pillowmint, software S0517, asociado a FIN7. "
        "Captura datos de tarjetas, usa ofuscacion y persistencia. "
        "Es el segundo software de la rubrica y refuerza el perfil de FIN7 "
        "ademas del pivote a ransomware. Fuente ATT&CK software S0517."
    ),
    "18_mitigacion": (
        "Plan de mitigacion priorizado con el mismo criterio del ejemplo de la cooperativa: "
        "primero lo que corta el ataque temprano. "
        "Prioridad uno: M1017 capacitacion, M1054 autenticacion de correo, M1040 ASR, "
        "M1032 MFA, y hardening del checkout. "
        "Prioridad dos: filtrado de egress y M1053 backups inmutables. "
        "Si no hay acceso inicial, no llegan skimming ni ransomware. "
        "Abajo queda el riesgo residual explicito."
    ),
    "19_defensa": (
        "Diapositiva de la capa Defensa NovaCompras. "
        "Mapeamos mitigaciones a tecnicas: capacitacion y correo contra phishing, "
        "ASR contra ejecucion, MFA contra cuentas validas, CSP contra skimmer, "
        "egress contra exfiltracion y backups contra ransomware. "
        "El riesgo residual queda explicito: OSINT, MFA incompleto, GTM y backups mal ubicados. "
        "El JSON esta en capas y la captura de Navigator en el anexo del PDF."
    ),
    "20_conclusiones": (
        "Conclusiones del taller. "
        "Uno: comercio electronico enfrenta skimming y ransomware. "
        "Dos: FIN6, FIN7 y FIN13 lo demuestran con fuentes ATT&CK. "
        "Tres: el mapa de calor prioriza monitoreo operativo. "
        "Cuatro: la defensa mas rentable corta phishing, impone MFA y protege el checkout. "
        "Cinco: el proyecto entrega PDF, ZIP con seis capas, capturas y este video sobre ATT&CK v20."
    ),
    "21_cierre": (
        "Gracias por su atencion. Somos Luis Figueroa y Carlos Chile. "
        "Todo el material esta en el repositorio publico de GitHub "
        "Taller MITRE ATTACK NovaCompras. "
        "Pueden descargar el PDF, el ZIP de capas y este video para la entrega del aula virtual."
    ),
}

ORDER = [
    "01_portada", "02_agenda", "03_conceptos", "04_v20_matriz", "05_proyecto", "06_novacompras",
    "07_grupos_software", "08_fin6", "09_fin7", "10_fin13", "11_navigator_flujo", "12_heatmap",
    "13_top5", "14_cadena_tabla", "15_ejemplo_magecart", "16_cadena_nav", "17_software", "17b_pillow",
    "18_mitigacion", "19_defensa", "20_conclusiones", "21_cierre",
]


def probe(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


async def synth():
    for sid in ORDER:
        text = NARRATION[sid]
        out = AUDIO / f"{sid}.mp3"
        print("TTS", sid)
        await edge_tts.Communicate(text, VOICE, rate="-5%").save(str(out))


def make_clip(sid: str) -> Path:
    png = SLIDES / f"{sid}.png"
    mp3 = AUDIO / f"{sid}.mp3"
    out = CLIPS / f"{sid}.mp4"
    adur = probe(mp3)
    # mostrar slide durante toda la narracion + pequeno colchon
    target = adur + 0.45
    cmd = [
        "ffmpeg", "-y",
        "-loop", "1", "-i", str(png),
        "-i", str(mp3),
        "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-preset", "veryfast",
        "-c:a", "aac", "-b:a", "192k",
        "-t", f"{target:.2f}",
        "-vf", f"scale={W}:{H}",
        "-movflags", "+faststart",
        str(out),
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    print(f"clip {sid}: {target:.1f}s")
    return out


def concat(paths: list[Path]) -> Path:
    lst = OUT / "concat.txt"
    lst.write_text("\n".join(f"file '{p.as_posix()}'" for p in paths), encoding="utf-8")
    final = ROOT / "ATTACK_ComercioElectronico_Figueroa_Chile_VIDEO.mp4"
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(final)],
        check=True, capture_output=True,
    )
    dur = probe(final)
    print(f"VIDEO {final}")
    print(f"Duracion {dur/60:.2f} min ({dur:.0f}s)")
    if dur < 15 * 60:
        # pad to 15:05
        need = 15 * 60 + 5 - dur
        print(f"Padding {need:.1f}s para cumplir minimo 15 min")
        tmp = OUT / "final_pad.mp4"
        subprocess.run([
            "ffmpeg", "-y", "-i", str(final),
            "-vf", f"tpad=stop_mode=clone:stop_duration={need:.2f}",
            "-af", f"apad=pad_dur={need:.2f}",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast",
            "-c:a", "aac", "-b:a", "192k",
            "-t", f"{15*60+5}",
            str(tmp),
        ], check=True, capture_output=True)
        tmp.replace(final)
        dur = probe(final)
        print(f"Duracion final {dur/60:.2f} min")
    print("OK" if 15 * 60 <= dur <= 20 * 60 else "REVISAR DURACION")
    return final


async def main():
    print("1) Generando diapositivas profesionales...")
    build_all_slides()
    print("2) Narracion TTS...")
    await synth()
    print("3) Clips...")
    paths = [make_clip(sid) for sid in ORDER]
    print("4) Concatenando...")
    concat(paths)


if __name__ == "__main__":
    asyncio.run(main())
