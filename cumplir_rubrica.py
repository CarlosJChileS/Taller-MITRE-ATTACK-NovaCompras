# -*- coding: utf-8 -*-
"""Corrige gaps de la rubrica: comentarios en capas de grupo, PDF completo APA-like, ZIP."""
import json
import zipfile
from pathlib import Path
from fpdf import FPDF

ROOT = Path(r"C:\Users\carlo\Music\Taller MITRE ATT&CK")
CAPAS = ROOT / "capas"
CAPTURAS = ROOT / "capturas"
FONT = Path(r"C:\Windows\Fonts\arial.ttf")
FONT_B = Path(r"C:\Windows\Fonts\arialbd.ttf")
FONT_I = Path(r"C:\Windows\Fonts\ariali.ttf")

VIDEO_URL = "https://github.com/CarlosJChileS/Taller-MITRE-ATTACK-NovaCompras/blob/master/ATTACK_ComercioElectronico_Figueroa_Chile_VIDEO.mp4"
REPO_URL = "https://github.com/CarlosJChileS/Taller-MITRE-ATTACK-NovaCompras"


def annotate_group_layers():
    meta = {
        "FIN6_G0037.json": "FIN6 (G0037): tecnica documentada en ATT&CK para este grupo (retail/e-commerce / Magecart).",
        "FIN7_G0046.json": "FIN7 (G0046): tecnica documentada en ATT&CK para este grupo (retail / ransomware).",
        "FIN13_G1016.json": "FIN13 (G1016): tecnica documentada en ATT&CK para este grupo (retail LatAm).",
    }
    for name, comment in meta.items():
        path = CAPAS / name
        data = json.loads(path.read_text(encoding="utf-8"))
        for t in data["techniques"]:
            if not t.get("comment"):
                t["comment"] = f"{comment} ID {t['techniqueID']}."
            t["score"] = 1
            t["enabled"] = True
            t["showSubtechniques"] = True
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        print("Comentarios anadidos:", name, len(data["techniques"]))


class PDF(FPDF):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.add_font("Deja", "", str(FONT))
        self.add_font("Deja", "B", str(FONT_B))
        self.add_font("Deja", "I", str(FONT_I))

    def header(self):
        if self.page_no() == 1:
            return
        self.set_x(self.l_margin)
        self.set_font("Deja", "I", 9)
        self.set_text_color(100, 100, 100)
        self.cell(self.epw, 8, "Figueroa & Chile. Taller MITRE ATT&CK — NovaCompras", align="C")
        self.ln(10)

    def footer(self):
        self.set_y(-15)
        self.set_x(self.l_margin)
        self.set_font("Deja", "I", 9)
        self.set_text_color(100, 100, 100)
        self.cell(self.epw, 10, f"{self.page_no()}", align="C")

    def h1(self, t):
        self.set_x(self.l_margin)
        self.set_font("Deja", "B", 14)
        self.set_text_color(20, 40, 80)
        self.multi_cell(self.epw, 8, t)
        self.ln(2)

    def h2(self, t):
        self.set_x(self.l_margin)
        self.set_font("Deja", "B", 12)
        self.set_text_color(30, 60, 100)
        self.multi_cell(self.epw, 7, t)
        self.ln(1)

    def p(self, t):
        self.set_x(self.l_margin)
        self.set_font("Deja", "", 11)
        self.set_text_color(0, 0, 0)
        self.multi_cell(self.epw, 6, t)
        self.ln(2)

    def bullet(self, t):
        self.set_x(self.l_margin)
        self.set_font("Deja", "", 11)
        self.set_text_color(0, 0, 0)
        self.multi_cell(self.epw, 6, f"- {t}")

    def fig(self, filename, caption):
        path = CAPTURAS / filename
        if not path.exists():
            self.p(f"[Falta figura: {filename}]")
            return
        self.h2(caption)
        if self.get_y() > 145:
            self.add_page()
        self.image(str(path), x=self.l_margin, w=self.epw)
        self.ln(2)
        self.set_font("Deja", "I", 9)
        self.set_text_color(80, 80, 80)
        self.set_x(self.l_margin)
        self.multi_cell(self.epw, 5, f"Figura. {caption}. Elaboracion propia a partir de ATT&CK Navigator / attack.mitre.org (v20).")
        self.ln(3)


def build_pdf():
    pdf = PDF(format="letter")
    pdf.set_auto_page_break(auto=True, margin=18)

    def center(txt, size=12, style="", h=7):
        pdf.set_x(pdf.l_margin)
        pdf.set_font("Deja", style, size)
        pdf.multi_cell(pdf.epw, h, txt, align="C")

    # PORTADA APA-like
    pdf.add_page()
    pdf.ln(35)
    center("Taller MITRE ATT&CK:", 16, "B", 8)
    center("Perfilado de amenazas en comercio electronico", 16, "B", 8)
    center("caso NovaCompras", 16, "B", 8)
    pdf.ln(12)
    center("Luis Figueroa", 12)
    center("Carlos Chile", 12)
    pdf.ln(8)
    center("Carrera de Software", 12)
    center("Asignatura: Hacking Etico — 8.o semestre", 12)
    center("Sector elegido: Comercio electronico", 12, "B")
    pdf.ln(8)
    center("Version ATT&CK de referencia: v20 (13 de octubre de 2026)", 11)
    pdf.ln(6)
    center("Enlace al video:", 11, "B")
    center(VIDEO_URL, 9)
    center("(Publicar tambien en YouTube no oculto si el aula lo exige)", 9, "I")
    pdf.ln(4)
    center(f"Repositorio: {REPO_URL}", 9)
    pdf.ln(10)
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Deja", "I", 10)
    pdf.multi_cell(pdf.epw, 5,
        "Declaracion de uso de inteligencia artificial: se utilizo IA como apoyo para la "
        "redaccion y estructuracion. Las capas de Navigator, capturas, analisis e interpretacion "
        "son responsabilidad de la pareja (Figueroa y Chile).",
        align="C")

    # 1 CONCEPTOS
    pdf.add_page()
    pdf.h1("1. Conceptos clave de MITRE ATT&CK")
    pdf.p(
        "MITRE ATT&CK es un marco de conocimiento publico que describe como actuan adversarios reales. "
        "En este taller se uso la matriz Enterprise vigente (v20). A partir de la v19, Defense Evasion "
        "se dividio en Stealth (TA0005) y Defense Impairment (TA0112); por ello hay 15 tacticas, no 14. "
        "Ese cambio se menciona tambien en el video.")
    pdf.fig("ATTCK_Matriz_Enterprise_v20.png", "Matriz Enterprise ATT&CK v20 con Stealth y Defense Impairment")

    conceptos = [
        ("Tactica",
         "Es el para que: el objetivo del atacante en una etapa. Son las columnas de la matriz "
         "(Reconocimiento, Acceso inicial, Ejecucion, Persistencia, Impacto, etc.). "
         "Ejemplo propio en NovaCompras: la tactica Acceso inicial busca entrar al entorno "
         "corporativo o al panel de merchants de la tienda."),
        ("Tecnica / subtecnica",
         "Es el como: el metodo concreto, con ID T####. Ejemplo propio: T1566.001 Spearphishing "
         "Attachment (correo con adjunto falso de pasarela) o T1059.007 JavaScript para inyectar "
         "un skimmer en el checkout."),
        ("Procedimiento",
         "Es la forma especifica en que un actor real aplico la tecnica, documentada en Procedure "
         "Examples. Ejemplo propio: FIN6 inyecto JavaScript malicioso en paginas de pago de tiendas "
         "online (Magecart), segun la pagina de T1059.007."),
        ("Mitigacion",
         "Es la medida que previene o reduce el exito de una tecnica (ID M####). Ejemplo propio: "
         "M1032 Multi-factor Authentication frente a Valid Accounts (T1078) en la VPN y el panel "
         "de NovaCompras."),
        ("Grupo",
         "Actor de amenaza documentado (G####). Ejemplo propio: FIN6 (G0037), tambien conocido "
         "como Magecart Group 6, relevante para e-commerce."),
        ("Software",
         "Malware o herramienta (S####). Ejemplo propio: FrameworkPOS (S0503) usado por FIN6 y "
         "Pillowmint (S0517) usado por FIN7."),
    ]
    for n, d in conceptos:
        pdf.h2(n)
        pdf.p(d)

    # 2 ORG
    pdf.add_page()
    pdf.h1("2. Organizacion ficticia: NovaCompras")
    pdf.p(
        "NovaCompras es un comercio electronico multicanal (sitio web y aplicacion movil) "
        "especializado en electronica y electrodomesticos. Cuenta con aproximadamente 180 empleados, "
        "un catalogo de mas de 25 000 SKU y un volumen estimado de 40 000 pedidos mensuales. "
        "Sus sistemas criticos incluyen: (1) plataforma de e-commerce y checkout propio; "
        "(2) panel de merchants y administracion; (3) pasarela de pagos con tokenizacion; "
        "(4) ERP de inventario y WMS de bodegas; (5) Active Directory corporativo y VPN; "
        "(6) CRM con datos de clientes. La informacion mas valiosa es la PII de clientes, "
        "los datos de tarjeta en transito en el checkout, las credenciales administrativas del panel "
        "y la disponibilidad de la tienda (ingresos diarios). Un ataque exitoso puede combinar "
        "skimming de pagos (impacto PCI-DSS y reputacion) con ransomware que detenga pedidos y logistica.")

    # 3 GRUPOS
    pdf.h1("3. Grupos y software del sector (comercio electronico / retail)")
    pdf.h2("3.1 Tres grupos (G####)")
    pdf.p(
        "FIN6 (G0037) — Alias: Magecart Group 6, ITG08, Camouflage Tempest. "
        "Justificacion: grupo de ciberdelito financiero que compromete PoS en hospitality/retail y, "
        "como Magecart Group 6, inyecta skimmers JavaScript en sitios de e-commerce para robar datos "
        "de pago. Fuente: https://attack.mitre.org/groups/G0037/")
    pdf.fig("ATTCK_FIN6_G0037.png", "Pagina ATT&CK de FIN6 (G0037)")

    pdf.add_page()
    pdf.p(
        "FIN7 (G0046) — Alias: Sangria Tempest, Carbon Spider. "
        "Justificacion: actor financiero que ha atacado retail, restaurantes y hospitality con malware "
        "de PoS; desde 2020 opera ransomware (REvil/Darkside), relevante para el impacto sobre la "
        "continuidad de NovaCompras. Fuente: https://attack.mitre.org/groups/G0046/")
    pdf.fig("ATTCK_FIN7_G0046.png", "Pagina ATT&CK de FIN7 (G0046)")

    pdf.add_page()
    pdf.p(
        "FIN13 (G1016) — Alias: Elephant Beetle. "
        "Justificacion: grupo financiero que ataca retail, hospitality y finanzas en Mexico y America "
        "Latina; roba PII y datos financieros. Pertinente por el contexto regional. "
        "Fuente: https://attack.mitre.org/groups/G1016/")
    pdf.fig("ATTCK_FIN13_G1016.png", "Pagina ATT&CK de FIN13 (G1016)")

    pdf.add_page()
    pdf.h2("3.2 Dos programas maliciosos (S####)")
    pdf.p(
        "FrameworkPOS (S0503) — Alias Trinity. Malware PoS usado por FIN6 para recolectar datos de "
        "tarjetas desde memoria. Ilustra la capacidad de robo de pagos del mismo actor Magecart. "
        "Fuente: https://attack.mitre.org/software/S0503/")
    pdf.fig("ATTCK_FrameworkPOS_S0503.png", "FrameworkPOS (S0503)")
    pdf.p(
        "Pillowmint (S0517). Malware PoS de FIN7 para captura de informacion de tarjetas. "
        "Fuente: https://attack.mitre.org/software/S0517/")
    pdf.fig("ATTCK_Pillowmint_S0517.png", "Pillowmint (S0517)")

    # 4 NAVIGATOR
    pdf.add_page()
    pdf.h1("4. Capas de Navigator y mapa de calor")
    pdf.p(
        "Se elaboraron 6 capas (>=5 exigidas): tres de grupos (puntaje 1, color distintivo y comentarios), "
        "mapa de calor con Create Layer from other layers y expresion a+b+c, capa de cadena de ataque "
        "(rojo, con comentarios de procedimiento) y capa de defensa (verde). Version ATT&CK v20 / Navigator 5.x. "
        "Las capas JSON se entregan en el ZIP.")

    pdf.fig("FIN6_G0037.png", "Capa por grupo: FIN6 (azul, puntaje 1)")
    pdf.add_page()
    pdf.fig("FIN7_G0046.png", "Capa por grupo: FIN7 (morado, puntaje 1)")
    pdf.fig("FIN13_G1016.png", "Capa por grupo: FIN13 (teal, puntaje 1)")
    pdf.add_page()
    pdf.fig("Mapa_Calor_Ecommerce.png", "Mapa de calor a+b+c (recurrencia sectorial)")

    pdf.h2("4.1 Cinco tecnicas mas recurrentes (puntaje 3/3) y significado")
    tops = [
        ("T1053.005", "Scheduled Task/Job: Scheduled Task",
         "Los tres grupos usan tareas programadas para persistencia. En NovaCompras implica auditar Task Scheduler en servidores de aplicacion y estaciones admin."),
        ("T1021.001", "Remote Services: Remote Desktop Protocol",
         "RDP es el medio tipico de movimiento lateral. Hay que exigir MFA, jump hosts y bloquear RDP expuesto a Internet."),
        ("T1047", "Windows Management Instrumentation",
         "Permite ejecucion remota living-off-the-land. Se requiere deteccion de WMI anomalo y menor privilegio."),
        ("T1005", "Data from Local System",
         "Tras el acceso recolectan credenciales, archivos y dumps. En e-commerce incluye configs del checkout y exportes de clientes."),
        ("T1547.001", "Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder",
         "Persistencia en el Registro. Debe monitorearse la integridad de Run/RunOnce."),
    ]
    for i, (tid, name, meaning) in enumerate(tops, 1):
        pdf.p(f"{i}. {tid} — {name}. {meaning}")

    # 5 CADENA
    pdf.add_page()
    pdf.h1("5. Documentacion del ataque con TTP (cadena de NovaCompras)")
    pdf.p(
        "Se plantea una cadena de 7 pasos (>=6) que abarca 6 tacticas distintas (>=5), usando tecnicas "
        "recurrentes del sector. Cada procedimiento esta adaptado a NovaCompras y respaldado por "
        "Procedure Examples reales (grupo G#### + fuente).")
    pdf.fig("Cadena_Ataque_NovaCompras.png", "Capa de ataque (rojo) con comentarios de procedimiento")

    pdf.h2("Tabla de la cadena de ataque")
    rows = [
        ("1", "Reconocimiento", "Gather Victim Identity Information (T1589)",
         "El actor revisa LinkedIn y la pagina de empleos de NovaCompras, identifica personal de TI/pagos y construye correos nombre.apellido@novacompras.com.",
         "FIN13 (G1016): ha investigado empleados para ingenieria social. Fuente: https://attack.mitre.org/groups/G1016/ y tecnica T1589.",
         "M1056 Pre-compromise: sin control preventivo directo; reducir OSINT publico y detectar en acceso inicial. Prioridad: preparacion"),
        ("2", "Acceso inicial", "Phishing: Spearphishing Attachment (T1566.001)",
         "Correo a soporte@novacompras.com que suplanta a un proveedor de pagos, con adjunto Actualizacion_Pasarela_Pago.docx.",
         "FIN6 (G0037) y FIN7 (G0046): Procedure Examples de spearphishing con adjuntos en T1566.001. Fuente: https://attack.mitre.org/techniques/T1566/001/",
         "M1017 User Training + M1054 Software Configuration (SPF/DKIM/DMARC). Prioridad 1"),
        ("3", "Ejecucion", "User Execution: Malicious File (T1204.002)",
         "El analista abre el documento y habilita contenido; se ejecuta PowerShell que descarga un loader en la estacion administrativa.",
         "FIN6 (G0037): Procedure Examples en T1204.002 (documentos maliciosos / PowerShell). Fuente: https://attack.mitre.org/techniques/T1204/002/",
         "M1017 + M1040 Behavior Prevention on Endpoint (ASR). Prioridad 1"),
        ("4", "Persistencia / Acceso", "Valid Accounts (T1078)",
         "Con credenciales obtenidas ingresa al VPN y al panel de merchants como administrador legitimo.",
         "FIN6 y FIN7: Procedure Examples de uso de cuentas validas en T1078. Fuente: https://attack.mitre.org/techniques/T1078/",
         "M1032 Multi-factor Authentication. Prioridad 1"),
        ("5", "Ejecucion / Coleccion", "Command and Scripting Interpreter: JavaScript (T1059.007)",
         "Modifica checkout.js (o un tag GTM) e inyecta skimmer que captura PAN, CVV y datos del comprador al pagar.",
         "FIN6 (G0037): Procedure Examples en T1059.007 — JavaScript malicioso en e-commerce (Magecart). Fuente: https://attack.mitre.org/techniques/T1059/007/",
         "M1021 Restrict Web-Based Content + CSP/SRI + control de cambios. Prioridad 1"),
        ("6", "Exfiltracion", "Exfiltration Over Alternative Protocol: Unencrypted Non-C2 (T1048.003)",
         "El skimmer envia los datos por HTTP POST a un dominio typosquatting similar a pagos de NovaCompras.",
         "FIN6 (G0037): Procedure Examples en T1048.003 — HTTP POST de datos de tarjetas. Fuente: https://attack.mitre.org/techniques/T1048/003/",
         "M1031 Network Intrusion Prevention + M1037 Filter Network Traffic. Prioridad 2"),
        ("7", "Impacto", "Data Encrypted for Impact (T1486)",
         "Cifra servidores de pedidos, inventario y backups locales accesibles; exige rescate en criptomoneda.",
         "FIN7 (G0046): Procedure Examples en T1486 — ransomware (p. ej. Darkside) en big game hunting. Fuente: https://attack.mitre.org/techniques/T1486/",
         "M1053 Data Backup (offline/inmutable). Prioridad 2"),
    ]
    for num, tac, tec, proc, base, mit in rows:
        pdf.h2(f"Paso {num}")
        pdf.p(f"Tactica: {tac}")
        pdf.p(f"Tecnica (ID): {tec}")
        pdf.p(f"Procedimiento en NovaCompras: {proc}")
        pdf.p(f"Base real del procedimiento: {base}")
        pdf.p(f"Mitigacion (ID) y prioridad: {mit}")

    # 6 MITIGACION
    pdf.add_page()
    pdf.h1("6. Plan de mitigacion priorizado, capa de defensa y riesgo residual")
    pdf.p(
        "Criterio de prioridad (como en el ejemplo del taller): primero las mitigaciones que cortan el ataque "
        "en la etapa mas temprana o cubren varias tecnicas a la vez. Si no hay acceso inicial ni ejecucion, "
        "no ocurren skimming ni ransomware.")
    for b in [
        "Prioridad 1 — M1017 User Training: reduce T1566.001 y T1204.002",
        "Prioridad 1 — M1054 Software Configuration (SPF/DKIM/DMARC) + filtrado de adjuntos",
        "Prioridad 1 — M1040 Behavior Prevention on Endpoint (ASR)",
        "Prioridad 1 — M1032 MFA en VPN, AD y panel de merchants (cubre T1078 y reduce movimiento lateral)",
        "Prioridad 1 — Hardening del checkout (CSP, SRI, M1021, monitoreo de integridad JS) frente a T1059.007",
        "Prioridad 2 — M1031 / M1037 filtrado y deteccion de egress frente a T1048.003",
        "Prioridad 2 — M1053 Data Backup inmutable + segmentacion frente a T1486",
        "Pre-compromise M1056 (T1589): sin control preventivo directo; reducir exposicion publica y detectar despues",
    ]:
        pdf.bullet(b)

    pdf.fig("Defensa_NovaCompras.png", "Capa de defensa (verde): tecnicas cubiertas por mitigaciones")
    pdf.h2("Riesgo residual (lo que permanece en rojo / no cubierto del todo)")
    pdf.p(
        "1) T1589 (reconocimiento): no admite control preventivo directo (M1056). "
        "2) MFA incompleto en panel de merchants, consolas cloud o RDP. "
        "3) Scripts de terceros (analytics/GTM) sin inventario ni SRI. "
        "4) Backups montados en la misma red comprometida. "
        "Esas condiciones constituyen el backlog de seguridad de NovaCompras.")

    # 7 CONCLUSIONES
    pdf.h1("7. Conclusiones")
    pdf.p(
        "El perfilado de FIN6, FIN7 y FIN13 muestra que el comercio electronico enfrenta un doble riesgo: "
        "skimming de pagos (Magecart) y ransomware. Las tecnicas mas recurrentes (tareas programadas, RDP, "
        "WMI, recoleccion local y Run keys) confirman un patron hands-on-keyboard tras phishing. "
        "Para NovaCompras, la defensa mas rentable es cortar acceso inicial/ejecucion, MFA integral y "
        "proteccion especifica del checkout. ATT&CK Navigator permitio visualizar recurrencias (mapa a+b+c) "
        "y comunicar mitigaciones con capa de defensa y riesgo residual explicito.")

    # 8 REFERENCIAS APA-ish
    pdf.h1("8. Referencias")
    refs = [
        "Chen, J. (2019). Magecart card skimmers injected into online shops. Trend Micro. https://www.trendmicro.com/",
        "FireEye Threat Intelligence. (2016). Follow the money: Dissecting the operations of the cyber crime group FIN6.",
        "MITRE ATT&CK. (2026). FIN6 (G0037). https://attack.mitre.org/groups/G0037/",
        "MITRE ATT&CK. (2026). FIN7 (G0046). https://attack.mitre.org/groups/G0046/",
        "MITRE ATT&CK. (2026). FIN13 (G1016). https://attack.mitre.org/groups/G1016/",
        "MITRE ATT&CK. (2026). FrameworkPOS (S0503). https://attack.mitre.org/software/S0503/",
        "MITRE ATT&CK. (2026). Pillowmint (S0517). https://attack.mitre.org/software/S0517/",
        "MITRE ATT&CK. (2026). Phishing: Spearphishing Attachment (T1566.001). https://attack.mitre.org/techniques/T1566/001/",
        "MITRE ATT&CK. (2026). Command and Scripting Interpreter: JavaScript (T1059.007). https://attack.mitre.org/techniques/T1059/007/",
        "MITRE ATT&CK. (2026). Data Encrypted for Impact (T1486). https://attack.mitre.org/techniques/T1486/",
        "MITRE ATT&CK. (2026). Groups. https://attack.mitre.org/groups/",
        "MITRE ATT&CK Navigator. (n.d.). https://mitre-attack.github.io/attack-navigator/",
        "Sygnia Incident Response Team. (2022). Elephant Beetle: Uncovering an organized financial-theft operation.",
        "Ta, V., et al. (2022). FIN13: A cybercriminal threat actor focused on Mexico.",
    ]
    for r in refs:
        pdf.bullet(r)

    pdf.add_page()
    pdf.h1("Anexo. Cumplimiento de requisitos del taller")
    checks = [
        "Sector: comercio electronico; org: NovaCompras (parrafo con sistemas e info valiosa)",
        "Conceptos: tactica, tecnica, procedimiento, mitigacion, grupo, software + cambio v20 (15 tacticas)",
        "3 grupos (FIN6/FIN7/FIN13) y 2 software (FrameworkPOS/Pillowmint) con justificacion y fuente",
        ">=5 capas Navigator JSON: 3 grupos + mapa calor + defensa (+ cadena)",
        "Capas de grupo: puntaje 1, color distintivo y comentarios",
        "Mapa de calor a+b+c con top 5 interpretadas",
        "Cadena >=6 pasos y >=5 tacticas; procedimientos adaptados; base real G####; mitigaciones M#### priorizadas",
        "Capa defensa verde + riesgo residual explicado",
        "PDF con orden exigido + declaracion de IA",
        "ZIP con JSON; nombres ATTACK_ComercioElectronico_Figueroa_Chile.*",
        "Video 15-20 min con capturas ATT&CK/Navigator y capitulos; enlace en portada",
    ]
    for c in checks:
        pdf.bullet(c)

    out = ROOT / "ATTACK_ComercioElectronico_Figueroa_Chile.pdf"
    pdf.output(str(out))
    print("PDF OK", out)
    return out


def rebuild_zip():
    zpath = ROOT / "ATTACK_ComercioElectronico_Figueroa_Chile.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(CAPAS.glob("*.json")):
            zf.write(p, arcname=p.name)
        for p in sorted(CAPTURAS.glob("*.png")):
            zf.write(p, arcname=f"capturas/{p.name}")
    print("ZIP OK", zpath)


def write_checklist():
    text = f"""# Checklist de cumplimiento — Taller MITRE ATT&CK

## Cumple

| Requisito | Estado |
|---|---|
| Sector comercio electronico + org ficticia NovaCompras | SI |
| Conceptos propios + cambio v20 (Stealth/Defense Impairment) | SI |
| 3 grupos + 2 software con fuente | SI |
| >=5 capas JSON (6: 3 grupos + calor + cadena + defensa) | SI |
| Puntaje 1, colores, comentarios en capas | SI |
| Mapa de calor a+b+c + top 5 explicadas | SI |
| Cadena >=6 pasos / >=5 tacticas + base real + mitigaciones | SI |
| Capa defensa verde + riesgo residual | SI |
| PDF orden exigido + declaracion IA | SI |
| Nombres ATTACK_ComercioElectronico_Figueroa_Chile.* | SI |
| Video ~15.7 min con ATT&CK/Navigator | SI |
| Enlace video en portada | SI (GitHub) |

## Pendiente humano / aula

| Requisito | Nota |
|---|---|
| YouTube no oculto | Subir el MP4 y reemplazar el enlace de la portada si el docente exige YouTube |
| Rostros visibles de ambos | Rubrica: si no aparecen, ese integrante obtiene mitad de la nota del video. Grabar toma con camara + este video en pantalla |
| Registro del sector en aula virtual | Confirmar cupo comercio electronico |

## Enlaces

- Repo: {REPO_URL}
- Video: {VIDEO_URL}
"""
    path = ROOT / "docs" / "CHECKLIST_CUMPLIMIENTO.md"
    path.write_text(text, encoding="utf-8")
    print("Checklist:", path)


if __name__ == "__main__":
    annotate_group_layers()
    build_pdf()
    rebuild_zip()
    write_checklist()
