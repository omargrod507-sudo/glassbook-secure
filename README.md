# GlassBook Secure
Proyecto académico individual. No usar datos reales. Estado: código preparado, ejecución pendiente.
## Windows PowerShell
```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -q
```
Para iniciar localmente con HTTPS (certificado temporal; instalar cryptography en entorno local si se necesita):
```powershell
$env:SECRET_KEY = (py -c "import secrets; print(secrets.token_hex(32))")
$env:CLIENT_PASSWORD = (py -c "import secrets; print(secrets.token_urlsafe(20))")
$env:ADMIN_PASSWORD = (py -c "import secrets; print(secrets.token_urlsafe(20))")
$env:SECOND_PASSWORD = (py -c "import secrets; print(secrets.token_urlsafe(20))")
.\.venv\Scripts\python.exe -m pip install cryptography
.\.venv\Scripts\python.exe -m flask --app app:create_app run --cert=adhoc
```
Abrir https://127.0.0.1:5000. Usuarios cliente_demo, admin_demo, cliente_dos. Consultar variables localmente sin compartirlas. Las contraseñas se inicializan solo al crear usuarios; conservarlas de forma segura. No subir base de datos ni secretos.
## Publicación
1. Crear repo público vacío; subir archivos (incluidos ocultos), verificar gitignore. Crear proyecto SonarQube Cloud público y configurar variables SONAR_PROJECT y SONAR_ORG y secreto SONAR_TOKEN en GitHub.
2. Revisar versiones oficiales de herramientas y dependencias; los tags de imágenes y SHAs de Actions son candidatos sin verificación remota en este entorno. Ejecutar CI, corregir hallazgos, revisar hotspots. No desactivar controles.
3. Renombrar .github/CODEOWNERS.example a CODEOWNERS con usuario real. Configurar ruleset main: PR obligatorio, revisión independiente, status controles requerido, sin bypass. Consultar alternativa de aprobación individual al profesor. Crear entorno production con aprobación autorizada.
4. Configurar GHCR público, Render Web Service desde imagen existente, puerto 10000, variables SECRET_KEY, CLIENT_PASSWORD, ADMIN_PASSWORD, SECOND_PASSWORD, TRUST_PROXY=1 (verificar proxy confiable). HTTPS y debug apagado. Render API key como secreto GitHub RENDER_API_KEY y variable RENDER_SERVICE_ID. Verificar que API admite imageUrl por digest para el servicio; pipeline dispara despliegue, confirmar estado final y digest en Render. Configurar PUBLIC_URL. El primer despliegue puede requerir publicar imagen inicial antes de crear el servicio: coordinar bootstrap sin bypass con profesor.
5. Configurar secretos SMTP_URL (smtps://...), SMTP_USER, SMTP_PASSWORD, MAIL_FROM, MAIL_TO. Ejecutar Monitoreo. Simular seis intentos fallidos únicamente contra app propia y capturar logs.
6. Completar docs con enlaces y evidencias reales, revisar informe y presentación. El SBOM se genera y se configura su publicación como artefacto; verificar el SHA de upload-artifact. La guía «Del commit a producción» no estaba adjunta: cotejar pasos exactos.
