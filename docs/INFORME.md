# Proyecto integrador — GlassBook Secure

Universidad Tecnológica de Panamá
Maestría en Ciberseguridad
Asignatura: Aplicaciones Seguras
Docente: Juan Antonio Zamora Arosemena
Estudiante: Omar Gustavo Rodríguez García
Fecha: 23 de diciembre de 2026

## 1. Resumen ejecutivo

GlassBook Secure es una aplicación web académica orientada
a la gestión de reservas de servicios de grabación musical.

El proyecto aplica un ciclo de desarrollo seguro que integra
modelado de amenazas, análisis de vulnerabilidades, controles
de seguridad, pruebas automatizadas, integración continua,
despliegue en la nube y monitoreo.

La aplicación utiliza exclusivamente datos ficticios.

## 2. Objetivos

- Desarrollar una aplicación web con autenticación segura.
- Implementar roles de cliente y administrador.
- Proteger la confidencialidad e integridad de las reservas.
- Integrar controles automatizados de seguridad.
- Desplegar la aplicación mediante un pipeline seguro.
- Validar mecanismos de detección y respuesta a incidentes.

## 3. Arquitectura tecnológica

| Componente | Tecnología |
|---|---|
| Lenguaje | Python 3.12 |
| Backend | Flask |
| Frontend | HTML, CSS y Jinja |
| Base de datos | SQLite |
| Servidor | Gunicorn |
| Contenedor | Docker con Alpine Linux |
| Control de versiones | Git y GitHub |
| Integración continua | GitHub Actions |
| Registro de imágenes | GHCR |
| Nube | Render |
| SAST | SonarQube Cloud |
| SCA | pip-audit |
| Detección de secretos | Gitleaks |
| Escaneo de contenedores | Trivy |
| Pruebas | pytest y pytest-cov |
| Alertas | SMTP |

## 4. Desarrollo seguro

Se utilizó STRIDE para identificar amenazas y OWASP Top 10
como referencia para analizar riesgos de aplicaciones web.

Los controles implementados incluyen:

- Hash de contraseñas mediante Argon2id.
- Cookies Secure, HttpOnly y SameSite.
- Sesiones revocables con expiración.
- Protección CSRF.
- Consultas SQL parametrizadas.
- Autorización basada en roles y propiedad de objetos.
- Validación de entradas.
- Limitación de intentos de autenticación.
- Cabeceras HTTP de seguridad.
- Gestión externa de secretos.
- Registro de eventos de seguridad.
- Respuestas de error genéricas.

## 5. Resultados obtenidos

| Indicador | Resultado observado |
|---|---|
| Pruebas automatizadas | 6 de 6 superadas |
| Cobertura de código | 99.2% |
| Quality Gate | Passed |
| Hallazgos abiertos en SonarQube | 0 |
| Duplicación de código | 0.0% |
| Auditoría de dependencias | Sin vulnerabilidades conocidas |
| Detección de secretos | Control superado |
| Trivy HIGH y CRITICAL | Control superado |
| SBOM CycloneDX | Generado |
| Pipeline CI/CD número 27 | Exitoso |
| Despliegue mediante API | Verificado |
| Aplicación pública HTTPS | Operativa |
| Monitoreo automatizado | Verificado |
| Alertas SMTP | Recibidas correctamente |
| Simulación de fuerza bruta | Bloqueo confirmado |
| Recuperación del acceso | Confirmada |

Estos resultados corresponden a las pruebas realizadas
durante el proyecto y no garantizan ausencia absoluta
de vulnerabilidades.

## 6. Integración y despliegue continuo

El pipeline ejecuta pruebas automatizadas, auditoría de
dependencias, detección de secretos, análisis SAST,
construcción del contenedor, escaneo Trivy y generación
del SBOM.

La publicación depende de la ejecución satisfactoria
de los controles.

Se utiliza el entorno production con aprobación manual.

La imagen se publica en GHCR y se despliega en Render
mediante su API utilizando una referencia por digest.

## 7. Monitoreo y respuesta a incidentes

El monitoreo verifica cada 30 minutos la disponibilidad
del servicio, HTTPS, el endpoint de salud y las cabeceras
HSTS y CSP.

Se realizó una prueba controlada de fallo del monitoreo
y se confirmó la recepción de una alerta SMTP.

También se realizó una simulación autorizada de intentos
repetidos de autenticación contra la aplicación propia.

El sistema registró los intentos, aplicó un bloqueo
temporal y permitió recuperar posteriormente el acceso.

La alerta SMTP de disponibilidad es independiente de
los eventos de autenticación.

## 8. Riesgos residuales

| Riesgo | Mejora propuesta |
|---|---|
| SQLite en almacenamiento efímero | PostgreSQL y almacenamiento persistente |
| Ausencia de MFA | Autenticación multifactor |
| Limitación basada en IP | Rate limiting distribuido |
| Registros sin atribución detallada | Auditoría centralizada |
| Suspensión por inactividad | Infraestructura de producción dedicada |
| CSRF personalizado | Evaluación continua y librería especializada |
| Revisión individual | Revisión independiente de código |

El sistema constituye un prototipo académico y requiere
mejoras antes de utilizarse comercialmente con datos reales.

## 9. Uso de inteligencia artificial

Se utilizó ChatGPT como herramienta de apoyo para generar
borradores de código, documentación, configuraciones,
interpretación de errores y propuestas de remediación.

El estudiante ejecutó las pruebas, configuró los servicios,
gestionó el repositorio, verificó los resultados y recopiló
las evidencias.

Las propuestas generadas mediante IA fueron sometidas a
pruebas y correcciones durante el desarrollo.

El uso de IA se documenta adicionalmente en USO_DE_IA.md.

## 10. Contribuciones

| Responsable | Actividad |
|---|---|
| Omar Gustavo Rodríguez García | Gestión del proyecto y repositorio |
| Omar Gustavo Rodríguez García | Configuración de GitHub y SonarQube |
| Omar Gustavo Rodríguez García | Configuración de Render y GHCR |
| Omar Gustavo Rodríguez García | Ejecución de pruebas y validaciones |
| Omar Gustavo Rodríguez García | Recopilación de evidencias |
| Omar Gustavo Rodríguez García | Documentación y sustentación |

El proyecto se desarrolló individualmente con apoyo de IA.

La aprobación manual de producción fue realizada por el
responsable del proyecto. La revisión independiente de
Pull Requests permanece como una limitación académica
pendiente de aclaración con el docente.

## 11. Documentación complementaria

- [Modelo de amenazas](01-modelo-de-amenazas.md)
- [Análisis de vulnerabilidades](02-analisis-de-vulnerabilidades.md)
- [Controles de seguridad](03-controles.md)
- [Análisis SAST](04-sast.md)
- [Pipeline CI/CD](../.github/workflows/ci.yml)
- [Despliegue en la nube](06-nube.md)
- [Informe de incidente](07-incidente.md)
- [Evidencias](evidencias/)
- [Uso de inteligencia artificial](../USO_DE_IA.md)

## 12. Enlaces

Repositorio público:
https://github.com/omargrod507-sudo/glassbook-secure

Aplicación:
https://glassbook-secure.onrender.com

Endpoint de salud:
https://glassbook-secure.onrender.com/health

GitHub Actions:
https://github.com/omargrod507-sudo/glassbook-secure/actions

## 13. Conclusiones

GlassBook Secure permitió aplicar principios de desarrollo
seguro durante las diferentes etapas del ciclo de vida
de una aplicación web.

La integración de controles automatizados permitió
identificar y corregir problemas de dependencias,
configuración y seguridad del contenedor.

El despliegue automatizado, el monitoreo y la simulación
de incidentes permitieron verificar el funcionamiento
de los mecanismos de seguridad implementados.

El proyecto demuestra la aplicación práctica de conceptos
de DevSecOps dentro de un entorno académico, reconociendo
los riesgos residuales y las oportunidades de mejora.
