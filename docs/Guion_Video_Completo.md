# Guion completo del video — NovaCompras (15–20 min)

**Integrantes:** Luis Figueroa · Carlos Chile  
**Duración objetivo:** 16–18 minutos  
**Regla:** ambos con rostro visible; mostrar ATT&CK y Navigator en el navegador (no solo diapositivas).

---

## Texto para la descripción de YouTube (capítulos)

```
00:00 Presentación y sector elegido
01:30 Conceptos de ATT&CK (incluye cambios de la v20)
04:00 Organización ficticia, grupos y software del sector
07:00 Capas por grupo y mapa de calor en Navigator
11:00 Cadena de ataque: tácticas, técnicas y procedimientos
14:00 Plan de mitigación y capa de defensa
17:00 Conclusiones
```

---

## Reparto

| Bloque | Quién habla (sugerido) | Qué mostrar en pantalla |
|---|---|---|
| Presentación + conceptos | Luis | attack.mitre.org + matriz |
| Organización + grupos/software | Carlos | páginas G0037, G0046, G1016, S0503, S0517 |
| Capas + mapa de calor | Luis | Navigator con JSON |
| Cadena TTP | Carlos | Capa roja + tabla |
| Mitigación + conclusiones | Ambos (Luis cierra) | Capa verde |

---

## 00:00 — Presentación (≈90 s) — Luis

> Hola, somos Luis Figueroa y Carlos Chile. Este video corresponde al taller de MITRE ATT&CK de Hacking Ético.  
> Elegimos el sector **comercio electrónico** y creamos la organización ficticia **NovaCompras**, una tienda online multicanal de electrónica y electrodomésticos.  
> El objetivo del taller es documentar cómo un atacante comprometería NovaCompras usando Tácticas, Técnicas y Procedimientos de ATT&CK, y proponer mitigaciones priorizadas.  
> Trabajamos con la versión **ATT&CK v20** y con ATT&CK Navigator en el navegador.

*(Carlos saluda a cámara 5–10 s)*

---

## 01:30 — Conceptos (≈2.5 min) — Luis

> ATT&CK se entiende como el mapa del recorrido de un atacante.  
> **Táctica:** el *para qué* — por ejemplo Acceso inicial.  
> **Técnica:** el *cómo* — por ejemplo T1566.001 Spearphishing Attachment.  
> **Procedimiento:** cómo lo hizo un actor real, en Procedure Examples.  
> **Mitigación:** el control M####, por ejemplo M1032 MFA.  
> **Grupo** G#### y **Software** S####.  
>  
> Importante sobre la **v20**: a partir de la v19, Defense Evasion se dividió en **Stealth (TA0005)** y **Defense Impairment (TA0112)**. Por eso hoy hay **15 tácticas**, no 14. En Navigator se ven ambas columnas.

*(Mostrar la matriz con Stealth y Defense Impairment)*

---

## 04:00 — NovaCompras, grupos y software (≈3 min) — Carlos

> NovaCompras tiene web, app, checkout propio, panel de merchants, pasarela tokenizada, ERP/bodegas, AD/VPN y CRM. Lo más valioso: PII, datos de pago en tránsito, credenciales admin y la disponibilidad de la tienda.  
>  
> Investigamos tres grupos:  
> 1. **FIN6 / G0037** (Magecart Group 6): skimming JavaScript en e-commerce.  
> 2. **FIN7 / G0046**: retail y luego ransomware.  
> 3. **FIN13 / G1016** (Elephant Beetle): retail y finanzas en LatAm.  
>  
> Software: **FrameworkPOS S0503** (FIN6) y **Pillowmint S0517** (FIN7).  
> Cada uno está justificado en su página de attack.mitre.org.

*(Abrir las 3 páginas de grupos y las 2 de software)*

---

## 07:00 — Capas y mapa de calor (≈4 min) — Luis

> En Navigator cargamos una capa por grupo, puntaje 1 y color distinto: azul FIN6, morado FIN7, teal FIN13.  
> Luego **Create Layer from other layers** con expresión **a+b+c**. Eso es el mapa de calor: cuanto más alto el puntaje, más recurrente en el sector.  
>  
> Las cinco más recurrentes (puntaje 3):  
> 1. T1053.005 Scheduled Task  
> 2. T1021.001 RDP  
> 3. T1047 WMI  
> 4. T1005 Data from Local System  
> 5. T1547.001 Registry Run Keys  
>  
> Significan persistencia, movimiento lateral y recolección típicos después del acceso inicial.

*(Cargar JSON en vivo; crear a+b+c; señalar celdas calientes)*

---

## 11:00 — Cadena de ataque (≈3 min) — Carlos

> Contra NovaCompras armamos 7 pasos:  
> 1. **T1589** reconocimiento de identidades  
> 2. **T1566.001** phishing con adjunto a soporte  
> 3. **T1204.002** ejecución del documento  
> 4. **T1078** cuentas válidas (VPN/panel)  
> 5. **T1059.007** skimmer JavaScript en checkout (Magecart / FIN6)  
> 6. **T1048.003** exfiltración por HTTP POST  
> 7. **T1486** ransomware (impacto, FIN7)  
>  
> Cada procedimiento está adaptado a NovaCompras y respaldado por Procedure Examples reales.

*(Mostrar capa roja y comentar 2–3 celdas)*

---

## 14:00 — Mitigación y defensa (≈3 min) — Luis (+ Carlos refuerza)

> Priorizamos lo que corta el ataque temprano:  
> - Capacitación y autenticación de correo (M1017, M1054)  
> - ASR / prevención de comportamiento (M1040)  
> - MFA (M1032)  
> - Hardening del checkout (CSP, SRI, M1021)  
> Luego filtrado de egress y backups inmutables (M1053).  
>  
> En la capa verde se ven las técnicas cubiertas.  
> **Riesgo residual:** el reconocimiento T1589 (M1056) no se puede prevenir del todo; también scripts de terceros y MFA incompleto.

*(Mostrar capa verde)*

---

## 17:00 — Conclusiones (≈1–2 min) — Ambos

> **Carlos:** El comercio electrónico enfrenta skimming y ransomware; FIN6, FIN7 y FIN13 lo demuestran.  
> **Luis:** Navigator nos ayudó a ver recurrencias y a priorizar defensas. Lo más rentable para NovaCompras es bloquear phishing/ejecución, MFA total y proteger el checkout.  
> Gracias.

---

## Checklist de grabación

- [ ] Cámara de ambos (rostro visible)
- [ ] Micrófono estable
- [ ] Pestañas listas: ATT&CK grupos/software + Navigator con JSON
- [ ] Duración entre 15 y 20 minutos
- [ ] Capítulos pegados en la descripción de YouTube
- [ ] Video **no oculto**
- [ ] Enlace pegado en la portada del PDF
