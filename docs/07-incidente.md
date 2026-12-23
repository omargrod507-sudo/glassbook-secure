# Informe de incidente simulado — GlassBook Secure

## 1. Identificación

- Fecha: 22 de diciembre de 2026.
- Entorno: producción, Render.
- Aplicación: GlassBook Secure.
- Responsable: Omar Gustavo Rodríguez García.
- Tipo de incidente: intentos repetidos de autenticación.
- Alcance: prueba autorizada sobre una aplicación propia.
- Datos utilizados: cuentas ficticias de demostración.

## 2. Descripción

Se realizó una simulación controlada de fuerza bruta mediante
intentos repetidos de autenticación con credenciales incorrectas.

La aplicación detectó los intentos y aplicó un bloqueo temporal
mediante el mecanismo de rate limiting.

## 3. Cronología

Las horas corresponden a las mostradas en los registros de Render.

| Hora | Evento | Resultado |
|---|---|---|
| 21:51:23 | login_failed | Autenticación rechazada |
| 21:51:31 | login_failed | Autenticación rechazada |
| 21:51:35 | login_failed | Autenticación rechazada |
| 21:51:40 | login_failed | Autenticación rechazada |
| 21:51:44 | login_failed | Autenticación rechazada |
| 21:51:48 | login_failed | Autenticación rechazada |
| 21:51:51 | login_rate_limited | Bloqueo temporal |
| Posteriormente | Acceso legítimo | Recuperación confirmada |

Transcurrieron 28 segundos entre el primer fallo de esta
secuencia y el registro del bloqueo.

## 4. Detección y contención

Los eventos login_failed y login_rate_limited quedaron
registrados en los logs de producción.

La aplicación mostró el mensaje:
"Demasiados intentos. Espere un minuto."

El control limitó los intentos de autenticación sin necesidad
de intervención manual.

Los registros observados no contienen contraseñas ni tokens.

## 5. Recuperación

Después del periodo de bloqueo se inició sesión correctamente
con la cuenta administrativa de demostración.

No se observó acceso no autorizado durante la prueba.

## 6. Monitoreo y alertas

El workflow Monitoreo verifica periódicamente:

- Disponibilidad del endpoint /health.
- Conexión mediante HTTPS.
- Respuesta JSON de salud.
- Cabecera Strict-Transport-Security.
- Cabecera Content-Security-Policy.

Se ejecutó una prueba independiente de fallo controlado
del monitoreo.

- Ejecución 7: funcionamiento normal.
- Ejecución 8: fallo controlado.
- Recepción de notificación automática de GitHub.
- Recepción de alerta SMTP personalizada.
- Ejecución 9: recuperación exitosa.

La alerta SMTP se activa por fallos del workflow de monitoreo,
no directamente por eventos de fuerza bruta.

## 7. Evidencias

- [Bloqueo de autenticación](evidencias/incidente-fuerza-bruta.png)
- [Registros de seguridad](evidencias/incidente-logs.png)
- [Recuperación del acceso](evidencias/incidente-recuperacion.png)
- [Fallo controlado](evidencias/monitoreo-fallo-controlado.png)
- [Alerta SMTP](evidencias/alerta-smtp.png)
- [Monitoreo restaurado](evidencias/monitoreo-restaurado.png)

Workflow:
https://github.com/omargrod507-sudo/glassbook-secure/actions/workflows/monitoreo.yml

Aplicación:
https://glassbook-secure.onrender.com

## 8. Lecciones aprendidas y mejoras

- Centralizar los registros de seguridad.
- Implementar alertas específicas para intentos de autenticación.
- Incorporar limitación distribuida mediante Redis.
- Implementar autenticación multifactor para administradores.
- Utilizar almacenamiento persistente en producción.
- Definir procedimientos de respuesta y escalamiento.

## 9. Conclusión

La simulación permitió verificar la detección, contención y
recuperación ante intentos repetidos de autenticación.

Las pruebas independientes de monitoreo también confirmaron
la recepción de alertas y la recuperación del servicio
monitoreado tras restaurar su configuración.

Los resultados demuestran el funcionamiento de los controles
evaluados dentro del alcance académico establecido.
