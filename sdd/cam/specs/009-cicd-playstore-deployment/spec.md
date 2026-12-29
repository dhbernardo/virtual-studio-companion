# Especificación: 009-cicd-playstore-deployment

## 1. Resumen Ejecutivo y Contexto
La funcionalidad **009-cicd-playstore-deployment** establece la infraestructura automatizada de Integración y Despliegue Continuo (CI/CD) de **GeoNote Cam** mediante **GitHub Actions**, garantizando la entrega segura, repetible y confiable de la aplicación a través de tres entornos segregados (`dev`, `qa`, `prod`), culminando con la publicación automatizada de artefactos Android App Bundle (AAB) en **Google Play Store** y la creación del documento maestro [README.md](../../README.md).

Este subsistema implementa el **Principio 10 de la Constitución** (Observabilidad Desacoplada, Seguridad de Secretos y Despliegue Continuo) y las directrices operativas de [AGENTS.md](../../AGENTS.md), asegurando que:
1. Ninguna credencial, keystore ni archivo `google-services.json` de producción resida en texto plano en el repositorio Git.
2. Cada Pull Request y commit se someta a un riguroso control de calidad estático y unitario (`ktlintCheck`, `lintDebug`, `testDebugUnitTest`).
3. El ambiente de QA genere paquetes firmados para validación de calidad y testing interno.
4. El ambiente de Producción compile el paquete optimizado `bundleProdRelease` y lo publique de manera desatendida en Google Play Console mediante la API oficial de Google Play Developer.
5. Toda la arquitectura, configuración y manual de operaciones quede formalmente documentado en el archivo [README.md](../../README.md) en la raíz del repositorio.

### Usuarios y Actores
- **Desarrollador:** Recibe feedback automático e inmediato sobre la salud de su código en cada Pull Request.
- **Ingeniero de QA / Tester:** Recibe automáticamente compilaciones firmadas de la variante QA para validación en dispositivos reales.
- **Release Manager / Product Owner:** Dispara el despliegue a producción en Google Play Store con solo etiquetar una versión semántica en Git (`git tag v1.0.0`).
- **Google Play Console:** Recibe el binario `.aab` firmado y procesa su publicación en la pista de pruebas internas (*Internal Testing Track*).

### Historias de Usuario
- **HU-01:** Como **desarrollador**, quiero que GitHub Actions ejecute linters y pruebas unitarias en cada Pull Request, para evitar regresiones antes de integrar cambios en `main`.
- **HU-02:** Como **ingeniero de QA**, quiero que al etiquetar un commit con `qa-v*` se genere un binario firmado con el flavor QA, para probar la app contra el backend de pruebas sin contaminar métricas de desarrollo ni producción.
- **HU-03:** Como **release manager**, quiero que al crear un tag de versión (`v1.0.0`) se compile el AAB de producción y se publique automáticamente en Google Play Store, para eliminar tareas manuales propensas a errores.
- **HU-04:** Como **nuevo integrante del equipo**, quiero un archivo `README.md` claro y completo, para entender la arquitectura, clonar el proyecto, configurar Firebase y ejecutar la app localmente en minutos.

---

## 2. Requisitos Funcionales (EARS + Criterios de Aceptación)

### RF-001: Pipeline de Integración Continua (`ci.yml`)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se realice un push o se abra un Pull Request hacia las ramas `main` o `develop`, el sistema DEBE disparar el flujo `.github/workflows/ci.yml` que valide el formato (`ktlintCheck`), análisis estático (`lintDebug`), ejecute el 100% de los tests unitarios (`testDebugUnitTest`) y compile el binario de desarrollo (`assembleDevDebug`).
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** un desarrollador abre un Pull Request hacia `main`
  - **CUANDO** GitHub Actions ejecuta el workflow `ci.yml`
  - **ENTONCES** debe reportar estado exitoso si todos los linters y pruebas pasan
  - **Y** debe bloquear la integración si ocurre cualquier fallo.

### RF-002: Pipeline de Distribución para QA (`release-qa.yml`)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se cree una etiqueta Git que cumpla el patrón `qa-v*` o se invoque manualmente vía `workflow_dispatch`, el sistema DEBE decodificar las credenciales de QA, compilar `./gradlew assembleQaRelease`, firmar el APK/AAB y subirlo como artefacto descargable de GitHub Actions.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se crea el tag `qa-v1.0.0-rc1`
  - **CUANDO** GitHub Actions procesa el evento
  - **ENTONCES** debe inyectar el `google-services.json` de QA desde `GOOGLE_SERVICES_JSON_QA`
  - **Y** compilar y firmar el APK de QA disponible para descarga en los artefactos del workflow.

### RF-003: Pipeline de Producción y Despliegue en Google Play Store (`release-prod.yml`)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se publique una etiqueta Git de release que cumpla el patrón `v*` (ej. `v1.0.1`) o se invoque manualmente vía `workflow_dispatch`, el sistema DEBE ejecutar la suite de pruebas unitarias, decodificar `GOOGLE_SERVICES_JSON_PROD`, descifrar el Release Keystore, generar el paquete `bundleProdRelease` (AAB), y publicarlo automáticamente en la pista *Internal Testing* de **Google Play Store** adjuntando las notas de la versión localizadas (What's New) desde `distribution/whatsnew/` mediante la API de Google Play Developer.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se crea la etiqueta de release `v1.0.1`
  - **CUANDO** el flujo `release-prod.yml` concluye la compilación del AAB
  - **ENTONCES** debe autenticarse contra Google Play Console usando `PLAY_SERVICE_ACCOUNT_JSON`
  - **Y** subir el archivo `.aab` a la pista configurada reportando la versión publicada
  - **Y** adjuntar automáticamente las notas de lanzamiento correspondientes desde `distribution/whatsnew/whatsnew-es-419` y `distribution/whatsnew/whatsnew-en-US`.

### RF-004: Gestión Segura de Secretos en GitHub Actions
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE consumir exclusivamente credenciales y certificados sensibles a través de **GitHub Actions Secrets**, decodificando los archivos binarios (`.jks`, `.json`) codificados en Base64 en tiempo de ejecución y destruyendo los temporales al finalizar el job.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** los workflows requieren acceder a `google-services.json`, el Keystore de producción o el Service Account de Google Play
  - **CUANDO** el pipeline se ejecuta
  - **ENTONCES** los secretos deben inyectarse mediante variables de entorno GitHub Secrets
  - **Y** ningún secreto debe quedar expuesto en logs ni persistido en el repositorio.

### RF-005: Configuración Gradual de Firma en Gradle (Signing Configs)
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE configurar en `app/build.gradle.kts` o mediante convention plugins bloques de firma condicionales que lean variables de entorno (`KEYSTORE_PATH`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`) de forma segura, permitiendo compilaciones de debug locales sin requerir las llaves de producción.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** un desarrollador compila localmente en su máquina sin variables de firma de producción
  - **CUANDO** ejecuta `./gradlew assembleDevDebug`
  - **ENTONCES** la compilación debe completarse exitosamente utilizando el keystore de debug predeterminado de Android.

### RF-006: Documentación Maestra del Proyecto en `README.md`
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE incluir un archivo [README.md](../../README.md) en la raíz del repositorio que detalle exhaustivamente la arquitectura Clean Architecture, modularización, sabores de compilación, integración de Firebase por flavor, catálogo de secretos requeridos, flujo de CI/CD y manual de despliegue a Google Play.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** un desarrollador consulta la raíz del proyecto
  - **CUANDO** visualiza el archivo `README.md`
  - **ENTONCES** debe encontrar secciones claras con diagramas de arquitectura, comandos de compilación, setup de Firebase y descripción de los pipelines CI/CD.

### RF-007: Criterio Estricto de Calidad y Aborto de Despliegue
- **Tipo EARS:** Unwanted event
- **Definición:** SI durante el pipeline de producción alguna prueba unitaria falla (`testDebugUnitTest`) o se detecta una violación de linter (`ktlintCheck`), ENTONCES el flujo DEBE cancelar inmediatamente el empaquetado y abortar cualquier llamada a la API de Google Play Store.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** una prueba unitaria falla en el commit etiquetado con `v1.0.1`
  - **CUANDO** se ejecuta `release-prod.yml`
  - **ENTONCES** el job debe fallar en el paso de testing
  - **Y** no debe generarse el AAB ni publicarse nada en Google Play Console.

### RF-008: Ofuscación y Reducción de Recursos con R8 y Reglas ProGuard
- **Tipo EARS:** State-driven
- **Definición:** MIENTRAS se compilen variantes de release (`qaRelease`, `prodRelease`), el sistema DEBE habilitar la minificación (`isMinifyEnabled = true`), la reducción de recursos (`isShrinkResources = true`) y aplicar reglas ProGuard para ofuscar el código contra ingeniería inversa, asegurando que no se eliminen ni corrompan clases de Koin, DataStore Proto, CameraX, Compose ni Firebase.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se ejecuta la compilación de release (`./gradlew assembleQaRelease` o `./gradlew bundleProdGmsRelease`)
  - **CUANDO** el compilador R8 procesa los binarios
  - **ENTONCES** el código compilado debe quedar ofuscado y sin recursos no utilizados
  - **Y** debe configurarse `android.enableR8.fullMode=true` en `gradle.properties` para aplicar las optimizaciones más agresivas de R8
  - **Y** la compilación debe generar el archivo de mapeo de desofuscación `mapping.txt` en `app/build/outputs/mapping/` para su verificación en tiendas
  - **Y** la aplicación debe ejecutarse en el dispositivo sin excepciones de reflexión (`ClassNotFoundException` o `NoSuchMethodException`).
  - **DADO QUE** se compila localmente en desarrollo (`./gradlew assembleDevGmsDebug`)
  - **CUANDO** se genera el APK de desarrollo
  - **ENTONCES** `isMinifyEnabled` debe permanecer en `false` para preservar la velocidad de compilación local y permitir depuración sin ofuscación.

### RF-009: Pipeline de Empaquetado y Distribución para Huawei AppGallery (`release-huawei.yml`)
- **Tipo EARS:** Event-driven
- **Definición:** CUANDO se publique una etiqueta Git de release para Huawei que cumpla el patrón `huawei-v*` o se invoque manualmente vía `workflow_dispatch`, el sistema DEBE validar la suite de calidad (`ktlintCheck`, `testDebugUnitTest`), decodificar `AGCONNECT_SERVICES_JSON_PROD`, descifrar el Release Keystore, compilar el APK (`assembleProdHmsRelease`) y el AAB (`bundleProdHmsRelease`), y subirlos como artefactos de GitHub Actions para su distribución en **Huawei AppGallery**.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** se crea la etiqueta de release `huawei-v1.0.0`
  - **CUANDO** el flujo `release-huawei.yml` se ejecuta en GitHub Actions
  - **ENTONCES** debe inyectar `agconnect-services.json` en `app/src/prod/`
  - **Y** generar y firmar los artefactos `geonotecam-prod-hms-release-apk` y `geonotecam-prod-hms-release-aab`.

### RF-010: Documentación Maestra Integral Multi-Ecosistema (`README.md` y `docs/architecture/README.md`)
- **Tipo EARS:** Ubiquitous
- **Definición:** El sistema DEBE mantener exhaustivamente actualizados los documentos maestros `README.md` y `docs/architecture/README.md`, reflejando la matriz de variantes de compilación de 6 combinaciones (`devGms`, `devHms`, `qaGms`, `qaHms`, `prodGms`, `prodHms`), el soporte desacoplado de servicios para GMS (Google Play Services / Firebase) y HMS (Huawei Location / AppGallery Connect), la cascada resiliente de geolocalización, y los pipelines automatizados de CI/CD para ambas tiendas.
- **Criterios de Aceptación (Gherkin):**
  - **DADO QUE** un desarrollador o auditor consulta `README.md` o `docs/architecture/README.md`
  - **CUANDO** revisa las secciones de arquitectura, sabores, comandos y CI/CD
  - **ENTONCES** debe encontrar información precisa y simétrica para Google Play y Huawei AppGallery, con comandos ejecutables y diagramas textuales actualizados.

---

## 3. Requisitos No Funcionales (RNF)

- **RNF-001 (Seguridad Cero Confianza):** Prohibido commitear keystores (`.jks`), credenciales o archivos `google-services.json` de producción en Git.
- **RNF-002 (Tiempos de Pipeline Óptimos):** El pipeline `ci.yml` debe optimizar tiempos mediante caché de Gradle (`actions/cache` o `gradle/actions/setup-gradle`), completando su ejecución en menos de 5 minutos en runners estándar de GitHub.
- **RNF-003 (Idempotencia y Trazabilidad):** Cada versión desplegada en Google Play Store debe estar vinculada de forma unívoca a un commit sha y tag semántico de Git.

---

## 4. Casos Límite (Edge Cases)

- **EC-001 (Secretos no configurados en un Fork):** Si el repositorio es forkeado por un colaborador externo sin acceso a los secretos de producción, los flujos de release deben fallar limpiamente con un mensaje descriptivo indicando los secretos faltantes, sin comprometer el flujo `ci.yml` básico.
- **EC-002 (VersionCode duplicado en Google Play Console):** Si se intenta subir un AAB con un `versionCode` ya existente en Play Console, la API devolverá un error; el pipeline debe advertirlo y requerir el incremento de versión.
