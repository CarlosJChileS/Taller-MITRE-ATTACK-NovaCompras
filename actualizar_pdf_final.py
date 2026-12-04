# -*- coding: utf-8 -*-
"""Actualiza PDF con todas las capturas ATT&CK + Navigator."""
from pathlib import Path
from fpdf import FPDF

ROOT = Path(r"C:\Users\carlo\Music\Taller MITRE ATT&CK")
CAPTURAS = ROOT / "capturas"
FONT = Path(r"C:\Windows\Fonts\arial.ttf")
FONT_B = Path(r"C:\Windows\Fonts\arialbd.ttf")
FONT_I = Path(r"C:\Windows\Fonts\ariali.ttf")


class PDF(FPDF):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.add_font("Deja", "", str(FONT))
        self.add_font("Deja", "B", str(FONT_B))
        self.add_font("Deja", "I", str(FONT_I))

    def header(self):
        if self.page_no() == 1:
            return
        self.set_x(self.l_margin)
        self.set_font("Deja", "I", 9)
        self.set_text_color(100, 100, 100)
        self.cell(self.epw, 8, "Taller MITRE ATT&CK - Comercio electronico - NovaCompras", align="C")
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_x(self.l_margin)
        self.set_font("Deja", "I", 9)
        self.set_text_color(100, 100, 100)
        self.cell(self.epw, 10, f"{self.page_no()}", align="C")

    def h1(self, text):
        self.set_x(self.l_margin)
        self.set_font("Deja", "B", 14)
        self.set_text_color(20, 40, 80)
        self.multi_cell(self.epw, 8, text)
        self.ln(2)

    def h2(self, text):
        self.set_x(self.l_margin)
        self.set_font("Deja", "B", 12)
        self.set_text_color(30, 60, 100)
        self.multi_cell(self.epw, 7, text)
        self.ln(1)

    def p(self, text):
        self.set_x(self.l_margin)
        self.set_font("Deja", "", 11)
        self.set_text_color(0, 0, 0)
        self.multi_cell(self.epw, 6, text)
        self.ln(2)

    def bullet(self, text):
        self.set_x(self.l_margin)
        self.set_font("Deja", "", 11)
        self.set_text_color(0, 0, 0)
        self.multi_cell(self.epw, 6, f"- {text}")

    def fig(self, filename, caption):
        path = CAPTURAS / filename
        if not path.exists():
            self.p(f"[Falta: {filename}]")
            return
        self.h2(caption)
        if self.get_y() > 150:
            self.add_page()
        self.image(str(path), x=self.l_margin, w=self.epw)
        self.ln(3)
        self.set_font("Deja", "I", 9)
        self.set_text_color(80, 80, 80)
        self.set_x(self.l_margin)
        self.multi_cell(self.epw, 5, f"Figura. {caption}.")
        self.ln(3)


def build():
    pdf = PDF(format="letter")
    pdf.set_auto_page_break(auto=True, margin=18)

    def center(txt, size=12, style="", h=7):
        pdf.set_x(pdf.l_margin)
        pdf.set_font("Deja", style, size)
        pdf.multi_cell(pdf.epw, h, txt, align="C")

    pdf.add_page()
    pdf.ln(30)
    center("Taller MITRE ATT&CK", 18, "B", 10)
    center("Perfilado de amenazas en comercio electronico", 14, "B", 8)
    pdf.ln(8)
    center("Organizacion ficticia: NovaCompras", 12)
    center("Sector: Comercio electronico", 12)
    pdf.ln(8)
    center("Integrantes:", 12)
    center("Luis Figueroa", 12, "B")
    center("Carlos Chile", 12, "B")
    pdf.ln(8)
    center("Asignatura: Hacking Etico - 8.o semestre - Carrera de Software", 11, "", 6)
    center("Version ATT&CK: v20 (13 de octubre de 2026)", 11, "", 6)
    pdf.ln(6)
    center("Enlace al video: archivo ATTACK_ComercioElectronico_Figueroa_Chile_VIDEO.mp4", 11, "", 6)
    center("(Subir a YouTube no oculto y reemplazar por URL publica)", 10, "I", 5)
    pdf.ln(10)
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Deja", "I", 10)
    pdf.multi_cell(pdf.epw, 5,
        "Declaracion de uso de IA: se uso IA como apoyo de redaccion, estructuracion, "
        "generacion de capas y montaje de capturas/video de pantalla. La pareja es "
        "responsable de la grabacion con rostro visible exigida por la rubrica.",
        align="C")

    pdf.add_page()
    pdf.h1("1. Conceptos clave de MITRE ATT&CK")
    pdf.p(
        "ATT&CK describe el comportamiento de adversarios reales. Este trabajo usa Enterprise v20. "
        "Desde v19, Defense Evasion se dividio en Stealth (TA0005) y Defense Impairment (TA0112): "
        "pasan a ser 15 tacticas.")
    pdf.fig("ATTCK_Matriz_Enterprise_v20.png", "Matriz Enterprise v20 (Stealth y Defense Impairment)")
    for n, d in [
        ("Tactica", "Para que: objetivo de etapa. Ej.: Acceso inicial en NovaCompras."),
        ("Tecnica", "Como: metodo T####. Ej.: T1566.001 o T1059.007 (skimming JS)."),
        ("Procedimiento", "Aplicacion concreta documentada en Procedure Examples."),
        ("Mitigacion", "Control M####. Ej.: M1032 MFA."),
        ("Grupo / Software", "G#### / S####. Ej.: FIN6 G0037; FrameworkPOS S0503."),
    ]:
        pdf.h2(n)
        pdf.p(d)

    pdf.add_page()
    pdf.h1("2. Organizacion ficticia: NovaCompras")
    pdf.p(
        "NovaCompras: e-commerce multicanal (web+app) de electronica y electrodomesticos; ~180 empleados; "
        ">25 000 SKU; ~40 000 pedidos/mes. Sistemas: checkout, panel merchants, pasarela tokenizada, "
        "ERP/WMS, AD/VPN, CRM. Activos criticos: PII, pagos en transito, credenciales admin, disponibilidad.")

    pdf.h1("3. Grupos y software del sector")
    pdf.fig("ATTCK_FIN6_G0037.png", "FIN6 (G0037) - Magecart / e-commerce")
    pdf.add_page()
    pdf.fig("ATTCK_FIN7_G0046.png", "FIN7 (G0046) - retail y ransomware")
    pdf.fig("ATTCK_FIN13_G1016.png", "FIN13 (G1016) - Elephant Beetle / LatAm")
    pdf.add_page()
    pdf.fig("ATTCK_FrameworkPOS_S0503.png", "FrameworkPOS (S0503)")
    pdf.fig("ATTCK_Pillowmint_S0517.png", "Pillowmint (S0517)")

    pdf.add_page()
    pdf.h1("4. Capas Navigator y mapa de calor")
    pdf.p("Seis capas: 3 grupos, mapa de calor a+b+c, cadena de ataque y defensa.")
    pdf.fig("FIN6_G0037.png", "Capa FIN6 (azul)")
    pdf.add_page()
    pdf.fig("FIN7_G0046.png", "Capa FIN7 (morado)")
    pdf.fig("FIN13_G1016.png", "Capa FIN13 (teal)")
    pdf.add_page()
    pdf.fig("Mapa_Calor_Ecommerce.png", "Mapa de calor (a+b+c)")
    pdf.h2("Top 5 tecnicas recurrentes (3/3)")
    for i, t in enumerate([
        "T1053.005 Scheduled Task - persistencia de loaders",
        "T1021.001 RDP - movimiento lateral; MFA y jump hosts",
        "T1047 WMI - ejecucion remota living-off-the-land",
        "T1005 Data from Local System - configs checkout / exportes",
        "T1547.001 Registry Run Keys - persistencia en Registro",
    ], 1):
        pdf.p(f"{i}. {t}")

    pdf.add_page()
    pdf.h1("5. Cadena de ataque (TTP)")
    pdf.fig("Cadena_Ataque_NovaCompras.png", "Capa cadena de ataque (rojo)")
    rows = [
        ("1 Reconocimiento", "T1589", "OSINT LinkedIn/correos NovaCompras", "FIN13", "M1056"),
        ("2 Acceso inicial", "T1566.001", "Phishing adjunto a soporte", "FIN6/FIN7", "M1017+M1054 P1"),
        ("3 Ejecucion", "T1204.002", "Apertura del documento/PowerShell", "FIN6", "M1017+M1040 P1"),
        ("4 Persistencia", "T1078", "VPN y panel con cuentas validas", "FIN6/FIN7", "M1032 P1"),
        ("5 Coleccion", "T1059.007", "Skimmer JS en checkout", "FIN6 Magecart", "M1021+CSP P1"),
        ("6 Exfiltracion", "T1048.003", "HTTP POST a dominio falso", "FIN6", "M1031/M1037 P2"),
        ("7 Impacto", "T1486", "Ransomware pedidos/inventario", "FIN7", "M1053 P2"),
    ]
    for a, b, c, d, e in rows:
        pdf.p(f"{a} | {b} | {c} | Base: {d} | Mitigacion: {e}")

    pdf.add_page()
    pdf.h1("6. Mitigacion, defensa y riesgo residual")
    pdf.fig("Defensa_NovaCompras.png", "Capa de defensa (verde)")
    pdf.p(
        "Prioridad 1: M1017, M1054, M1040, M1032, hardening checkout. "
        "Prioridad 2: M1031/M1037 egress y M1053 backups inmutables. "
        "Riesgo residual: T1589; MFA incompleto; scripts terceros; backups no offline.")

    pdf.h1("7. Conclusiones")
    pdf.p(
        "Doble riesgo e-commerce: skimming Magecart y ransomware. Navigator mostro recurrencias "
        "(mapa a+b+c) y permitio priorizar defensa temprana + MFA + checkout.")

    pdf.h1("8. Referencias")
    for r in [
        "https://attack.mitre.org/groups/G0037/",
        "https://attack.mitre.org/groups/G0046/",
        "https://attack.mitre.org/groups/G1016/",
        "https://attack.mitre.org/software/S0503/",
        "https://attack.mitre.org/software/S0517/",
        "https://attack.mitre.org/techniques/T1566/001/",
        "https://attack.mitre.org/techniques/T1059/007/",
        "https://attack.mitre.org/techniques/T1486/",
        "https://mitre-attack.github.io/attack-navigator/",
        "Chen, J. (2019). Magecart Card Skimmers. Trend Micro.",
        "Ta, V. et al. (2022). FIN13 focused on Mexico.",
        "Sygnia (2022). Elephant Beetle.",
    ]:
        pdf.bullet(r)

    out = ROOT / "ATTACK_ComercioElectronico_Figueroa_Chile.pdf"
    pdf.output(str(out))
    print("PDF:", out, "KB", round(out.stat().st_size/1024, 1))


if __name__ == "__main__":
    build()
