# -*- coding: utf-8 -*-
"""Genera capas Navigator JSON, PDF APA 7, guion de video y ZIP del taller MITRE ATT&CK."""
import json
import zipfile
from pathlib import Path
from fpdf import FPDF

ROOT = Path(r"C:\Users\carlo\Music\Taller MITRE ATT&CK")
CAPAS = ROOT / "capas"
DOCS = ROOT / "docs"
CAPAS.mkdir(exist_ok=True)
DOCS.mkdir(exist_ok=True)

# Técnicas por grupo (Enterprise ATT&CK v20) — IDs verificados en attack.mitre.org
FIN6 = [
    "T1134", "T1087.002", "T1560", "T1560.003", "T1119", "T1547.001", "T1110.002",
    "T1059", "T1059.001", "T1059.003", "T1059.007", "T1555", "T1555.003", "T1213.006",
    "T1005", "T1074.002", "T1685", "T1573.002", "T1048.003", "T1068", "T1070.004",
    "T1036.004", "T1046", "T1095", "T1027.010", "T1588.002", "T1003.001", "T1003.003",
    "T1566.001", "T1566.003", "T1572", "T1021.001", "T1018", "T1053.005", "T1553.002",
    "T1569.002", "T1204.002", "T1078", "T1102", "T1047",
]

FIN7 = [
    "T1087.002", "T1583.001", "T1071.004", "T1547.001", "T1059", "T1543.003", "T1486",
    "T1005", "T1140", "T1587.001", "T1686", "T1546.011", "T1567.002", "T1190", "T1210",
    "T1008", "T1591", "T1564.001", "T1105", "T1674", "T1559.002", "T1036.004", "T1571",
    "T1027.010", "T1588.002", "T1069.002", "T1566.001", "T1057", "T1572", "T1620",
    "T1219", "T1021.001", "T1091", "T1053.005", "T1113", "T1608.001", "T1558.003",
    "T1553.002", "T1195.002", "T1218.005", "T1082", "T1033", "T1569.002", "T1124",
    "T1204.001", "T1078", "T1125", "T1497.002", "T1102.002", "T1047",
]

FIN13 = [
    "T1134.003", "T1087", "T1087.002", "T1098.007", "T1071.001", "T1560.001",
    "T1547.001", "T1059.001", "T1059.003", "T1059.005", "T1136.001", "T1005",
    "T1565", "T1074.001", "T1140", "T1587.001", "T1190", "T1133", "T1083",
    "T1657", "T1589", "T1590.004", "T1564.001", "T1574.001", "T1105", "T1056.001",
    "T1036", "T1036.004", "T1036.005", "T1556", "T1046", "T1135", "T1588.002",
    "T1003.001", "T1003.002", "T1003.003", "T1069", "T1572", "T1090.001",
    "T1021.001", "T1021.002", "T1021.004", "T1021.006", "T1053.005", "T1505.003",
    "T1082", "T1016", "T1016.001", "T1049", "T1552.001", "T1550.002", "T1078.001",
    "T1047",
]

# Cadena de ataque NovaCompras (comentarios para capa)
CADENA = [
    {
        "techniqueID": "T1589",
        "tactic": "reconnaissance",
        "comment": "Reconocimiento: el actor investiga en LinkedIn a personal de TI y finanzas de NovaCompras para armar la lista de correos nombre.apellido@novacompras.com",
        "color": "#e74c3c",
        "score": 1,
    },
    {
        "techniqueID": "T1566.001",
        "tactic": "initial-access",
        "comment": "Acceso inicial: correo spearphishing a soporte@novacompras.com con adjunto 'Actualizacion_Pasarela_Pago.docx' que descarga un loader",
        "color": "#e74c3c",
        "score": 1,
    },
    {
        "techniqueID": "T1204.002",
        "tactic": "execution",
        "comment": "Ejecucion: el analista abre el documento y habilita contenido; se ejecuta PowerShell malicioso",
        "color": "#e74c3c",
        "score": 1,
    },
    {
        "techniqueID": "T1078",
        "tactic": "persistence",
        "comment": "Persistencia/movimiento: usa credenciales administrativas capturadas del panel de merchants y de Active Directory",
        "color": "#e74c3c",
        "score": 1,
    },
    {
        "techniqueID": "T1059.007",
        "tactic": "execution",
        "comment": "Coleccion Magecart: inyecta JavaScript skimmer en checkout.js de NovaCompras para capturar datos de tarjeta",
        "color": "#e74c3c",
        "score": 1,
    },
    {
        "techniqueID": "T1048.003",
        "tactic": "exfiltration",
        "comment": "Exfiltracion: envia datos de pago mediante HTTP POST a un dominio falso similar a pagos-novacompras.com",
        "color": "#e74c3c",
        "score": 1,
    },
    {
        "techniqueID": "T1486",
        "tactic": "impact",
        "comment": "Impacto: cifra servidores de pedidos, inventario y backups locales; exige rescate en criptomoneda",
        "color": "#e74c3c",
        "score": 1,
    },
]

DEFENSA = [
    {"techniqueID": "T1566.001", "tactic": "initial-access", "color": "#27ae60", "score": 1,
     "comment": "Cubierta por M1017 User Training + M1054 Software Configuration (SPF/DKIM/DMARC) + filtrado de adjuntos"},
    {"techniqueID": "T1204.002", "tactic": "execution", "color": "#27ae60", "score": 1,
     "comment": "Cubierta por M1017 + M1040 Behavior Prevention on Endpoint (ASR)"},
    {"techniqueID": "T1078", "tactic": "persistence", "color": "#27ae60", "score": 1,
     "comment": "Cubierta por M1032 Multi-factor Authentication en VPN, AD y panel de merchants"},
    {"techniqueID": "T1059.007", "tactic": "execution", "color": "#27ae60", "score": 1,
     "comment": "Cubierta por M1021 Restrict Web-Based Content, CSP estricto, SRI y revision de cambios en checkout"},
    {"techniqueID": "T1048.003", "tactic": "exfiltration", "color": "#27ae60", "score": 1,
     "comment": "Cubierta por M1031 Network Intrusion Prevention y M1037 Filter Network Traffic hacia dominios no autorizados"},
    {"techniqueID": "T1486", "tactic": "impact", "color": "#27ae60", "score": 1,
     "comment": "Cubierta por M1053 Data Backup (backups offline/inmutables) y segmentacion"},
    # T1589 permanece sin control preventivo directo (M1056 Pre-compromise)
]


def base_layer(name, description, techniques, gradient=None):
    layer = {
        "name": name,
        "versions": {"attack": "20", "navigator": "5.1.0", "layer": "4.5"},
        "domain": "enterprise-attack",
        "description": description,
        "filters": {
            "platforms": [
                "Windows", "Linux", "macOS", "Network", "PRE",
                "Office 365", "SaaS", "IaaS", "Google Workspace", "Azure AD", "Containers",
            ]
        },
        "sorting": 0,
        "layout": {
            "layout": "side",
            "aggregateFunction": "average",
            "showID": True,
            "showName": True,
            "showAggregateScores": False,
            "countUnscored": False,
            "expandedSubtechniques": "none",
        },
        "hideDisabled": False,
        "techniques": techniques,
        "gradient": gradient or {
            "colors": ["#ffffff", "#66b1ff", "#ff6666"],
            "minValue": 0,
            "maxValue": 3,
        },
        "legendItems": [],
        "metadata": [
            {"name": "organizacion", "value": "NovaCompras"},
            {"name": "sector", "value": "comercio electronico"},
            {"name": "autores", "value": "Luis Figueroa; Carlos Chile"},
            {"name": "attack_version", "value": "v20"},
        ],
        "links": [],
        "showTacticRowBackground": False,
        "tacticRowBackground": "#dddddd",
        "selectTechniquesAcrossTactics": True,
        "selectSubtechniquesWithParent": False,
        "selectVisibleTechniques": False,
    }
    return layer


def techniques_colored(ids, color, score=1):
    return [
        {
            "techniqueID": tid,
            "color": color,
            "comment": "",
            "enabled": True,
            "score": score,
            "showSubtechniques": True,
        }
        for tid in ids
    ]


def build_heatmap():
    from collections import Counter
    c = Counter()
    for tid in FIN6 + FIN7 + FIN13:
        # normalizar a técnica padre para conteo de overlap útil
        c[tid] += 1
    # También contar padres
    parents = Counter()
    for tid, n in c.items():
        parents[tid] += n
        if "." in tid:
            parents[tid.split(".")[0]] += 0  # no inflar artificialmente
    techniques = []
    for tid, score in sorted(parents.items(), key=lambda x: (-x[1], x[0])):
        if score <= 0:
            continue
        color = "#ffffff"
        if score == 1:
            color = "#f5cba7"
        elif score == 2:
            color = "#e67e22"
        else:
            color = "#c0392b"
        techniques.append({
            "techniqueID": tid,
            "color": color,
            "comment": f"Recurrencia entre FIN6/FIN7/FIN13: puntaje {score}",
            "enabled": True,
            "score": score,
            "showSubtechniques": True,
        })
    return techniques, parents


def save_layers():
    layers = {}
    layers["FIN6_G0037"] = base_layer(
        "FIN6 (G0037) - Comercio electronico",
        "Tecnicas de FIN6 / Magecart Group 6 contra retail y e-commerce. Color azul. Puntaje 1.",
        techniques_colored(FIN6, "#3498db", 1),
    )
    layers["FIN6_G0037"]["legendItems"] = [{"label": "FIN6", "color": "#3498db"}]

    layers["FIN7_G0046"] = base_layer(
        "FIN7 (G0046) - Retail y ransomware",
        "Tecnicas de FIN7 contra retail/hospitality y operaciones de ransomware. Color morado. Puntaje 1.",
        techniques_colored(FIN7, "#9b59b6", 1),
    )
    layers["FIN7_G0046"]["legendItems"] = [{"label": "FIN7", "color": "#9b59b6"}]

    layers["FIN13_G1016"] = base_layer(
        "FIN13 (G1016) - Retail LatAm",
        "Tecnicas de FIN13 / Elephant Beetle contra retail y finanzas en America Latina. Color teal. Puntaje 1.",
        techniques_colored(FIN13, "#1abc9c", 1),
    )
    layers["FIN13_G1016"]["legendItems"] = [{"label": "FIN13", "color": "#1abc9c"}]

    heat_techs, counts = build_heatmap()
    layers["Mapa_Calor_Ecommerce"] = base_layer(
        "Mapa de calor - Comercio electronico (a+b+c)",
        "Combinacion FIN6+FIN7+FIN13. Puntaje = recurrencia. Naranja/rojo = mas usadas en el sector.",
        heat_techs,
        gradient={"colors": ["#ffffff", "#f5cba7", "#e67e22", "#c0392b"], "minValue": 0, "maxValue": 3},
    )
    layers["Mapa_Calor_Ecommerce"]["legendItems"] = [
        {"label": "1 grupo", "color": "#f5cba7"},
        {"label": "2 grupos", "color": "#e67e22"},
        {"label": "3 grupos", "color": "#c0392b"},
    ]

    layers["Cadena_Ataque_NovaCompras"] = base_layer(
        "Cadena de ataque - NovaCompras",
        "7 pasos TTP contra NovaCompras: reconocimiento hasta impacto (skimming + ransomware).",
        [{**t, "enabled": True, "showSubtechniques": True} for t in CADENA],
    )
    layers["Cadena_Ataque_NovaCompras"]["legendItems"] = [
        {"label": "Paso de la cadena", "color": "#e74c3c"}
    ]

    layers["Defensa_NovaCompras"] = base_layer(
        "Capa de defensa - NovaCompras",
        "Tecnicas cubiertas por mitigaciones propuestas (verde). T1589 queda como riesgo residual (pre-compromise).",
        [{**t, "enabled": True, "showSubtechniques": True} for t in DEFENSA],
    )
    layers["Defensa_NovaCompras"]["legendItems"] = [
        {"label": "Mitigada", "color": "#27ae60"},
    ]

    paths = []
    for name, layer in layers.items():
        p = CAPAS / f"{name}.json"
        p.write_text(json.dumps(layer, ensure_ascii=False, indent=2), encoding="utf-8")
        paths.append(p)
        print(f"Capa: {p.name}")
    return paths, counts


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

    def chapter_title(self, num, title):
        self.set_x(self.l_margin)
        self.set_font("Deja", "B", 14)
        self.set_text_color(20, 40, 80)
        self.multi_cell(self.epw, 8, f"{num}. {title}")
        self.ln(2)

    def section(self, title):
        self.set_x(self.l_margin)
        self.set_font("Deja", "B", 12)
        self.set_text_color(30, 60, 100)
        self.multi_cell(self.epw, 7, title)
        self.ln(1)

    def body(self, text):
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


def build_pdf(counts):
    pdf = PDF(format="letter")
    pdf.set_auto_page_break(auto=True, margin=20)

    def t(s):
        return s

    def center_line(txt, size=12, style="", h=7):
        pdf.set_x(pdf.l_margin)
        pdf.set_font("Deja", style, size)
        pdf.multi_cell(pdf.epw, h, t(txt), align="C")

    # Portada
    pdf.add_page()
    pdf.ln(40)
    center_line("Taller MITRE ATT&CK", size=18, style="B", h=10)
    center_line("Perfilado de amenazas en comercio electrónico", size=14, style="B", h=8)
    pdf.ln(8)
    center_line("Organización ficticia: NovaCompras", size=12)
    center_line("Sector: Comercio electrónico", size=12)
    pdf.ln(10)
    center_line("Integrantes:", size=12)
    center_line("Luis Figueroa", size=12, style="B")
    center_line("Carlos Chile", size=12, style="B")
    pdf.ln(10)
    center_line("Asignatura: Hacking Ético · 8.º semestre · Carrera de Software", size=11, h=6)
    center_line("Versión ATT&CK de referencia: v20 (13 de octubre de 2026)", size=11, h=6)
    pdf.ln(8)
    center_line("Enlace al video (YouTube): [COMPLETAR CON EL ENLACE DEL VIDEO]", size=11, h=6)
    pdf.ln(15)
    pdf.set_x(pdf.l_margin)
    pdf.set_font("Deja", "I", 10)
    pdf.multi_cell(pdf.epw, 5, t(
        "Declaración de uso de IA: se utilizó inteligencia artificial como apoyo para la "
        "redacción y estructuración del documento. Las capas de Navigator, el análisis del "
        "sector y la interpretación son responsabilidad de la pareja."
    ), align="C")

    # 1. Conceptos
    pdf.add_page()
    pdf.chapter_title("1", t("Conceptos clave de MITRE ATT&CK"))
    pdf.body(t(
        "MITRE ATT&CK es un marco de conocimiento que describe el comportamiento de adversarios reales. "
        "Para este taller se usó la matriz Enterprise en su versión vigente v20. A partir de la v19, la antigua "
        "táctica Defense Evasion se dividió en Stealth (TA0005) y Defense Impairment (TA0112); por ello la matriz "
        "Enterprise pasa de 14 a 15 tácticas. Ese cambio debe mencionarse también en el video."
    ))

    conceptos = [
        ("Táctica", "El «para qué»: el objetivo del atacante en una etapa del ataque. Son las columnas de la matriz (Reconocimiento, Acceso inicial, Ejecución, Persistencia, etc.). Ejemplo propio: en NovaCompras, Acceso inicial es lograr entrar al entorno corporativo o al panel de la tienda."),
        ("Técnica / subtécnica", "El «cómo»: el método concreto (ID T####). Ejemplo: Phishing: Spearphishing Attachment (T1566.001) o Command and Scripting Interpreter: JavaScript (T1059.007) para skimming en el checkout."),
        ("Procedimiento", "La forma específica en que un actor real aplicó la técnica, documentada en Procedure Examples. Ejemplo: FIN6 inyectó JavaScript malicioso en páginas de pago de tiendas online."),
        ("Mitigación", "Medida que previene o reduce el éxito de una técnica (ID M####). Ejemplo: Multi-factor Authentication (M1032) para Valid Accounts (T1078)."),
        ("Grupo", "Actor de amenaza documentado (ID G####). Ejemplo: FIN6 (G0037), también conocido como Magecart Group 6."),
        ("Software", "Malware o herramienta usada por atacantes (ID S####). Ejemplo: FrameworkPOS (S0503) y Pillowmint (S0517)."),
    ]
    for nombre, desc in conceptos:
        pdf.section(t(nombre))
        pdf.body(t(desc))

    # 2. Organizacion
    pdf.chapter_title("2", t("Organizacion ficticia: NovaCompras"))
    pdf.body(t(
        "NovaCompras es un comercio electronico multicanal (sitio web y aplicacion movil) especializado en "
        "electronica y electrodomesticos. Opera con aproximadamente 180 empleados, un catalogo de mas de "
        "25 000 SKU y un volumen estimado de 40 000 pedidos mensuales. Sus sistemas criticos incluyen: "
        "(1) plataforma de e-commerce y checkout propio; (2) panel de merchants y administracion; "
        "(3) pasarela de pagos con tokenizacion; (4) ERP/inventario y WMS de bodegas; "
        "(5) Active Directory corporativo y VPN; (6) CRM con datos de clientes. "
        "La informacion mas valiosa es la base de clientes (PII), datos de tarjetas en transito en el checkout, "
        "credenciales administrativas del panel, y la disponibilidad de la tienda (ingresos diarios). "
        "Un ataque exitoso puede combinar skimming de pagos (perdida de confianza y multas PCI-DSS) con "
        "ransomware que detenga pedidos y logistica."
    ))

    # 3. Grupos y software
    pdf.chapter_title("3", t("Grupos y software del sector"))
    pdf.section(t("3.1 Grupos de amenaza (G####)"))

    pdf.body(t(
        "FIN6 (G0037) - Alias: Magecart Group 6, ITG08, Camouflage Tempest. "
        "Justificacion: grupo de ciberdelito financiero que compromete PoS en retail/hospitality y, "
        "como Magecart Group 6, inyecta skimmers JavaScript en sitios de e-commerce para robar datos de pago. "
        "Fuente: https://attack.mitre.org/groups/G0037/ (descripcion oficial y tecnica T1059.007)."
    ))
    pdf.body(t(
        "FIN7 (G0046) - Alias: Sangria Tempest, Carbon Spider. "
        "Justificacion: actor motivado financieramente que ha atacado retail, restaurantes y hospitality "
        "con malware de PoS; desde 2020 evoluciona a ransomware (REvil/Darkside). Es representativo del "
        "riesgo de impacto sobre la continuidad de NovaCompras. "
        "Fuente: https://attack.mitre.org/groups/G0046/"
    ))
    pdf.body(t(
        "FIN13 (G1016) - Alias: Elephant Beetle. "
        "Justificacion: grupo financiero que ataca industrias de retail, hospitality y finanzas en Mexico "
        "y America Latina desde al menos 2016; roba PII, datos financieros y realiza fraude. Es pertinente "
        "por el contexto regional de NovaCompras. "
        "Fuente: https://attack.mitre.org/groups/G1016/"
    ))

    pdf.section(t("3.2 Software malicioso (S####)"))
    pdf.body(t(
        "FrameworkPOS (S0503) - Alias: Trinity. Malware de point-of-sale usado por FIN6 para recolectar "
        "datos de tarjetas desde memoria de procesos. Aunque NovaCompras es e-commerce, ilustra la "
        "capacidad de robo de pagos del mismo actor que tambien hace skimming web. "
        "Fuente: https://attack.mitre.org/software/S0503/"
    ))
    pdf.body(t(
        "Pillowmint (S0517) - Malware de PoS asociado a FIN7 para captura de informacion de tarjetas. "
        "Refuerza el patron de amenaza al retail y el posible pivote desde compromiso corporativo hacia "
        "sistemas de pago. Fuente: https://attack.mitre.org/software/S0517/"
    ))

    # 4. Navigator y mapa de calor
    pdf.chapter_title("4", t("Capas de Navigator y mapa de calor"))
    pdf.body(t(
        "Se generaron al menos cinco capas exportables en JSON: (1) FIN6, (2) FIN7, (3) FIN13, "
        "(4) mapa de calor combinado con expresion de puntaje tipo a+b+c, (5) capa de defensa en verde. "
        "Adicionalmente se incluye una capa de la cadena de ataque de NovaCompras. "
        "Cada capa de grupo usa puntaje 1 y un color distintivo. El mapa de calor suma recurrencias: "
        "puntaje 3 indica tecnicas vistas en los tres grupos."
    ))
    pdf.section(t("4.1 Las 5 técnicas más recurrentes"))

    significados = {
        "T1053.005": "Los tres grupos usan tareas programadas para persistencia de loaders o malware de pago. En NovaCompras implica revisar Task Scheduler en servidores de aplicación y estaciones de administración.",
        "T1021.001": "RDP es el medio preferido de movimiento lateral tras obtener credenciales. Hay que reforzar MFA, jump hosts y bloqueo de RDP directo a Internet.",
        "T1047": "WMI permite ejecución remota living-off-the-land. La detección de WMI anómalo y el menor privilegio son críticos.",
        "T1005": "Tras el acceso, recolectan datos locales (credenciales, archivos, dumps). En e-commerce incluye configs del checkout y exportaciones de clientes.",
        "T1547.001": "Claves Run del Registro aseguran el reinicio del malware. Debe monitorearse la integridad de Run/RunOnce.",
    }

    verified = []
    for tid, name in [
        ("T1053.005", "Scheduled Task/Job: Scheduled Task"),
        ("T1021.001", "Remote Services: Remote Desktop Protocol"),
        ("T1047", "Windows Management Instrumentation"),
        ("T1005", "Data from Local System"),
        ("T1547.001", "Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder"),
    ]:
        sc = sum(1 for g in (FIN6, FIN7, FIN13) if tid in g)
        verified.append((sc, tid, name))

    for i, (sc, tid, name) in enumerate(verified, 1):
        pdf.body(t(f"{i}. {tid} — {name} (puntaje {sc}/3). {significados.get(tid, '')}"))

    pdf.body(t(
        "Nota de uso en Navigator: Open Existing Layer -> cargar los JSON de cada grupo; luego "
        "Create Layer from other layers con expresion a+b+c para reproducir el mapa de calor. "
        "Las imagenes de las capas deben capturarse desde el navegador para el video y anexarse a esta entrega."
    ))

    # 5. Cadena de ataque
    pdf.chapter_title("5", t("Cadena de ataque (TTP) contra NovaCompras"))
    pdf.body(t(
        "Se plantea una cadena de al menos 7 pasos y 6 tacticas distintas, basada en tecnicas recurrentes "
        "del sector y en Procedure Examples reales de ATT&CK, adaptados a NovaCompras."
    ))

    rows = [
        ("1", "Reconocimiento", "Gather Victim Identity Information (T1589)",
         "El actor revisa LinkedIn y la pagina de empleos de NovaCompras, identifica analistas de TI y del area de pagos, y construye correos institucionales.",
         "FIN13 (G1016): ha investigado empleados para ataques de ingenieria social. Fuente: pagina del grupo / tecnica T1589.",
         "M1056 Pre-compromise: no hay control preventivo directo; reducir exposicion publica y detectar en acceso inicial. Prioridad: preparacion"),
        ("2", "Acceso inicial", "Phishing: Spearphishing Attachment (T1566.001)",
         "Se envia a soporte y a un analista de la pasarela un correo que suplanta a un proveedor de pagos, con el adjunto Actualizacion_Pasarela_Pago.docx.",
         "FIN6 (G0037) y FIN7 (G0046): spearphishing con adjuntos maliciosos. Procedure Examples en T1566.001.",
         "M1017 User Training + M1054 Software Configuration (SPF/DKIM/DMARC). Prioridad 1"),
        ("3", "Ejecucion", "User Execution: Malicious File (T1204.002)",
         "La victima abre el documento y habilita contenido; se lanza un script PowerShell que descarga un loader en la estacion administrativa.",
         "FIN6 (G0037): documentos maliciosos para inducir ejecucion de PowerShell. Procedure Examples en T1204.002.",
         "M1017 + M1040 Behavior Prevention on Endpoint. Prioridad 1"),
        ("4", "Persistencia / Acceso", "Valid Accounts (T1078)",
         "Con credenciales obtenidas, el actor ingresa al VPN y al panel de merchants de NovaCompras como si fuera un administrador legitimo.",
         "FIN6 y FIN7: uso de cuentas validas para movimiento lateral. Procedure Examples en T1078.",
         "M1032 Multi-factor Authentication. Prioridad 1"),
        ("5", "Ejecucion / Coleccion", "Command and Scripting Interpreter: JavaScript (T1059.007)",
         "Se modifica el archivo checkout.js (o un tag GTM) de NovaCompras e inyecta un skimmer que captura PAN, CVV y datos del comprador al pagar.",
         "FIN6 (G0037): JavaScript malicioso para robar datos de pago en e-commerce (Magecart). Procedure Examples en T1059.007.",
         "M1021 Restrict Web-Based Content + CSP/SRI + control de cambios. Prioridad 1"),
        ("6", "Exfiltracion", "Exfiltration Over Alternative Protocol: Unencrypted Non-C2 (T1048.003)",
         "El skimmer envia los datos por HTTP POST a un dominio typosquatting similar al de pagos de NovaCompras.",
         "FIN6 (G0037): envio de datos de tarjetas a servidores remotos via HTTP POST. Procedure Examples en T1048.003.",
         "M1031 Network Intrusion Prevention + M1037 Filter Network Traffic. Prioridad 2"),
        ("7", "Impacto", "Data Encrypted for Impact (T1486)",
         "Tras exfiltrar, despliega ransomware en servidores de pedidos, inventario y backups locales accesibles, exigiendo rescate.",
         "FIN7 (G0046): cifrado con ransomware (p. ej. Darkside) en operaciones de big game hunting. Procedure Examples en T1486.",
         "M1053 Data Backup (copias offline/inmutables). Prioridad 2"),
    ]

    for num, tac, tec, proc, base, mit in rows:
        pdf.section(t(f"Paso {num} - {tac}"))
        pdf.body(t(f"Tecnica: {tec}"))
        pdf.body(t(f"Procedimiento en NovaCompras: {proc}"))
        pdf.body(t(f"Base real: {base}"))
        pdf.body(t(f"Mitigacion y prioridad: {mit}"))

    # 6. Plan de mitigacion
    pdf.chapter_title("6", t("Plan de mitigacion priorizado y riesgo residual"))
    pdf.body(t(
        "Criterio de prioridad: primero se cortan los pasos tempranos (phishing, ejecucion de usuario y MFA). "
        "Si el atacante no entra ni ejecuta codigo, no llega al skimmer ni al ransomware. Luego se priorizan "
        "controles que cubren varias tecnicas a la vez (MFA, ASR/EDR, filtrado de egress)."
    ))
    pdf.bullet(t("Prioridad 1 - M1017 User Training: reduce T1566.001 y T1204.002."))
    pdf.bullet(t("Prioridad 1 - M1054 Software Configuration (SPF/DKIM/DMARC) y filtrado de adjuntos: reduce phishing."))
    pdf.bullet(t("Prioridad 1 - M1040 Behavior Prevention on Endpoint: bloquea cadenas de office/script."))
    pdf.bullet(t("Prioridad 1 - M1032 Multi-factor Authentication: neutraliza gran parte de T1078 en VPN/panel/AD."))
    pdf.bullet(t("Prioridad 1 - Hardening del checkout (CSP, SRI, monitoreo de integridad de JS, M1021): mitiga T1059.007."))
    pdf.bullet(t("Prioridad 2 - M1031/M1037 filtrado y deteccion de egress: mitiga T1048.003."))
    pdf.bullet(t("Prioridad 2 - M1053 Data Backup inmutable + segmentacion: mitiga impacto T1486."))
    pdf.bullet(t("Pre-compromise M1056 (T1589): sin control preventivo directo; se reduce OSINT publico y se refuerza deteccion en acceso inicial."))

    pdf.section(t("Capa de defensa y riesgo residual"))
    pdf.body(t(
        "En Navigator, la capa de defensa pinta de verde las tecnicas cubiertas por las mitigaciones anteriores. "
        "El riesgo residual principal es el reconocimiento (T1589): NovaCompras no puede impedir por completo "
        "que un actor recolecte nombres y correos publicos. Ademas, queda riesgo residual de: "
        "(a) abuso de cuentas si MFA no cubre todos los sistemas (panel de merchants, consolas cloud, RDP); "
        "(b) compromiso de la cadena de suministro de scripts de terceros (analytics/GTM) no inventariados; "
        "(c) ransomware si los backups no estan realmente offline o inmutables. "
        "Esas tecnicas/condiciones que permanecen 'en rojo' en una lectura ataque-vs-defensa son el backlog de seguridad."
    ))

    # 7. Conclusiones
    pdf.chapter_title("7", t("Conclusiones"))
    pdf.body(t(
        "El analisis de FIN6, FIN7 y FIN13 muestra que el comercio electronico enfrenta un doble riesgo: "
        "robo de datos de pago (skimming tipo Magecart) y extorsion por ransomware. Las tecnicas mas "
        "recurrentes (tareas programadas, RDP, WMI, recoleccion local y persistencia en Registro) confirman "
        "un patron de intrusiones 'hands-on-keyboard' tras un phishing inicial. Para NovaCompras, la defensa "
        "mas rentable es cortar el acceso inicial y la ejecucion (capacitacion, autenticacion de correo, ASR) "
        "junto con MFA integral y proteccion especifica del checkout. ATT&CK Navigator permitio visualizar "
        "recurrencias (mapa de calor) y comunicar el plan de mitigacion con una capa de defensa y un riesgo residual explicito."
    ))

    # 8. Referencias
    pdf.chapter_title("8", t("Referencias"))
    refs = [
        "MITRE ATT&CK. (2026). Groups. https://attack.mitre.org/groups/",
        "MITRE ATT&CK. (2026). FIN6 (G0037). https://attack.mitre.org/groups/G0037/",
        "MITRE ATT&CK. (2026). FIN7 (G0046). https://attack.mitre.org/groups/G0046/",
        "MITRE ATT&CK. (2026). FIN13 (G1016). https://attack.mitre.org/groups/G1016/",
        "MITRE ATT&CK. (2026). FrameworkPOS (S0503). https://attack.mitre.org/software/S0503/",
        "MITRE ATT&CK. (2026). Pillowmint (S0517). https://attack.mitre.org/software/S0517/",
        "MITRE ATT&CK. (2026). Phishing: Spearphishing Attachment (T1566.001). https://attack.mitre.org/techniques/T1566/001/",
        "MITRE ATT&CK. (2026). Command and Scripting Interpreter: JavaScript (T1059.007). https://attack.mitre.org/techniques/T1059/007/",
        "MITRE ATT&CK. (2026). Data Encrypted for Impact (T1486). https://attack.mitre.org/techniques/T1486/",
        "MITRE ATT&CK Navigator. https://mitre-attack.github.io/attack-navigator/",
        "Chen, J. (2019). Magecart Card Skimmers Injected Into Online Shops. Trend Micro.",
        "FireEye Threat Intelligence. (2016). Follow the Money: Dissecting the Operations of the Cyber Crime Group FIN6.",
        "Ta, V., et al. (2022). FIN13: A Cybercriminal Threat Actor Focused on Mexico.",
        "Sygnia Incident Response Team. (2022). Elephant Beetle: Uncovering an Organized Financial-Theft Operation.",
    ]
    for r in refs:
        pdf.bullet(t(r))

    # Anexo: instrucciones Navigator + capturas
    pdf.chapter_title("Anexo A", t("Como reproducir las capas en Navigator"))
    pdf.bullet(t("Abrir https://mitre-attack.github.io/attack-navigator/"))
    pdf.bullet(t("Open Existing Layer y cargar FIN6_G0037.json, FIN7_G0046.json y FIN13_G1016.json"))
    pdf.bullet(t("Create Layer from other layers; seleccionar las tres; score expression: a+b+c"))
    pdf.bullet(t("Exportar el resultado o usar el JSON Mapa_Calor_Ecommerce.json ya generado"))
    pdf.bullet(t("Cargar Cadena_Ataque_NovaCompras.json y Defensa_NovaCompras.json; capturar pantallas para el video"))
    pdf.bullet(t("Verificar IDs en ATT&CK v20 antes de la exposicion oral"))

    pdf.chapter_title("Anexo B", t("Guion resumido del video (15-20 min)"))
    pdf.body(t(
        "00:00 Presentacion y sector (Figueroa/Chile, comercio electronico, NovaCompras). "
        "01:30 Conceptos ATT&CK y cambio v19/v20 (15 tacticas: Stealth y Defense Impairment). "
        "04:00 Organizacion, 3 grupos y 2 software con fuentes en attack.mitre.org. "
        "07:00 Capas por grupo y mapa de calor en Navigator (mostrar navegador en vivo). "
        "11:00 Cadena de ataque paso a paso. "
        "14:00 Plan de mitigacion, capa verde y riesgo residual. "
        "17:00 Conclusiones. "
        "Ambos integrantes deben aparecer con el rostro visible. Publicar en YouTube no oculto y pegar el enlace en la portada."
    ))

    out = ROOT / "ATTACK_ComercioElectronico_Figueroa_Chile.pdf"
    pdf.output(str(out))
    print(f"PDF: {out}")
    return out


def build_guion():
    text = """# Guion del video — Taller MITRE ATT&CK (NovaCompras)
Duración objetivo: 15–20 minutos. Ambos con cámara (rostro visible). Mostrar navegador en vivo.

## Capítulos (pegar en la descripción de YouTube)
00:00 Presentación y sector elegido
01:30 Conceptos de ATT&CK (incluye cambios de la v20)
04:00 Organización ficticia, grupos y software del sector
07:00 Capas por grupo y mapa de calor en Navigator
11:00 Cadena de ataque: tácticas, técnicas y procedimientos
14:00 Plan de mitigación y capa de defensa
17:00 Conclusiones

## Reparto sugerido
- Luis Figueroa: presentación, conceptos, organización, grupos/software
- Carlos Chile: Navigator (capas + mapa de calor), cadena TTP, mitigaciones y conclusiones
(Pueden invertirlo; lo importante es que ambos hablen y se vean.)

## Qué abrir en el navegador
1. https://attack.mitre.org/groups/G0037/ (FIN6)
2. https://attack.mitre.org/groups/G0046/ (FIN7)
3. https://attack.mitre.org/groups/G1016/ (FIN13)
4. https://attack.mitre.org/software/S0503/ y S0517
5. https://mitre-attack.github.io/attack-navigator/ con los JSON del ZIP

## Frases clave v20
“A partir de la v19, Defense Evasion se dividió en Stealth (TA0005) y Defense Impairment (TA0112); por eso hoy la matriz Enterprise tiene 15 tácticas. Trabajamos con ATT&CK v20.”
"""
    p = DOCS / "Guion_Video_NovaCompras.md"
    p.write_text(text, encoding="utf-8")
    print(f"Guion: {p}")
    return p


def build_zip(layer_paths):
    zpath = ROOT / "ATTACK_ComercioElectronico_Figueroa_Chile.zip"
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in layer_paths:
            zf.write(p, arcname=p.name)
    print(f"ZIP: {zpath}")
    return zpath


def main():
    layer_paths, counts = save_layers()
    build_pdf(counts)
    build_guion()
    build_zip(layer_paths)
    print("Listo.")


if __name__ == "__main__":
    main()
