# Desglose de Tareas: 009-cicd-playstore-deployment

> **Instrucciones para el Agente:**
> 1. Implementa **una sola tarea a la vez** respetando el orden secuencial de dependencias.
> 2. Aplica **TDD estricto**: redacta primero la prueba que falle (Red) antes de escribir el código de producción (Green).
> 3. Marca con `[x]` el checkbox **únicamente** cuando se cumpla la condición exacta descrita en `Hecho cuando:`.
> 4. **Pausa obligatoria:** Muestra la evidencia de los tests ejecutados y detente para confirmación del usuario antes de iniciar la siguiente tarea.

---

## Fase 1: Automatización de Integración Continua (CI)

- [x] **T01: Implementación del Pipeline de Integración Continua (`ci.yml`)**  
  *Requisitos cubiertos:* `RF-001`, `RF-007`, Principio 8 (Convention Plugins y Calidad)  
  *Hecho cuando:* El archivo `.github/workflows/ci.yml` esté creado, validado sintácticamente y configurado para ejecutar `ktlintCheck`, `testDebugUnitTest` y `assembleDevDebug` en cada PR o push a `main` y `develop`.  
  *Archivos afectados:* `.github/workflows/ci.yml`

---

## Fase 2: Configuración de Firma y Distribución QA

- [x] **T02: Implementación de la configuración de firma condicional en Gradle**  
  *Requisitos cubiertos:* `RF-004`, `RF-005`, Principio 10 (Seguridad de Secretos)  
  *Hecho cuando:* Se verifique que el proyecto compile localmente con `./gradlew assembleDevDebug` sin requerir variables de entorno de firma de release, y tome las credenciales de entorno cuando estén presentes.  
  *Archivos afectados:* `build-logic/convention/src/main/kotlin/extensions/SigningConfiguration.kt`, `app/build.gradle.kts`

- [x] **T03: Implementación del Pipeline de Distribución para QA (`release-qa.yml`)**  
  *Requisitos cubiertos:* `RF-002`, `RF-004`  
  *Hecho cuando:* El archivo `.github/workflows/release-qa.yml` esté creado y validado sintácticamente para decodificar `GOOGLE_SERVICES_JSON_QA`, ejecutar tests, compilar `./gradlew assembleQaRelease` y exportar los APKs firmados como artefactos de GitHub Actions.  
  *Archivos afectados:* `.github/workflows/release-qa.yml`

---

## Fase 3: Despliegue Automatizado a Google Play Store

- [x] **T04: Implementación del Pipeline de Producción y Publicación a Play Store (`release-prod.yml`)**  
  *Requisitos cubiertos:* `RF-003`, `RF-004`, `RF-007`, Principio 10 (CI/CD Play Store)  
  *Hecho cuando:* El archivo `.github/workflows/release-prod.yml` esté creado y validado sintácticamente para ejecutarse ante tags `v*`, decodificar secretos de producción, ejecutar pruebas, generar `bundleProdRelease` (AAB) e integrar la acción `r0adkll/upload-google-play@v1` hacia la pista *Internal Testing*.  
  *Archivos afectados:* `.github/workflows/release-prod.yml`

---

## Fase 4: Documentación Maestra del Proyecto

- [x] **T05: Creación del archivo maestro `README.md` en la raíz del repositorio**  
  *Requisitos cubiertos:* `RF-006`  
  *Hecho cuando:* Exista el archivo `README.md` en la raíz conteniendo la descripción completa de GeoNote Cam, Clean Architecture, matriz de módulos, configuración de Firebase por flavor, catálogo exhaustivo de secretos y guía paso a paso de despliegue a Google Play Store.  
  *Archivos afectados:* `README.md`

---

## Fase 5: Verificación Integral y Auditoría SDD

- [x] **T06: Auditoría Integral de CI/CD, Documentación y Cumplimiento SDD**  
  *Requisitos cubiertos:* Todos los `RF-001` a `RF-007`, Principios 1 al 10 de la Constitución  
  *Hecho cuando:* Se ejecute `python .agents/skills/sdd-workflow/scripts/validate_sdd.py` y reporte las 9 especificaciones al 100% de cumplimiento con 0 errores y `python .agents/skills/sdd-workflow/scripts/status_sdd.py` muestre el avance sincronizado.  
  *Archivos afectados:* Todo el proyecto

---

## Fase 6: Ofuscación y Optimización de Código con R8 / ProGuard

- [x] **T07: Configuración de minificación y ofuscación R8 en Gradle y creación de `proguard-rules.pro`**  
  *Requisitos cubiertos:* `RF-008`, Principio 10 (Seguridad de Código y Empaquetado de Producción)  
  *Hecho cuando:* Se configure `isMinifyEnabled = true` e `isShrinkResources = true` para el build type `release` en `AndroidApplicationConventionPlugin.kt`, se cree `app/proguard-rules.pro` con reglas para Koin, DataStore Proto, CameraX, Compose y Firebase, y `./gradlew assembleDevDebug` compile exitosamente sin ofuscación.  
  *Archivos afectados:* `build-logic/convention/src/main/kotlin/AndroidApplicationConventionPlugin.kt`, `app/proguard-rules.pro`

- [x] **T08: Verificación de compilación de Release ofuscada (`assembleQaRelease` / `bundleProdRelease`)**  
  *Requisitos cubiertos:* `RF-008`, Principio 10  
  *Hecho cuando:* Se ejecute `./gradlew assembleQaRelease` (o `bundleProdRelease`) aplicando R8 con éxito y generando el paquete ofuscado sin errores de shrinking o clases faltantes.  
  *Archivos afectados:* `app/build.gradle.kts`, `app/proguard-rules.pro`

---

## Fase 7: Estandarización Multi-Ecosistema (Huawei AppGallery y Documentación Maestra)

- [x] **T09: Homologación de tareas de test en `app/` y soporte multi-ecosistema en CI/CD**  
  *Requisitos cubiertos:* `RF-001`, `RF-009`, Principio 9 (Pipeline CI y Calidad), Principio 10 (CI/CD Multi-Ambiente)  
  *Hecho cuando:* `app/build.gradle.kts` configure `testDebugUnitTest` dependiendo de `testDevGmsDebugUnitTest` y `testDevHmsDebugUnitTest`, `release-huawei.yml` esté validado para compilar `assembleProdHmsRelease` y `bundleProdHmsRelease`, y `./gradlew testDebugUnitTest` ejecute pruebas de ambos sabores en verde.  
  *Archivos afectados:* `app/build.gradle.kts`, `.github/workflows/ci.yml`, `.github/workflows/release-huawei.yml`

- [x] **T10: Actualización integral de documentación técnica (`README.md` y `docs/architecture/README.md`)**  
  *Requisitos cubiertos:* `RF-006`, `RF-010`, Principio 10 (Documentación Arquitectónica)  
  *Hecho cuando:* `README.md` y `docs/architecture/README.md` documenten la matriz de variantes de 6 combinaciones, la arquitectura de adaptadores duales GMS/HMS en `:core:location` y `:core:telemetry`, la cascada de geolocalización, los comandos de compilación de ambos ecosistemas y el pipeline de Huawei AppGallery, y `python .agents/skills/sdd-workflow/scripts/validate_sdd.py` reporte el 100% de cumplimiento.  
  *Archivos afectados:* `README.md`, `docs/architecture/README.md`

---

## Fase 8: Optimización de Empaquetado Release con R8 Full Mode

- [x] **T11: Habilitación de R8 Full Mode y verificación de generación de archivo mapping.txt**  
  *Requisitos cubiertos:* `RF-008`, Principio 10 (Optimización y Empaquetado de Producción)  
  *Hecho cuando:* Se agregue `android.enableR8.fullMode=true` en `gradle.properties`, se ejecute `./gradlew bundleProdGmsRelease` con éxito y se verifique la existencia del archivo de mapeo `app/build/outputs/mapping/prodGmsRelease/mapping.txt`.  
  *Archivos afectados:* `gradle.properties`, `.github/workflows/release-prod.yml`

---

## Fase 9: Automatización de Notas de Versión en Despliegue de Producción

- [x] **T12: Soporte de notas de versión localizadas (What's New) y actualización de versión en release-prod.yml**  
  *Requisitos cubiertos:* `RF-003`, Principio 10 (CI/CD Play Store)  
  *Hecho cuando:* Se cree `distribution/whatsnew/whatsnew-es-419` y `whatsnew-en-US`, se incremente `VERSION_CODE = 3` y `VERSION_NAME = "1.0.1"` en `AndroidBuildConfig.kt`, se configure `whatsNewDirectory: distribution/whatsnew` y `workflow_dispatch` en `.github/workflows/release-prod.yml`, y `validate_sdd.py` reporte el 100% de cumplimiento.  
  *Archivos afectados:* `distribution/whatsnew/whatsnew-es-419`, `distribution/whatsnew/whatsnew-en-US`, `build-logic/convention/src/main/kotlin/extensions/AndroidBuildConfig.kt`, `.github/workflows/release-prod.yml`, `specs/009-cicd-playstore-deployment/spec.md`, `specs/009-cicd-playstore-deployment/tasks.md`


