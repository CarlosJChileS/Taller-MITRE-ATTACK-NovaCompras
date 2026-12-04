# Taller MITRE ATT&CK — Comercio electrónico (NovaCompras)

**Integrantes:** Luis Figueroa · Carlos Chile  
**Sector:** Comercio electrónico  
**Organización ficticia:** NovaCompras  
**ATT&CK:** Enterprise v20 (15 tácticas)

## Entregables principales

| Archivo | Descripción |
|---|---|
| [ATTACK_ComercioElectronico_Figueroa_Chile.pdf](./ATTACK_ComercioElectronico_Figueroa_Chile.pdf) | Documento APA 7 con capturas |
| [ATTACK_ComercioElectronico_Figueroa_Chile.zip](./ATTACK_ComercioElectronico_Figueroa_Chile.zip) | Capas Navigator JSON + capturas |
| [ATTACK_ComercioElectronico_Figueroa_Chile_VIDEO.mp4](./ATTACK_ComercioElectronico_Figueroa_Chile_VIDEO.mp4) | Video profesional con diapositivas (~15–16 min) |

## Estructura del proyecto

```
├── capas/          # 6 capas Navigator (JSON)
├── capturas/       # Evidencias (Navigator + páginas ATT&CK para el PDF)
├── docs/           # Guion, checklist, tabla de cadena, LEEME
├── video_slides/   # Diapositivas generadas para el video
├── *.pdf / *.zip / *_VIDEO.mp4
└── scripts Python de generación y verificación
```

## Contenido académico

- **Grupos:** FIN6 (G0037), FIN7 (G0046), FIN13 (G1016)
- **Software:** FrameworkPOS (S0503), Pillowmint (S0517)
- **Capas Navigator:** 3 grupos + mapa de calor `a+b+c` + cadena de ataque + defensa
- **Cadena:** T1589 → T1566.001 → T1204.002 → T1078 → T1059.007 → T1048.003 → T1486

## Video

El MP4 usa **diapositivas diseñadas** (portada, conceptos, grupos, cadena, mitigación, etc.).  
Las capturas de `attack.mitre.org` y Navigator van como **evidencia en el PDF/ZIP**, no como pantallas crudas del video.

Repo: https://github.com/CarlosJChileS/Taller-MITRE-ATTACK-NovaCompras
