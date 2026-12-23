# Controles de seguridad implementados

Proyecto: GlassBook Secure
Responsable: Omar Gustavo Rodriguez Garcia
Fecha: 22/12/2026
Commit de referencia: eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7

## Controles y trazabilidad

| Control | Implementacion | Evidencia permanente |
|---|---|---|
| Argon2id | Hash seguro de contrasenas | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L34-L37) |
| Verificacion de contrasenas | Validacion mediante Argon2 | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L90-L93) |
| Cookies seguras | HttpOnly, Secure y SameSite | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L13-L15) |
| CSRF | Token de sesion y comparacion segura | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L50-L59) |
| Rate limiting | Maximo de cinco intentos por ventana de 60 segundos | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L81-L89) |
| SQL parametrizado | Separacion de consultas y datos | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L83-L87) |
| Control de roles | Separacion entre administrador y cliente | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L106-L112) |
| Autorizacion por objeto | Validacion del propietario de la reserva | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L125-L132) |
| Sesiones revocables | Tokens registrados en servidor | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L94-L99) |
| Expiracion de sesiones | Duracion de 900 segundos | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L42-L49) |
| Cierre de sesion | Eliminacion del token en base de datos | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L101-L104) |
| Cabeceras de seguridad | CSP, HSTS y protecciones adicionales | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L61-L69) |
| Secretos externos | Variables de entorno | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L11-L16) |
| Validacion de entradas | Servicios permitidos y fechas validas | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L114-L123) |
| Errores genericos | Respuestas sin detalles internos | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L134-L139) |
| Registro de seguridad | Eventos sin contrasenas ni tokens | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L39-L40) |
| Health check | Comprobacion de aplicacion y base de datos | [Codigo](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L71-L74) |

## Validacion

Se ejecutaron seis pruebas automatizadas:

- test_health
- test_login_logout
- test_csrf
- test_rate_limit
- test_object_access
- test_injection

Resultado: 6 pruebas superadas.

Cobertura reportada por SonarQube Cloud: 99.2%.

Tambien se realizaron pruebas funcionales en Render,
incluyendo autenticacion, creacion de reservas, separacion
entre clientes, cancelacion administrativa y bloqueo temporal
por intentos repetidos de autenticacion.

## Riesgos residuales

- Ausencia de autenticacion multifactor.
- Limitacion de intentos basada en direccion IP.
- Almacenamiento SQLite efimero.
- Registro de eventos sin atribucion detallada.
- Proteccion CSRF implementada directamente en la aplicacion.

## Conclusion

Los controles implementados fueron sometidos a pruebas
automatizadas y validaciones funcionales en el entorno publico.
Los enlaces anteriores permiten auditar el codigo exacto
correspondiente a la version de referencia.
