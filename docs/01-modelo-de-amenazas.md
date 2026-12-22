# GlassBook Secure — modelo de amenazas
Sistema académico de reservas ficticias de estudio. Cliente crea, consulta y cancela sus reservas; administrador consulta y cancela todas. No procesa pagos ni datos reales.

## Activos
| Activo | Criticidad |
|---|---|
| Hashes de contraseña y sesiones | Alta |
| Clave de firma y tokens CI/CD | Crítica |
| Reservas y propiedad | Alta |
| Código, imagen y pipeline | Alta |
| Logs y disponibilidad | Media |

![DFD](dfd.png)

## STRIDE
| ID | Categoría | Amenaza | Mitigación |
|---|---|---|---|
| S1 | Spoofing | Fuerza bruta | Argon2id, límite de intentos |
| S2 | Spoofing | Robo de sesión | HTTPS, cookies seguras, expiración |
| T1 | Tampering | SQL injection | Parámetros SQLite |
| T2 | Tampering | CSRF | Token por sesión |
| R1 | Repudiation | Negar acceso fallido | Eventos de seguridad |
| R2 | Repudiation | Negar cancelación | Registro de eventos; atribución detallada pendiente |
| I1 | Information disclosure | IDOR | Filtro de propietario |
| I2 | Information disclosure | Secreto en Git | Variables de entorno y Gitleaks |
| D1 | Denial of service | Intentos masivos | Rate limit; protección volumétrica pendiente |
| D2 | Denial of service | Solicitud grande | Límite de cuerpo |
| E1 | Elevation of privilege | Cliente accede a todas las reservas | Rol verificado en servidor |
| E2 | Elevation of privilege | Contenedor comprometido | Usuario no root, Trivy |
