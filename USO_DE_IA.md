# Uso de inteligencia artificial

Proyecto: GlassBook Secure
Estudiante: Omar Gustavo Rodríguez García
Herramienta: ChatGPT

## Uso de la herramienta

Se utilizó IA como apoyo para el diseño, generación de
código, pruebas, documentación y configuración CI/CD.

## Prompts representativos

Consultas técnicas representativas, reformuladas:

- ¿Cómo corregir los hallazgos de seguridad detectados
  por SonarQube en el pipeline y Dockerfile?
- ¿Cómo configurar el despliegue automatizado de una
  imagen de GHCR en Render mediante su digest?
- ¿Cómo verificar el bloqueo de intentos de autenticación
  y documentar los eventos de seguridad?

## Verificación y correcciones

El estudiante configuró los servicios, ejecutó las
pruebas y verificó los resultados.

Correcciones realizadas:

- Actualización de Flask 3.1.2 a 3.1.3.
- Bloqueo de dependencias mediante hashes SHA-256.
- Instalación exclusiva de paquetes binarios.
- Corrección de vulnerabilidades del contenedor.
- Corrección de rutas de cobertura.
- Corrección de configuración YAML.
- Configuración de publicación en GHCR.
- Validación del despliegue y alertas SMTP.

## Resultados

Se superaron seis pruebas automatizadas, el Quality Gate,
la auditoría de dependencias y el escaneo Trivy.

La cobertura reportada fue del 99.2%.

## Lecciones aprendidas

El código generado mediante IA requiere revisión,
pruebas y validación antes de utilizarse en producción.

El estudiante asume la responsabilidad sobre el
proyecto entregado.
