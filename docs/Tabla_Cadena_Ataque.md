# Tabla de cadena de ataque — NovaCompras

| # | Táctica | Técnica (ID) | Procedimiento en NovaCompras | Base real | Mitigación (ID) y prioridad |
|---|---|---|---|---|---|
| 1 | Reconocimiento | Gather Victim Identity Information (T1589) | Investiga LinkedIn/empleos y arma correos `nombre.apellido@novacompras.com` | FIN13 (G1016) — investiga empleados para ingeniería social | M1056 Pre-compromise · preparación |
| 2 | Acceso inicial | Phishing: Spearphishing Attachment (T1566.001) | Correo a soporte con `Actualizacion_Pasarela_Pago.docx` | FIN6 / FIN7 — Procedure Examples en T1566.001 | M1017 + M1054 · Prioridad 1 |
| 3 | Ejecución | User Execution: Malicious File (T1204.002) | Abren el documento y se ejecuta PowerShell | FIN6 — Procedure Examples en T1204.002 | M1017 + M1040 · Prioridad 1 |
| 4 | Persistencia / Acceso | Valid Accounts (T1078) | Entra a VPN y panel de merchants con credenciales válidas | FIN6 / FIN7 — Procedure Examples en T1078 | M1032 MFA · Prioridad 1 |
| 5 | Ejecución / Colección | JavaScript (T1059.007) | Skimmer en `checkout.js` / GTM (Magecart) | FIN6 — Procedure Examples en T1059.007 | M1021 + CSP/SRI · Prioridad 1 |
| 6 | Exfiltración | Exfiltration Over Unencrypted Non-C2 (T1048.003) | HTTP POST a dominio typosquatting de pagos | FIN6 — Procedure Examples en T1048.003 | M1031 + M1037 · Prioridad 2 |
| 7 | Impacto | Data Encrypted for Impact (T1486) | Ransomware en pedidos/inventario/backups locales | FIN7 — Procedure Examples en T1486 | M1053 · Prioridad 2 |
