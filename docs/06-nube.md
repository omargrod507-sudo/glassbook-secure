# Despliegue seguro en la nube — GlassBook Secure

## 1. Infraestructura

- Proveedor: Render.
- Tipo de servicio: Web Service basado en imagen Docker.
- Registro de contenedores: GitHub Container Registry (GHCR).
- Entorno: production.
- Aplicacion: Flask y SQLite.
- Fecha de validacion: 22 de diciembre de 2026.

## 2. Despliegue automatizado

El pipeline de GitHub Actions ejecuta los controles de seguridad
antes de permitir la publicacion y el despliegue.

La ejecucion numero 27 del workflow Seguridad CI CD finalizo
exitosamente, incluyendo los trabajos controles y publicar.

Se registro una aprobacion manual del entorno production.

La imagen fue publicada en GHCR y enviada a Render mediante
su API, utilizando una referencia por digest SHA-256.

Render confirmo el despliegue exitoso con estado Live y
origen API.

La aprobacion manual fue realizada por el responsable del
proyecto individual. No constituye una revision independiente.

## 3. Controles de seguridad

- HTTPS habilitado.
- Modo debug desactivado.
- Contenedor ejecutado con usuario no root.
- Secretos gestionados mediante variables de entorno.
- Credenciales excluidas del repositorio.
- Escaneo de vulnerabilidades mediante Trivy.
- Cabeceras HTTP de seguridad.
- Cookies de sesion seguras.
- Endpoint /health operativo.
- Monitoreo automatizado mediante GitHub Actions.
- Alertas SMTP verificadas.

## 4. Modelo de responsabilidad compartida

| Componente | Render | Responsable del proyecto |
|---|---|---|
| Hardware y host | Operacion y proteccion | Seleccion del servicio |
| Red | Infraestructura de plataforma | Exposicion de la aplicacion |
| TLS | Terminacion HTTPS | Verificar HTTPS, cookies y HSTS |
| Sistema operativo del host | Administracion y parches | Seleccion del proveedor |
| Imagen Docker | Ejecucion | Parches, usuario no root y escaneo |
| Codigo | Plataforma de ejecucion | Desarrollo, validacion y pruebas |
| Datos | Infraestructura disponible | Clasificacion, retencion y respaldo |
| Identidades | Acceso a plataforma | Roles, permisos y cuentas |
| Secretos | Mecanismos de almacenamiento | Generacion, custodia y rotacion |

## 5. Validacion funcional

Se verificaron en produccion:

- Inicio de sesion como cliente.
- Creacion de reservas ficticias.
- Acceso administrativo a las reservas.
- Separacion de reservas entre clientes.
- Cancelacion de reservas.
- Bloqueo temporal por intentos repetidos de autenticacion.
- Recuperacion del acceso.
- Disponibilidad del endpoint de salud.

## 6. Riesgos residuales

El servicio utiliza el plan gratuito de Render, que puede
suspender temporalmente la instancia por inactividad.

SQLite utiliza almacenamiento efimero. Los datos pueden
perderse durante reinicios o nuevos despliegues.

La aplicacion utiliza exclusivamente datos ficticios.

Para un entorno comercial se recomienda PostgreSQL,
almacenamiento persistente, respaldos, MFA y monitoreo
centralizado.

## 7. Enlaces

Aplicacion:
https://glassbook-secure.onrender.com

Endpoint de salud:
https://glassbook-secure.onrender.com/health

Repositorio:
https://github.com/omargrod507-sudo/glassbook-secure

Pipeline:
https://github.com/omargrod507-sudo/glassbook-secure/actions

## 8. Evidencias

- [Pipeline exitoso](evidencias/pipeline-exitoso.png)
- [Despliegue mediante API](evidencias/pipeline-despliegue-api.png)
- [Servicio activo en Render](evidencias/render-despliegue-exitoso.png)
- [Monitoreo operativo](evidencias/monitoreo-restaurado.png)

## 9. Conclusion

Se verifico el despliegue automatizado de GlassBook Secure
en un entorno publico mediante controles de seguridad,
publicacion de imagenes y aprobacion manual.

La aplicacion se encuentra operativa dentro del alcance
academico del proyecto.
