# SAST — pendiente de ejecución real
Conectar SonarQube Cloud, ejecutar pipeline y revisar cada hotspot. No hay Quality Gate ni hallazgos confirmados todavía.
| Hallazgo real | Antes (permalink) | Después (permalink) | Justificación |
|---|---|---|---|
| Pendiente 1 | | | |
| Pendiente 2 | | | |
| Pendiente 3 | | | |
Registrar solo hallazgos reales; si hay menos de tres, consultar al profesor. Adjuntar enlace y capturas.

## Remediacion de hallazgos SAST - 22/12/2026

- CI/CD: instalacion exclusiva de paquetes binarios mediante --only-binary=:all:.
- CI/CD: bloqueo de dependencias transitivas con versiones exactas y hashes SHA-256.
- Dockerfile: instalacion exclusiva de paquetes binarios.
- Dockerfile: uso de requirements.lock y verificacion de hashes.
- Monitoreo: separacion de la descarga HTTPS y la validacion del contenido JSON.
- Auditoria posterior: No known vulnerabilities found.
- Validacion definitiva de hallazgos en SonarQube: pendiente.
- Compatibilidad de dependencias con Linux: pendiente.
- Hallazgo CSRF: pendiente de revision de la regla especifica.


## Cobertura de pruebas automatizadas

Fecha: 22/12/2026
Herramientas: pytest y pytest-cov.
Pruebas ejecutadas: 6.
Pruebas superadas: 6.
Pruebas fallidas: 0.
Cobertura de sentencias: 99%.
Sentencias totales: 122.
Sentencias sin cubrir: 1.
Informe generado: coverage.xml.


## Resultado del analisis SAST posterior a la remediacion

Fecha: 22/12/2026.
Herramienta: SonarQube Cloud.
Quality Gate: Passed.
Hallazgos abiertos: 0.
Cobertura: 99.2%.
Duplicacion: 0.0%.
Lineas de codigo analizadas: 238.
Advertencias de analisis: 1, pendiente de revision.

El pipeline CI/CD numero 13 finalizo exitosamente.
Trivy supero el control de vulnerabilidades HIGH y CRITICAL
utilizando una imagen base Alpine Linux.
Se genero el SBOM en formato CycloneDX.


## Validacion final de cobertura

Se corrigieron las rutas absolutas del informe de cobertura
mediante el archivo .coveragerc y la configuracion relative_files.

Resultado posterior:
- Quality Gate: Passed.
- Cobertura: 99.2%.
- Hallazgos abiertos: 0.
- Advertencias de SonarQube: 0.
- GitHub Actions: ejecucion 14 exitosa.

