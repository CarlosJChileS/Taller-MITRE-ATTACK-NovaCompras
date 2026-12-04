# -*- coding: utf-8 -*-
"""Regenera el PDF APA 7 incluyendo capturas reales de Navigator."""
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

    def add_capture(self, filename, caption):
        path = CAPTURAS / filename
        if not path.exists():
            self.p(f"[Falta captura: {filename}]")
            return
        self.h2(caption)
        # Ancho usable
        max_w = self.epw
        # Dejar espacio: si queda poco, saltar pagina
        if self.get_y() > 160:
            self.add_page()
        self.image(str(path), x=self.l_margin, w=max_w)
        self.ln(4)
        self.set_font("Deja", "I", 9)
        self.set_text_color(80, 80, 80)
        self.set_x(self.l_margin)
        self.multi_cell(self.epw, 5, f"Figura. {caption}. Fuente: ATT&CK Navigator v5.3.2 / ATT&CK v20.")
        self.ln(3)


def build():
    pdf = PDF(format="letter")
    pdf.set_auto_page_break(auto=True, margin=18)

    def center(txt, size=12, style="", h=7):
        pdf.set_x(pdf.l_margin)
        pdf.set_font("Deja", style, size)
        pdf.multi_cell(pdf.epw, h, txt, align="C")

    # PORTADA
    pdf.add_page()
    pdf.ln(35)
    center("Taller MITRE ATT&CK", 18, "B", 10)
    center("Perfilado de amenazas en comercio electronico", 14, "B", 8)
    pdf.ln(8)
    center("Organizacion ficticia: NovaCompras", 12)
    center("Sector: Comercio electronico", 12)
    pdf.ln(10)
    center("Integrantes:", 12)
    center("Luis Figueroa", 12, "B")
    center("Carlos Chile", 12, "B")
    pdf.ln(10)
    center("Asignatura: Hacking Etico - 8.o semestre - Carrera de Software", 11, "", 6)
    center("Version ATT&CK de referencia: v20 (13 de octubre de 2026)", 11, "", 6)
    pdf.ln(8)
    center("Enlace al video (YouTube): [COMPLETAR CON EL ENLACE DEL VIDEO]", 11, "", 6)
    pdf.ln(12)
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Deja", "I", 10)
    pdf.multi_cell(pdf.epw, 5,
        "Declaracion de uso de IA: se utilizo inteligencia artificial como apoyo para la "
        "redaccion y estructuracion del documento. Las capas de Navigator, las capturas "
        "en el navegador, el analisis del sector y la interpretacion son responsabilidad de la pareja.",
        align="C")

    # 1 CONCEPTOS
    pdf.add_page()
    pdf.h1("1. Conceptos clave de MITRE ATT&CK")
    pdf.p(
        "MITRE ATT&CK es un marco de conocimiento que describe el comportamiento de adversarios reales. "
        "Este trabajo usa la matriz Enterprise en la version vigente v20. A partir de la v19, la antigua "
        "tactica Defense Evasion se dividio en Stealth (TA0005) y Defense Impairment (TA0112); por ello "
        "la matriz Enterprise pasa de 14 a 15 tacticas. Ese cambio se menciona tambien en el video."
    )
    conceptos = [
        ("Tactica", "El para que: objetivo del atacante en una etapa. Columnas de la matriz. Ejemplo en NovaCompras: Acceso inicial = entrar al entorno corporativo o al panel de la tienda."),
        ("Tecnica / subtecnica", "El como: metodo concreto (ID T####). Ejemplo: T1566.001 Spearphishing Attachment o T1059.007 JavaScript para skimming en el checkout."),
        ("Procedimiento", "Forma especifica en que un actor real aplico la tecnica (Procedure Examples). Ejemplo: FIN6 inyecto JavaScript malicioso en paginas de pago."),
        ("Mitigacion", "Medida que previene o reduce una tecnica (ID M####). Ejemplo: M1032 Multi-factor Authentication frente a T1078."),
        ("Grupo", "Actor documentado (G####). Ejemplo: FIN6 (G0037), alias Magecart Group 6."),
        ("Software", "Malware o herramienta (S####). Ejemplo: FrameworkPOS (S0503) y Pillowmint (S0517)."),
    ]
    for n, d in conceptos:
        pdf.h2(n)
        pdf.p(d)

    # 2 ORG
    pdf.h1("2. Organizacion ficticia: NovaCompras")
    pdf.p(
        "NovaCompras es un comercio electronico multicanal (sitio web y aplicacion movil) especializado "
        "en electronica y electrodomesticos. Opera con aproximadamente 180 empleados, un catalogo de mas "
        "de 25 000 SKU y un volumen estimado de 40 000 pedidos mensuales. Sistemas criticos: (1) plataforma "
        "de e-commerce y checkout propio; (2) panel de merchants; (3) pasarela de pagos con tokenizacion; "
        "(4) ERP/inventario y WMS; (5) Active Directory y VPN; (6) CRM con datos de clientes. "
        "La informacion mas valiosa es la PII de clientes, datos de tarjeta en transito en el checkout, "
        "credenciales administrativas y la disponibilidad de la tienda. Un ataque exitoso puede combinar "
        "skimming de pagos (PCI-DSS / reputacion) con ransomware que detenga pedidos y logistica."
    )

    # 3 GRUPOS
    pdf.h1("3. Grupos y software del sector")
    pdf.h2("3.1 Grupos de amenaza")
    pdf.p(
        "FIN6 (G0037) - Alias: Magecart Group 6, ITG08, Camouflage Tempest. "
        "Justificacion: ciberdelito financiero que compromete PoS en retail/hospitality y, como Magecart Group 6, "
        "inyecta skimmers JavaScript en e-commerce. Fuente: https://attack.mitre.org/groups/G0037/"
    )
    pdf.p(
        "FIN7 (G0046) - Alias: Sangria Tempest, Carbon Spider. "
        "Justificacion: ataca retail/hospitality con malware de PoS y, desde 2020, ransomware (REvil/Darkside). "
        "Fuente: https://attack.mitre.org/groups/G0046/"
    )
    pdf.p(
        "FIN13 (G1016) - Alias: Elephant Beetle. "
        "Justificacion: ataca retail, hospitality y finanzas en Mexico y America Latina; roba PII y datos financieros. "
        "Fuente: https://attack.mitre.org/groups/G1016/"
    )
    pdf.h2("3.2 Software malicioso")
    pdf.p(
        "FrameworkPOS (S0503): malware PoS de FIN6 para recolectar datos de tarjetas. "
        "Fuente: https://attack.mitre.org/software/S0503/"
    )
    pdf.p(
        "Pillowmint (S0517): malware PoS de FIN7 para captura de tarjetas. "
        "Fuente: https://attack.mitre.org/software/S0517/"
    )

    # 4 NAVIGATOR + IMAGENES
    pdf.add_page()
    pdf.h1("4. Capas de Navigator y mapa de calor")
    pdf.p(
        "Se generaron y cargaron en Navigator al menos cinco capas: tres por grupo (puntaje 1 y color distintivo), "
        "un mapa de calor creado con Create Layer from other layers y expresion a+b+c, la cadena de ataque y la "
        "capa de defensa. ATT&CK v20 / Navigator v5.3.2."
    )

    pdf.add_capture("FIN6_G0037.png", "Capa FIN6 (G0037) - color azul")
    pdf.add_capture("FIN7_G0046.png", "Capa FIN7 (G0046) - color morado")
    pdf.add_page()
    pdf.add_capture("FIN13_G1016.png", "Capa FIN13 (G1016) - color teal")
    pdf.add_capture("Mapa_Calor_Ecommerce.png", "Mapa de calor (a+b+c) - recurrencia sectorial")

    pdf.h2("4.1 Las 5 tecnicas mas recurrentes (puntaje 3/3)")
    tops = [
        ("T1053.005", "Scheduled Task/Job: Scheduled Task",
         "Los tres grupos usan tareas programadas para persistencia. En NovaCompras: revisar Task Scheduler en servidores de aplicacion y estaciones admin."),
        ("T1021.001", "Remote Services: Remote Desktop Protocol",
         "RDP es el medio tipico de movimiento lateral. Reforzar MFA, jump hosts y bloquear RDP a Internet."),
        ("T1047", "Windows Management Instrumentation",
         "Ejecucion remota living-off-the-land. Detectar WMI anomalo y aplicar menor privilegio."),
        ("T1005", "Data from Local System",
         "Recoleccion de credenciales, archivos y dumps. En e-commerce: configs del checkout y exportes de clientes."),
        ("T1547.001", "Registry Run Keys / Startup Folder",
         "Persistencia en el Registro. Monitorear integridad de Run/RunOnce."),
    ]
    for i, (tid, name, meaning) in enumerate(tops, 1):
        pdf.p(f"{i}. {tid} - {name}. {meaning}")

    # 5 CADENA
    pdf.add_page()
    pdf.h1("5. Cadena de ataque (TTP) contra NovaCompras")
    pdf.p(
        "Cadena de 7 pasos y al menos 6 tacticas, basada en tecnicas recurrentes y Procedure Examples reales, "
        "adaptada a NovaCompras."
    )
    pdf.add_capture("Cadena_Ataque_NovaCompras.png", "Capa de cadena de ataque (rojo)")

    rows = [
        ("1", "Reconocimiento", "T1589 Gather Victim Identity Information",
         "Investiga LinkedIn y empleos de NovaCompras; arma correos nombre.apellido@novacompras.com.",
         "FIN13 (G1016): investiga empleados para ingenieria social. Procedure Examples / pagina del grupo.",
         "M1056 Pre-compromise (sin control preventivo directo). Prioridad: preparacion"),
        ("2", "Acceso inicial", "T1566.001 Spearphishing Attachment",
         "Correo que suplanta a proveedor de pagos con adjunto Actualizacion_Pasarela_Pago.docx a soporte.",
         "FIN6 y FIN7: spearphishing con adjuntos. Procedure Examples en T1566.001.",
         "M1017 + M1054 (SPF/DKIM/DMARC). Prioridad 1"),
        ("3", "Ejecucion", "T1204.002 User Execution: Malicious File",
         "La victima abre el documento y habilita contenido; PowerShell descarga un loader.",
         "FIN6: documentos maliciosos para inducir PowerShell. Procedure Examples en T1204.002.",
         "M1017 + M1040 ASR. Prioridad 1"),
        ("4", "Persistencia / Acceso", "T1078 Valid Accounts",
         "Ingresa a VPN y panel de merchants con credenciales administrativas capturadas.",
         "FIN6 y FIN7: cuentas validas para movimiento lateral. Procedure Examples en T1078.",
         "M1032 MFA. Prioridad 1"),
        ("5", "Ejecucion / Coleccion", "T1059.007 JavaScript",
         "Inyecta skimmer en checkout.js / GTM y captura PAN, CVV y datos del comprador.",
         "FIN6: JavaScript malicioso en e-commerce (Magecart). Procedure Examples en T1059.007.",
         "M1021 + CSP/SRI + control de cambios. Prioridad 1"),
        ("6", "Exfiltracion", "T1048.003 Exfiltration Over Unencrypted Non-C2 Protocol",
         "El skimmer envia datos por HTTP POST a dominio typosquatting de pagos.",
         "FIN6: HTTP POST de datos de tarjetas. Procedure Examples en T1048.003.",
         "M1031 + M1037. Prioridad 2"),
        ("7", "Impacto", "T1486 Data Encrypted for Impact",
         "Cifra servidores de pedidos, inventario y backups locales; exige rescate.",
         "FIN7: ransomware (p. ej. Darkside) en big game hunting. Procedure Examples en T1486.",
         "M1053 Data Backup inmutable. Prioridad 2"),
    ]
    for num, tac, tec, proc, base, mit in rows:
        pdf.h2(f"Paso {num} - {tac}")
        pdf.p(f"Tecnica: {tec}")
        pdf.p(f"Procedimiento en NovaCompras: {proc}")
        pdf.p(f"Base real: {base}")
        pdf.p(f"Mitigacion y prioridad: {mit}")

    # 6 DEFENSA
    pdf.add_page()
    pdf.h1("6. Plan de mitigacion priorizado y riesgo residual")
    pdf.p(
        "Criterio: cortar primero el acceso inicial y la ejecucion. Si el atacante no entra, no llega al skimmer ni al ransomware. "
        "Luego MFA integral, proteccion del checkout y backups inmutables."
    )
    for b in [
        "Prioridad 1 - M1017 User Training (T1566.001, T1204.002)",
        "Prioridad 1 - M1054 SPF/DKIM/DMARC y filtrado de adjuntos",
        "Prioridad 1 - M1040 Behavior Prevention on Endpoint (ASR)",
        "Prioridad 1 - M1032 MFA en VPN, AD y panel de merchants (T1078)",
        "Prioridad 1 - Hardening checkout: CSP, SRI, M1021, monitoreo de integridad JS (T1059.007)",
        "Prioridad 2 - M1031/M1037 filtrado de egress (T1048.003)",
        "Prioridad 2 - M1053 backups offline/inmutables + segmentacion (T1486)",
        "M1056 Pre-compromise (T1589): reducir OSINT publico y reforzar deteccion temprana",
    ]:
        pdf.bullet(b)

    pdf.add_capture("Defensa_NovaCompras.png", "Capa de defensa (verde) - tecnicas cubiertas")
    pdf.h2("Riesgo residual")
    pdf.p(
        "T1589 (reconocimiento) no admite control preventivo directo. Ademas queda riesgo si MFA no cubre todos "
        "los sistemas, si hay scripts de terceros (GTM/analytics) sin inventario, o si los backups no son realmente "
        "offline/inmutables. Esas brechas son el backlog de seguridad de NovaCompras."
    )

    # 7 CONCLUSIONES
    pdf.h1("7. Conclusiones")
    pdf.p(
        "FIN6, FIN7 y FIN13 muestran un doble riesgo para el comercio electronico: skimming de pagos (Magecart) "
        "y ransomware. Las tecnicas recurrentes (tareas programadas, RDP, WMI, recoleccion local y Run keys) "
        "confirman intrusiones hands-on-keyboard tras phishing. La defensa mas rentable para NovaCompras es cortar "
        "acceso inicial/ejecucion, MFA integral y proteccion especifica del checkout. Navigator permitio visualizar "
        "recurrencias (mapa de calor a+b+c) y comunicar mitigaciones con una capa de defensa y riesgo residual explicito."
    )

    # 8 REFS
    pdf.h1("8. Referencias")
    refs = [
        "MITRE ATT&CK. (2026). Groups. https://attack.mitre.org/groups/",
        "MITRE ATT&CK. (2026). FIN6 (G0037). https://attack.mitre.org/groups/G0037/",
        "MITRE ATT&CK. (2026). FIN7 (G0046). https://attack.mitre.org/groups/G0046/",
        "MITRE ATT&CK. (2026). FIN13 (G1016). https://attack.mitre.org/groups/G1016/",
        "MITRE ATT&CK. (2026). FrameworkPOS (S0503). https://attack.mitre.org/software/S0503/",
        "MITRE ATT&CK. (2026). Pillowmint (S0517). https://attack.mitre.org/software/S0517/",
        "MITRE ATT&CK. (2026). T1566.001. https://attack.mitre.org/techniques/T1566/001/",
        "MITRE ATT&CK. (2026). T1059.007. https://attack.mitre.org/techniques/T1059/007/",
        "MITRE ATT&CK. (2026). T1486. https://attack.mitre.org/techniques/T1486/",
        "MITRE ATT&CK Navigator. https://mitre-attack.github.io/attack-navigator/",
        "Chen, J. (2019). Magecart Card Skimmers Injected Into Online Shops. Trend Micro.",
        "FireEye Threat Intelligence. (2016). Follow the Money: FIN6.",
        "Ta, V., et al. (2022). FIN13: A Cybercriminal Threat Actor Focused on Mexico.",
        "Sygnia. (2022). Elephant Beetle: Uncovering an Organized Financial-Theft Operation.",
    ]
    for r in refs:
        pdf.bullet(r)

    pdf.add_page()
    pdf.h1("Anexo A. Reproduccion en Navigator")
    for b in [
        "Abrir https://mitre-attack.github.io/attack-navigator/",
        "Open Existing Layer y cargar los JSON del ZIP (o URL local)",
        "Create Layer from other layers con expresion a+b+c (mapa de calor)",
        "Cargar Cadena_Ataque_NovaCompras.json y Defensa_NovaCompras.json",
        "Verificar IDs en ATT&CK v20 antes de la exposicion",
    ]:
        pdf.bullet(b)

    pdf.h1("Anexo B. Capitulos del video (YouTube)")
    pdf.p(
        "00:00 Presentacion y sector\n"
        "01:30 Conceptos ATT&CK y cambio v19/v20 (15 tacticas)\n"
        "04:00 NovaCompras, grupos y software\n"
        "07:00 Capas y mapa de calor en Navigator (en vivo)\n"
        "11:00 Cadena de ataque TTP\n"
        "14:00 Mitigacion, capa verde y riesgo residual\n"
        "17:00 Conclusiones"
    )

    out = ROOT / "ATTACK_ComercioElectronico_Figueroa_Chile.pdf"
    pdf.output(str(out))
    print("PDF regenerado:", out)
    return out


if __name__ == "__main__":
    build()
