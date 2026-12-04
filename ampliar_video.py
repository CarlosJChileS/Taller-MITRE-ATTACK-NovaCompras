# -*- coding: utf-8 -*-
"""Amplia el video hasta 15-20 minutos con segmentos adicionales."""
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
VOICE = "es-MX-DaliaNeural"
W, H = 1920, 1080
FONT_B = Path(r"C:\Windows\Fonts\arialbd.ttf")
FONT_R = Path(r"C:\Windows\Fonts\arial.ttf")


def slide(name, title, subtitle, lines):
    img = Image.new("RGB", (W, H), (12, 24, 48))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 12], fill=(0, 180, 216))
    d.rectangle([0, H - 12, W, H], fill=(0, 180, 216))
    ft = ImageFont.truetype(str(FONT_B), 58)
    fs = ImageFont.truetype(str(FONT_B), 36)
    fb = ImageFont.truetype(str(FONT_R), 32)
    d.text((80, 70), title, font=ft, fill=(255, 255, 255))
    y = 160
    d.text((80, y), subtitle, font=fs, fill=(0, 200, 230))
    y += 70
    for line in lines:
        for wline in textwrap.wrap(line, 72):
            d.text((80, y), wline, font=fb, fill=(230, 235, 245))
            y += 44
        y += 10
    out = SLIDES / name
    img.save(out)
    return out


def fit(src, dest, caption):
    bg = Image.new("RGB", (W, H), (10, 16, 28))
    im = Image.open(src).convert("RGB")
    ratio = min((W - 40) / im.width, (H - 100) / im.height)
    im = im.resize((int(im.width * ratio), int(im.height * ratio)), Image.Resampling.LANCZOS)
    bg.paste(im, ((W - im.width) // 2, 40))
    d = ImageDraw.Draw(bg)
    d.rectangle([0, H - 70, W, H], fill=(0, 0, 0))
    d.text((40, H - 55), caption, font=ImageFont.truetype(str(FONT_B), 28), fill=(0, 210, 230))
    bg.save(dest)
    return dest


EXTRA = [
    {
        "id": "20_navigator_como",
        "kind": "slide",
        "slide": ("20_nav.png", "Como usamos Navigator", "Flujo del ejercicio",
                  ["Open Existing Layer con JSON propios",
                   "Una capa por grupo: puntaje 1 y color",
                   "Create Layer from other layers",
                   "Expresion de puntaje: a + b + c",
                   "Exportar JSON e imagen para el PDF"]),
        "text": (
            "Explicamos el flujo practico en Navigator. Primero abrimos ATT&CK Navigator en el navegador. "
            "Luego usamos Open Existing Layer para cargar cada JSON generado para FIN6, FIN7 y FIN13. "
            "Cada capa tiene puntaje uno y un color distintivo. Despues seleccionamos Create Layer from other layers, "
            "elegimos el dominio Enterprise version veinte, y escribimos la expresion a mas b mas c. "
            "Eso produce el mapa de calor del sector. Finalmente cargamos la cadena de ataque en rojo y la "
            "capa de defensa en verde, y exportamos JSON e imagenes para la entrega."
        ),
    },
    {
        "id": "21_pasos_detalle_1",
        "kind": "slide",
        "slide": ("21_p1.png", "Detalle de la cadena (1/2)", "Reconocimiento a cuentas validas",
                  ["T1589: OSINT de empleados y correos",
                   "T1566.001: adjunto falso de pasarela",
                   "T1204.002: la victima ejecuta el documento",
                   "T1078: VPN y panel de merchants",
                   "Mitigaciones P1: M1017, M1054, M1040, M1032"]),
        "text": (
            "Detallamos la primera mitad de la cadena. En reconocimiento, el actor no necesita vulnerar sistemas: "
            "recolecta nombres en LinkedIn y deduce correos institucionales de NovaCompras. Por eso M1056 indica "
            "que no hay control preventivo directo. En acceso inicial, un correo que suplanta a un proveedor de pagos "
            "llega a soporte con un documento malicioso. FIN6 y FIN7 tienen Procedure Examples de spearphishing con adjuntos. "
            "Si el usuario habilita contenido, se cumple T1204.002. Luego, con credenciales validas, el atacante "
            "parece un administrador legitimo en VPN y en el panel. Por eso el MFA es prioridad uno: corta varias "
            "ramas del ataque a la vez."
        ),
    },
    {
        "id": "22_pasos_detalle_2",
        "kind": "cap",
        "src": "Cadena_Ataque_NovaCompras.png",
        "caption": "Detalle cadena: skimming, exfiltracion e impacto",
        "text": (
            "En la segunda mitad, el impacto de negocio aparece. Con acceso al entorno web, el actor modifica "
            "checkout.js o un contenedor de etiquetas e inserta un skimmer JavaScript. FIN6, como Magecart Group 6, "
            "ya lo ha hecho en tiendas reales, documentado en T1059.007. Los datos salen por HTTP POST a un dominio "
            "parecido al legitimo, tecnica T1048.003. Despues, para maximizar la ganancia, puede desplegar ransomware "
            "T1486 sobre servidores de pedidos e inventario, patron observado en FIN7. NovaCompras perderia confianza "
            "PCI, datos de clientes y operacion diaria. Por eso el checkout endurecido y los backups inmutables "
            "son controles de alta prioridad despues de cortar el acceso inicial."
        ),
    },
    {
        "id": "23_top5",
        "kind": "cap",
        "src": "Mapa_Calor_Ecommerce.png",
        "caption": "Interpretacion del mapa de calor del sector",
        "text": (
            "Volvemos al mapa de calor. Las celdas con puntaje tres son senales de prioridad para monitoreo. "
            "Las tareas programadas permiten persistencia silenciosa de loaders. El RDP es el puente tipico "
            "hacia servidores internos; debe estar detras de saltos y MFA. WMI permite ejecucion remota sin "
            "herramientas raras, por lo que la deteccion comportamental es clave. Data from Local System recuerda "
            "que, una vez dentro, buscara configuraciones del checkout y exportaciones. Las Run keys del Registro "
            "aseguran reinicio del malware. Estas cinco tecnicas no son el unico riesgo, pero si el nucleo "
            "recurrente del sector retail y e-commerce segun FIN6, FIN7 y FIN13."
        ),
    },
    {
        "id": "24_riesgo",
        "kind": "slide",
        "slide": ("24_riesgo.png", "Riesgo residual de NovaCompras", "Lo que queda en rojo",
                  ["T1589: OSINT inevitable en cierta medida",
                   "MFA parcial en panel o consolas cloud",
                   "Scripts de terceros (GTM/analytics) sin inventario",
                   "Backups accesibles desde la red comprometida",
                   "Accion: backlog priorizado de hardening"]),
        "text": (
            "El riesgo residual debe explicarse con honestidad. Aunque pintemos de verde varias tecnicas, "
            "el reconocimiento publico no desaparece. Si el MFA no cubre el panel de merchants o las consolas "
            "en la nube, T1078 sigue siendo viable. Si marketing inserta scripts de terceros sin revision, "
            "el skimming puede volver por la cadena de suministro del frontend. Si los backups estan montados "
            "en la misma red, el ransomware los cifrara tambien. Por eso el plan de mitigacion no termina "
            "en el PDF: se convierte en un backlog medible para el equipo de seguridad de NovaCompras."
        ),
    },
    {
        "id": "25_cierre",
        "kind": "slide",
        "slide": ("25_cierre.png", "Cierre del taller", "Luis Figueroa · Carlos Chile",
                  ["Sector: comercio electronico",
                   "Org: NovaCompras",
                   "Grupos: FIN6, FIN7, FIN13",
                   "Software: FrameworkPOS, Pillowmint",
                   "6 capas Navigator + PDF + video",
                   "ATT&CK v20 · 15 tacticas"]),
        "text": (
            "Cerramos el taller. Elegimos comercio electronico, perfilamos NovaCompras, investigamos FIN6, FIN7 y FIN13, "
            "y el software FrameworkPOS y Pillowmint. Construimos capas por grupo, un mapa de calor con a mas b mas c, "
            "una cadena de al menos seis tacticas respaldada por Procedure Examples, y un plan de mitigacion priorizado "
            "con capa de defensa y riesgo residual. Usamos ATT&CK version veinte, incluyendo Stealth y Defense Impairment. "
            "Este video muestra el trabajo en ATT&CK y Navigator. Para la rubrica del aula, la pareja debe publicarlo "
            "en YouTube no oculto y, si el docente exige rostro visible, grabar una toma adicional con camara "
            "mientras se reproduce o se navega en vivo. Gracias por su atencion."
        ),
    },
]


async def main():
    list_file = BUILD / "concat.txt"
    existing = list_file.read_text(encoding="utf-8").strip().splitlines()
    # medir duracion actual
    total = 0.0
    for line in existing:
        path = Path(line.replace("file '", "").replace("'", ""))
        # approx via ffprobe on clip
        r = subprocess.run([
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(path),
        ], capture_output=True, text=True, check=True)
        total += float(r.stdout.strip())
    print(f"Duracion actual: {total/60:.1f} min")

    new_lines = []
    for seg in EXTRA:
        if seg["kind"] == "slide":
            name, title, sub, lines = seg["slide"]
            img = slide(name, title, sub, lines)
        else:
            img = fit(CAP / seg["src"], SLIDES / f"{seg['id']}_cap.png", seg["caption"])
        mp3 = AUDIO / f"{seg['id']}.mp3"
        print("TTS", seg["id"])
        await edge_tts.Communicate(seg["text"], VOICE, rate="-5%").save(str(mp3))
        r = subprocess.run([
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(mp3),
        ], capture_output=True, text=True, check=True)
        dur = float(r.stdout.strip()) + 0.5
        clip = CLIPS / f"{seg['id']}.mp4"
        subprocess.run([
            "ffmpeg", "-y", "-loop", "1", "-i", str(img), "-i", str(mp3),
            "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-t", f"{dur:.2f}",
            "-vf", f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2",
            str(clip),
        ], check=True, capture_output=True)
        new_lines.append(f"file '{clip.as_posix()}'")
        total += dur
        print(f"  +{dur:.1f}s -> total {total/60:.1f} min")

    list_file.write_text("\n".join(existing + new_lines), encoding="utf-8")
    out = ROOT / "ATTACK_ComercioElectronico_Figueroa_Chile_VIDEO.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file),
        "-c", "copy", str(out),
    ], check=True, capture_output=True)
    print("VIDEO final:", out)
    print(f"Duracion total ~ {total/60:.1f} minutos ({total:.0f}s)")
    if 15 * 60 <= total <= 20 * 60:
        print("OK: dentro del rango 15-20 min")
    elif total < 15 * 60:
        print("AUN CORTO")
    else:
        print("LARGO: considerar recorte")


if __name__ == "__main__":
    asyncio.run(main())
