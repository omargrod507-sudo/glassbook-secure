# Responsabilidad compartida
| Componente | Render | Equipo |
|---|---|---|
| Hardware y host | Operación y protección | Selección de servicio |
| Red | Infraestructura y perímetro de plataforma | Exposición y configuración de aplicación |
| TLS | Terminación HTTPS | Verificar HTTPS, cookies y HSTS |
| Imagen y SO del contenedor | Ejecutar imagen | Parches, usuario no root, escaneo |
| Código | Plataforma de ejecución | Validación, autorización, pruebas |
| Datos | Infraestructura de almacenamiento | Clasificación, respaldos, retención |
| Identidades | Acceso a plataforma | Roles de app y cuentas del equipo |
| Secretos | Mecanismo de variables | Generar, custodiar y rotar |
URL y ejecución de despliegue: pendientes. SQLite en disco efímero puede perder datos al reiniciar; solo datos ficticios. Para persistencia real migrar a almacenamiento persistente o PostgreSQL.
