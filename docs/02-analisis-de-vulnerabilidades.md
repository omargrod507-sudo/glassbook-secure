# Análisis preventivo de riesgos
OWASP Top 10:2025 (revisar versión oficial antes de entregar). No son vulnerabilidades confirmadas: escenarios previos a controles.
| Categoría | Aplicación / control |
|---|---|
| A01 Broken Access Control | IDOR; rol y propietario en servidor |
| A02 Security Misconfiguration | Debug desactivado, cabeceras, secretos externos |
| A03 Software Supply Chain Failures | Dependabot, pip-audit, Trivy, revisión de dependencias |
| A04 Cryptographic Failures | Argon2id, HTTPS, cookies Secure |
| A05 Injection | SQL parametrizado, escape Jinja |
| A06 Insecure Design | STRIDE y pruebas negativas |
| A07 Authentication Failures | Límite de intentos, sesiones revocables |
| A08 Software or Data Integrity Failures | Pipeline, imagen por digest, aprobación |
| A09 Security Logging and Alerting Failures | Eventos y monitoreo; alertas SMTP pendientes de configurar |
| A10 Mishandling of Exceptional Conditions | Validación y errores genéricos |

## Riesgos hipotéticos (CVSS 3.1)
| Riesgo | CWE | Vector | Puntaje | Prioridad |
|---|---|---|---|---|
| SQLi con acceso total hipotético | 89 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H | 9.8 | 1 |
| Credenciales sin protección con impacto total hipotético | 256 | CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H | 9.8 | 1 |
| IDOR lectura/modificación | 639 | CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:N | 8.1 | 2 |
| CSRF cancelación | 352 | CVSS:3.1/AV:N/AC:L/PR:N/UI:R/S:U/C:N/I:H/A:N | 6.5 | 3 |
| Fuerza bruta con acceso a reservas | 307 | CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N | 7.4 | 2 |
Primero proteger credenciales e impedir inyección; luego autorización y abuso de autenticación; después CSRF. Los vectores dependen del impacto supuesto y deben contrastarse con el sistema real.

## Hallazgo real de analisis de dependencias (SCA)

- Fecha: 22/12/2026.
- Herramienta: pip-audit.
- Dependencia vulnerable: Flask 3.1.2.
- Identificador: PYSEC-2026-2151.
- Remediacion: actualizacion a Flask 3.1.3.
- Resultado posterior: No known vulnerabilities found.
- Pruebas de regresion: 6 de 6 superadas.
- Evidencias: docs/evidencias/06-vulnerabilidad-antes.png y docs/evidencias/07-vulnerabilidad-corregida.png.

