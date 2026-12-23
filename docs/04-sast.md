# Analisis estatico de seguridad (SAST)

Proyecto: GlassBook Secure
Responsable: Omar Gustavo Rodriguez Garcia
Universidad Tecnologica de Panama
Asignatura: Aplicaciones Seguras
Fecha: 22/12/2026

## 1. Herramientas utilizadas

- SonarQube Cloud: analisis estatico y Quality Gate.
- GitHub Actions: automatizacion de controles.
- pytest y pytest-cov: pruebas y cobertura.
- pip-audit: auditoria de dependencias.
- Gitleaks: deteccion de secretos.
- Trivy: analisis de imagenes de contenedores.

## 2. Analisis inicial

El analisis inicial de SonarQube Cloud identifico seis
hallazgos relacionados con la seguridad del proyecto.

Se revisaron las advertencias y se aplicaron modificaciones
al pipeline, las dependencias, el Dockerfile y el monitoreo.

## 3. Hallazgos y remediacion

| Hallazgo | Antes | Despues | Justificacion |
|---|---|---|---|
| Instalacion de paquetes sin restriccion binaria en CI | [Antes](https://github.com/omargrod507-sudo/glassbook-secure/blob/4070681c8e921be1fd47ecdb9fa9190514e3583e/.github/workflows/ci.yml#L18) | [Despues](https://github.com/omargrod507-sudo/glassbook-secure/blob/a641e8c89c13756bf080af686960e052ef10e826/.github/workflows/ci.yml#L18) | Reduce la ejecucion de scripts de compilacion durante la instalacion. |
| Dependencias transitivas sin bloqueo en CI | [Antes](https://github.com/omargrod507-sudo/glassbook-secure/blob/4070681c8e921be1fd47ecdb9fa9190514e3583e/.github/workflows/ci.yml#L18) | [Despues](https://github.com/omargrod507-sudo/glassbook-secure/blob/a641e8c89c13756bf080af686960e052ef10e826/.github/workflows/ci.yml#L18-L20) | Versiones exactas y verificacion criptografica mediante hashes. |
| Procesamiento directo de contenido descargado | [Antes](https://github.com/omargrod507-sudo/glassbook-secure/blob/4070681c8e921be1fd47ecdb9fa9190514e3583e/.github/workflows/monitoreo.yml#L17) | [Despues](https://github.com/omargrod507-sudo/glassbook-secure/blob/a641e8c89c13756bf080af686960e052ef10e826/.github/workflows/monitoreo.yml#L17-L18) | Se separa la descarga HTTPS de la validacion estructurada del JSON. |
| Instalacion de paquetes sin restriccion binaria en Docker | [Antes](https://github.com/omargrod507-sudo/glassbook-secure/blob/4070681c8e921be1fd47ecdb9fa9190514e3583e/Dockerfile#L5) | [Despues](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/Dockerfile#L6-L7) | Instalacion exclusiva de paquetes binarios. |
| Dependencias sin bloqueo en Docker | [Antes](https://github.com/omargrod507-sudo/glassbook-secure/blob/4070681c8e921be1fd47ecdb9fa9190514e3583e/Dockerfile#L5) | [Despues](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/Dockerfile#L6-L7) | Instalacion desde lockfile con hashes obligatorios. |

## 4. Revision del hallazgo CSRF

El analisis inicial tambien identifico una advertencia
relacionada con la proteccion CSRF.

La aplicacion implementa un mecanismo propio mediante
tokens aleatorios asociados a la sesion y comparacion
segura utilizando hmac.compare_digest.

Las solicitudes POST sin un token valido son rechazadas
con una respuesta HTTP 400.

Evidencia:

[Implementacion CSRF](https://github.com/omargrod507-sudo/glassbook-secure/blob/eb2ff33a3ec2b409f6b254b6fe66d6e95973e3b7/app.py#L50-L59)

La prueba automatizada test_csrf fue superada.
Los registros de Render tambien muestran eventos
security_event=csrf_rejected.

No se identifica una modificacion especifica del codigo
CSRF entre los commits comparados. Por tanto, este
hallazgo no se contabiliza como una correccion de codigo.

## 5. Seguridad de dependencias

La auditoria inicial con pip-audit identifico una
vulnerabilidad en Flask 3.1.2.

Identificador: PYSEC-2026-2151.

Se actualizo Flask a la version 3.1.3 y se ejecuto
nuevamente la auditoria.

Resultado: No known vulnerabilities found.

Se incorporaron requirements.lock y requirements-dev.lock
para controlar las versiones y verificar los hashes
de las dependencias.

## 6. Seguridad del contenedor

Se evaluaron diferentes imagenes base para corregir
vulnerabilidades del sistema operativo del contenedor.

La version final utiliza Python 3.12 Alpine Linux,
actualizacion de paquetes y ejecucion con usuario no root.

Trivy supero el control de vulnerabilidades HIGH y CRITICAL.

Se genero un SBOM en formato CycloneDX.

## 7. Resultados finales

| Indicador | Resultado |
|---|---|
| Quality Gate | Passed |
| Hallazgos abiertos reportados | 0 |
| Cobertura | 99.2% |
| Duplicacion | 0.0% |
| Advertencias de analisis | 0 |
| Pruebas automatizadas | 6 de 6 superadas |
| Auditoria de dependencias | Sin vulnerabilidades conocidas |
| Escaneo Trivy HIGH y CRITICAL | Superado |
| SBOM | Generado |

La ejecucion 14 de GitHub Actions confirmo la
correccion de las rutas de cobertura.

La ejecucion 27 del pipeline finalizo exitosamente,
incluyendo controles, publicacion y despliegue.

## 8. Integracion continua

El Quality Gate se encuentra integrado al pipeline
mediante sonar.qualitygate.wait=true.

La publicacion depende de la finalizacion exitosa
del trabajo de controles.

## 9. Enlaces de evidencia

Repositorio:
https://github.com/omargrod507-sudo/glassbook-secure

Historial de ejecuciones:
https://github.com/omargrod507-sudo/glassbook-secure/actions

SonarQube Cloud:
https://sonarcloud.io/organizations/omargrod507-sudo/projects

## 10. Limitaciones

Un Quality Gate aprobado no garantiza la ausencia
absoluta de vulnerabilidades.

La proteccion CSRF personalizada requiere mantenimiento
y pruebas ante futuras modificaciones.

El procesamiento original del JSON no ejecutaba
directamente codigo remoto. La remediacion separo
la descarga de la validacion para mejorar la claridad
y atender la advertencia del analizador.

La revision independiente queda pendiente de aclaracion
con el docente debido a la modalidad individual.

## 11. Conclusion

El proyecto incorpora analisis estatico, auditoria de
dependencias, deteccion de secretos y escaneo de
contenedores dentro del ciclo de desarrollo seguro.

Se documentaron cinco hallazgos atendidos mediante
modificaciones verificables en el historial de Git.

Los resultados finales demuestran el cumplimiento
de los controles automatizados ejecutados, dentro
del alcance academico del proyecto.
