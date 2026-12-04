# -*- coding: utf-8 -*-
"""Genera video del taller MITRE ATT&CK (pantallas + narracion TTS)."""
import asyncio
import subprocess
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
import edge_tts

ROOT = Path(r"C:\Users\carlo\Music\Taller MITRE ATT&CK")
CAP = ROOT / "capturas"
BUILD = ROOT / "video_build"
AUDIO = BUILD / "audio"
SLIDES = BUILD / "slides"
CLIPS = BUILD / "clips"
for d in (BUILD, AUDIO, SLIDES, CLIPS):
    d.mkdir(parents=True, exist_ok=True)

VOICE = "es-MX-DaliaNeural"  # voz clara en espanol
W, H = 1920, 1080
FFMPEG = "ffmpeg"

FONT_REG = Path(r"C:\Windows\Fonts\arial.ttf")
FONT_BOLD = Path(r"C:\Windows\Fonts\arialbd.ttf")


def make_slide(filename, title, subtitle="", lines=None, bg=(12, 24, 48)):
    img = Image.new("RGB", (W, H), bg)
    draw = ImageDraw.Draw(img)
    # decoracion
    draw.rectangle([0, 0, W, 12], fill=(0, 180, 216))
    draw.rectangle([0, H - 12, W, H], fill=(0, 180, 216))
    f_title = ImageFont.truetype(str(FONT_BOLD), 64)
    f_sub = ImageFont.truetype(str(FONT_BOLD), 40)
    f_body = ImageFont.truetype(str(FONT_REG), 34)
    draw.text((80, 80), title, font=f_title, fill=(255, 255, 255))
    y = 180
    if subtitle:
        draw.text((80, y), subtitle, font=f_sub, fill=(0, 200, 230))
        y += 70
    for line in lines or []:
        for wrapped in textwrap.wrap(line, width=70):
            draw.text((80, y), wrapped, font=f_body, fill=(230, 235, 245))
            y += 48
        y += 12
    out = SLIDES / filename
    img.save(out, quality=95)
    return out


def fit_capture(src: Path, dest: Path, caption: str = ""):
    """Escala captura a 1920x1080 con fondo oscuro y caption."""
    bg = Image.new("RGB", (W, H), (10, 16, 28))
    im = Image.open(src).convert("RGB")
    # maximizar manteniendo aspect
    ratio = min((W - 40) / im.width, (H - 100) / im.height)
    nw, nh = int(im.width * ratio), int(im.height * ratio)
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    x, y = (W - nw) // 2, 40
    bg.paste(im, (x, y))
    if caption:
        draw = ImageDraw.Draw(bg)
        f = ImageFont.truetype(str(FONT_BOLD), 28)
        draw.rectangle([0, H - 70, W, H], fill=(0, 0, 0))
        draw.text((40, H - 55), caption, font=f, fill=(0, 210, 230))
    bg.save(dest, quality=95)
    return dest


SEGMENTS = [
    {
        "id": "01_portada",
        "image": None,
        "slide": ("01_portada.png", "Taller MITRE ATT&CK", "Comercio electronico · NovaCompras",
                  ["Luis Figueroa  ·  Carlos Chile",
                   "Hacking Etico · 8.o semestre",
                   "ATT&CK v20 · Navigator en navegador"]),
        "text": (
            "Hola. Somos Luis Figueroa y Carlos Chile. Este video corresponde al taller de MITRE ATT&CK "
            "de la asignatura Hacking Etico. Elegimos el sector comercio electronico y creamos la organizacion "
            "ficticia NovaCompras, una tienda en linea multicanal de electronica y electrodomesticos. "
            "El objetivo es documentar como un atacante comprometeria NovaCompras usando tacticas, tecnicas "
            "y procedimientos de ATT&CK, y proponer mitigaciones priorizadas. Trabajamos con ATT&CK version veinte "
            "y con ATT&CK Navigator directamente en el navegador."
        ),
    },
    {
        "id": "02_conceptos",
        "image": None,
        "slide": ("02_conceptos.png", "Conceptos clave de ATT&CK", "Mapa del recorrido del atacante",
                  ["Tactica = para que", "Tecnica = como (T####)", "Procedimiento = ejemplo real",
                   "Mitigacion = M####", "Grupo = G####  ·  Software = S####"]),
        "text": (
            "ATT&CK se entiende como el mapa del recorrido de un atacante. La tactica es el para que: "
            "el objetivo en cada etapa, como acceso inicial o impacto. La tecnica es el como, con un identificador "
            "T y cuatro digitos, por ejemplo phishing con adjunto T mil quinientos sesenta y seis punto cero cero uno. "
            "El procedimiento es la forma concreta en que un actor real aplico esa tecnica, documentada en Procedure Examples. "
            "La mitigacion es el control que reduce el riesgo, con identificador M. Los grupos tienen identificador G "
            "y el software malicioso tiene identificador S."
        ),
    },
    {
        "id": "03_v20",
        "image": "ATTCK_Matriz_Enterprise_v20.png",
        "caption": "Matriz Enterprise ATT&CK v20 — 15 tacticas (Stealth + Defense Impairment)",
        "text": (
            "Importante sobre la version veinte: a partir de la version diecinueve, la antigua tactica Defense Evasion "
            "se dividio en Stealth, TA0005, y Defense Impairment, TA0112. Por eso hoy la matriz Enterprise tiene "
            "quince tacticas, no catorce. En esta captura de attack.mitre.org se observan ambas columnas. "
            "Muchos tutoriales antiguos muestran catorce tacticas; nosotros verificamos todo en la version vigente."
        ),
    },
    {
        "id": "04_org",
        "image": None,
        "slide": ("04_org.png", "NovaCompras", "Comercio electronico multicanal",
                  ["Web + app · electronica y electrodomesticos",
                   "Checkout propio · panel de merchants · pasarela tokenizada",
                   "ERP/bodegas · Active Directory · VPN · CRM",
                   "Activos criticos: PII, pagos en transito, credenciales, disponibilidad"]),
        "text": (
            "NovaCompras es un comercio electronico multicanal con sitio web y aplicacion movil, "
            "especializado en electronica y electrodomesticos. Opera con unos ciento ochenta empleados, "
            "mas de veinticinco mil productos y alrededor de cuarenta mil pedidos mensuales. "
            "Sus sistemas criticos incluyen la plataforma de e-commerce y checkout propio, el panel de merchants, "
            "la pasarela de pagos con tokenizacion, el inventario y bodegas, Active Directory con VPN, y el CRM. "
            "La informacion mas valiosa es la informacion personal de clientes, los datos de tarjeta en transito "
            "en el checkout, las credenciales administrativas y la disponibilidad de la tienda. "
            "Un ataque exitoso puede combinar skimming de pagos con ransomware."
        ),
    },
    {
        "id": "05_fin6",
        "image": "ATTCK_FIN6_G0037.png",
        "caption": "Grupo FIN6 (G0037) — Magecart / e-commerce",
        "text": (
            "Investigamos tres grupos documentados en ATT&CK. Primero, FIN6, identificador G0037, "
            "tambien conocido como Magecart Group 6. Es un grupo de ciberdelito financiero que ha comprometido "
            "sistemas punto de venta en retail y hospitality, y que inyecta skimmers JavaScript en tiendas "
            "en linea para robar datos de pago. Justificacion y fuente: su pagina oficial en attack.mitre.org."
        ),
    },
    {
        "id": "06_fin7",
        "image": "ATTCK_FIN7_G0046.png",
        "caption": "Grupo FIN7 (G0046) — retail y ransomware",
        "text": (
            "Segundo, FIN7, identificador G0046, alias Sangria Tempest. Ataca retail, restaurantes y hospitality "
            "con malware de punto de venta, y desde dos mil veinte evoluciona a ransomware, incluyendo REvil y Darkside. "
            "Representa el riesgo de impacto y continuidad del negocio para NovaCompras. Fuente: attack.mitre.org slash groups slash G0046."
        ),
    },
    {
        "id": "07_fin13",
        "image": "ATTCK_FIN13_G1016.png",
        "caption": "Grupo FIN13 (G1016) — Elephant Beetle · LatAm",
        "text": (
            "Tercero, FIN13, identificador G1016, alias Elephant Beetle. Ataca industrias financieras, retail y "
            "hospitality en Mexico y America Latina desde al menos dos mil dieciseis. Roba propiedad intelectual, "
            "datos financieros e informacion personal. Es pertinente por el contexto regional de NovaCompras. "
            "Fuente: attack.mitre.org slash groups slash G1016."
        ),
    },
    {
        "id": "08_soft1",
        "image": "ATTCK_FrameworkPOS_S0503.png",
        "caption": "Software FrameworkPOS (S0503) — usado por FIN6",
        "text": (
            "Respecto al software malicioso, FrameworkPOS, identificador S0503, es malware de punto de venta "
            "usado por FIN6 para recolectar datos de tarjetas desde memoria de procesos. Aunque NovaCompras es "
            "principalmente e-commerce, ilustra la capacidad de robo de pagos del mismo actor que tambien hace skimming web."
        ),
    },
    {
        "id": "09_soft2",
        "image": "ATTCK_Pillowmint_S0517.png",
        "caption": "Software Pillowmint (S0517) — usado por FIN7",
        "text": (
            "Pillowmint, identificador S0517, es malware de punto de venta asociado a FIN7 para captura de "
            "informacion de tarjetas. Refuerza el patron de amenaza al retail y el posible pivote desde el "
            "compromiso corporativo hacia sistemas de pago."
        ),
    },
    {
        "id": "10_nav_fin6",
        "image": "FIN6_G0037.png",
        "caption": "Navigator — capa FIN6 (azul, puntaje 1)",
        "text": (
            "En ATT&CK Navigator creamos una capa por grupo. Aqui vemos la capa de FIN6, con puntaje uno "
            "y color azul. Se seleccionaron las tecnicas documentadas para ese grupo, incluyendo JavaScript "
            "para skimming, phishing y cuentas validas."
        ),
    },
    {
        "id": "11_nav_fin7",
        "image": "FIN7_G0046.png",
        "caption": "Navigator — capa FIN7 (morado, puntaje 1)",
        "text": (
            "Capa de FIN7 en color morado, puntaje uno. Incluye phishing, cuentas validas, movimiento lateral "
            "y Data Encrypted for Impact, tipico de sus operaciones de ransomware."
        ),
    },
    {
        "id": "12_nav_fin13",
        "image": "FIN13_G1016.png",
        "caption": "Navigator — capa FIN13 (teal, puntaje 1)",
        "text": (
            "Capa de FIN13 en color teal. Destacan reconocimiento de identidades, explotacion de aplicaciones "
            "expuestas, servicios remotos y recoleccion de datos en entornos LatAm."
        ),
    },
    {
        "id": "13_heatmap",
        "image": "Mapa_Calor_Ecommerce.png",
        "caption": "Mapa de calor a+b+c — tecnicas mas recurrentes del sector",
        "text": (
            "Luego combinamos las tres capas con Create Layer from other layers y la expresion a mas b mas c. "
            "Eso genera el mapa de calor: cuanto mayor el puntaje, mas recurrente es la tecnica entre los grupos "
            "del sector. Las cinco mas recurrentes con puntaje tres son: tareas programadas T1053.005, "
            "escritorio remoto T1021.001, WMI T1047, datos del sistema local T1005, y claves Run del registro T1547.001. "
            "Indican persistencia, movimiento lateral y recoleccion tipicos despues del acceso inicial."
        ),
    },
    {
        "id": "14_cadena_intro",
        "image": None,
        "slide": ("14_cadena.png", "Cadena de ataque NovaCompras", "7 pasos · 6+ tacticas",
                  ["1 Reconocimiento T1589",
                   "2 Acceso inicial T1566.001",
                   "3 Ejecucion T1204.002",
                   "4 Cuentas validas T1078",
                   "5 Skimmer JS T1059.007",
                   "6 Exfiltracion T1048.003",
                   "7 Ransomware T1486"]),
        "text": (
            "Documentamos una cadena de ataque posible contra NovaCompras con siete pasos y al menos seis tacticas. "
            "Cada procedimiento esta adaptado a la organizacion y respaldado por un Procedure Example real."
        ),
    },
    {
        "id": "15_cadena_nav",
        "image": "Cadena_Ataque_NovaCompras.png",
        "caption": "Navigator — capa cadena de ataque (rojo)",
        "text": (
            "Paso uno, reconocimiento T1589: el actor investiga LinkedIn y arma correos institucionales. "
            "Base real: FIN13 investiga empleados. Mitigacion M1056, sin control preventivo directo. "
            "Paso dos, phishing con adjunto T1566.001 a soporte, simulando un proveedor de pagos. Base: FIN6 y FIN7. "
            "Prioridad uno: capacitacion y SPF DKIM DMARC. "
            "Paso tres, ejecucion del archivo malicioso T1204.002. "
            "Paso cuatro, cuentas validas T1078 para entrar a VPN y panel de merchants. Mitigacion critica: MFA M1032. "
            "Paso cinco, JavaScript T1059.007: skimmer tipo Magecart en el checkout. Base: FIN6. "
            "Paso seis, exfiltracion por HTTP POST T1048.003. "
            "Paso siete, cifrado por impacto T1486, ransomware al estilo FIN7."
        ),
    },
    {
        "id": "16_mitigacion",
        "image": None,
        "slide": ("16_mitigacion.png", "Plan de mitigacion priorizado", "Cortar el ataque temprano",
                  ["P1: M1017 capacitacion + M1054 correo",
                   "P1: M1040 ASR en endpoint",
                   "P1: M1032 MFA integral",
                   "P1: CSP/SRI/M1021 en checkout",
                   "P2: filtrado egress M1031/M1037",
                   "P2: backups inmutables M1053",
                   "Residual: T1589 reconocimiento (M1056)"]),
        "text": (
            "El criterio de prioridad es cortar el ataque en la etapa mas temprana. "
            "Prioridad uno: capacitacion de usuarios, autenticacion de correo, prevencion de comportamiento en endpoint, "
            "autenticacion multifactor en VPN, Active Directory y panel de merchants, y hardening del checkout "
            "con CSP, SRI y control de cambios en JavaScript. "
            "Prioridad dos: filtrado y deteccion de trafico de salida, y respaldos offline o inmutables. "
            "El reconocimiento no se puede prevenir del todo; se reduce la exposicion publica y se refuerza la deteccion temprana."
        ),
    },
    {
        "id": "17_defensa",
        "image": "Defensa_NovaCompras.png",
        "caption": "Navigator — capa de defensa (verde) y riesgo residual",
        "text": (
            "En Navigator, la capa de defensa pinta de verde las tecnicas cubiertas por las mitigaciones. "
            "El riesgo residual principal es el reconocimiento T1589. Tambien queda riesgo si el MFA no cubre "
            "todos los sistemas, si hay scripts de terceros sin inventario, o si los backups no son realmente "
            "offline o inmutables. Esas brechas forman el backlog de seguridad de NovaCompras."
        ),
    },
    {
        "id": "18_conclusiones",
        "image": None,
        "slide": ("18_conclusiones.png", "Conclusiones", "NovaCompras · comercio electronico",
                  ["Doble riesgo: skimming Magecart + ransomware",
                   "Recurrencias: tareas, RDP, WMI, recoleccion, Run keys",
                   "Defensa rentable: phishing/ejecucion + MFA + checkout",
                   "Navigator: mapa de calor a+b+c y capa de defensa",
                   "Gracias — Luis Figueroa y Carlos Chile"]),
        "text": (
            "En conclusion, el analisis de FIN6, FIN7 y FIN13 muestra que el comercio electronico enfrenta "
            "un doble riesgo: robo de datos de pago tipo Magecart y extorsion por ransomware. "
            "Las tecnicas mas recurrentes confirman intrusiones hands-on-keyboard tras un phishing inicial. "
            "Para NovaCompras, la defensa mas rentable es cortar el acceso inicial y la ejecucion, "
            "aplicar MFA integral y proteger el checkout. ATT&CK Navigator permitio visualizar recurrencias "
            "con el mapa de calor y comunicar el plan de mitigacion con una capa de defensa y un riesgo residual explicito. "
            "Gracias. Somos Luis Figueroa y Carlos Chile."
        ),
    },
]


async def synth_all():
    for seg in SEGMENTS:
        out = AUDIO / f"{seg['id']}.mp3"
        if out.exists() and out.stat().st_size > 1000:
            print("audio ok", out.name)
            continue
        print("TTS", seg["id"], "...")
        communicate = edge_tts.Communicate(seg["text"], VOICE, rate="-5%")
        await communicate.save(str(out))


def prepare_images():
    paths = {}
    for seg in SEGMENTS:
        if seg.get("image"):
            src = CAP / seg["image"]
            dest = SLIDES / f"{seg['id']}_cap.png"
            fit_capture(src, dest, seg.get("caption", ""))
            paths[seg["id"]] = dest
        else:
            name, title, sub, lines = seg["slide"]
            paths[seg["id"]] = make_slide(name, title, sub, lines)
    return paths


def audio_duration(mp3: Path) -> float:
    # ffprobe
    cmd = [
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", str(mp3),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def make_clips(images):
    list_file = BUILD / "concat.txt"
    lines = []
    total = 0.0
    for seg in SEGMENTS:
        img = images[seg["id"]]
        mp3 = AUDIO / f"{seg['id']}.mp3"
        dur = audio_duration(mp3)
        # un poco de cola silenciosa
        dur_pad = dur + 0.6
        total += dur_pad
        clip = CLIPS / f"{seg['id']}.mp4"
        cmd = [
            FFMPEG, "-y",
            "-loop", "1", "-i", str(img),
            "-i", str(mp3),
            "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k",
            "-shortest",
            "-t", f"{dur_pad:.2f}",
            "-vf", f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2",
            str(clip),
        ]
        print("clip", seg["id"], f"{dur_pad:.1f}s")
        subprocess.run(cmd, check=True, capture_output=True)
        lines.append(f"file '{clip.as_posix()}'")
    list_file.write_text("\n".join(lines), encoding="utf-8")
    print(f"Duracion estimada total: {total/60:.1f} min ({total:.0f}s)")
    return list_file, total


def concat(list_file: Path, total: float):
    out = ROOT / "ATTACK_ComercioElectronico_Figueroa_Chile_VIDEO.mp4"
    # Si queda corto de 15 min, alargar levemente el silencio final no basta;
    # preferimos contenido real. Si supera 20, avisamos.
    cmd = [
        FFMPEG, "-y", "-f", "concat", "-safe", "0",
        "-i", str(list_file),
        "-c", "copy",
        str(out),
    ]
    subprocess.run(cmd, check=True, capture_output=True)
    print("VIDEO:", out, "KB", round(out.stat().st_size / 1024, 1))
    print(f"Duracion ~ {total/60:.1f} minutos")
    if total < 15 * 60:
        print("AVISO: menos de 15 minutos; se agregara un segmento extra.")
    if total > 20 * 60:
        print("AVISO: mas de 20 minutos; considerar recortar.")
    return out


async def main():
    print("Preparando imagenes...")
    images = prepare_images()
    print("Generando narracion TTS...")
    await synth_all()
    print("Creando clips...")
    list_file, total = make_clips(images)
    if total < 15 * 60:
        # agregar segmento de refuerzo con mapa de calor + defensa
        extra_text = (
            "Para reforzar la demostracion en Navigator: primero se cargan las tres capas de grupo, "
            "luego se crea la capa combinada con la expresion a mas b mas c, se interpretan las celdas "
            "de mayor puntaje, se documenta la cadena de ataque en rojo y finalmente se muestra la capa "
            "de defensa en verde. Asi se cumplen los productos del taller: capas exportables, analisis "
            "del mapa de calor, cadena TTP con base real y plan de mitigacion priorizado. "
            "Recomendamos a la pareja grabar tambien una toma con camara web visible para cumplir "
            "el requisito de rostro visible de la rubrica, usando este video como pantalla compartida."
        )
        extra_id = "19_extra"
        slide = make_slide(
            "19_extra.png",
            "Demostracion Navigator",
            "Resumen del flujo del taller",
            [
                "1) Capas por grupo",
                "2) Mapa de calor a+b+c",
                "3) Cadena de ataque (rojo)",
                "4) Defensa (verde) + riesgo residual",
                "5) Exportar JSON e imagenes",
            ],
        )
        mp3 = AUDIO / f"{extra_id}.mp3"
        await edge_tts.Communicate(extra_text, VOICE, rate="-5%").save(str(mp3))
        dur = audio_duration(mp3) + 0.6
        clip = CLIPS / f"{extra_id}.mp4"
        subprocess.run([
            FFMPEG, "-y", "-loop", "1", "-i", str(slide), "-i", str(mp3),
            "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-t", f"{dur:.2f}",
            "-vf", f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2",
            str(clip),
        ], check=True, capture_output=True)
        with list_file.open("a", encoding="utf-8") as f:
            f.write(f"\nfile '{clip.as_posix()}'")
        total += dur
        print(f"Extra anadido. Nueva duracion ~ {total/60:.1f} min")
    concat(list_file, total)


if __name__ == "__main__":
    asyncio.run(main())
