# Plan Técnico: 009-cicd-playstore-deployment

## 1. Arquitectura y Árbol de Componentes

La infraestructura de automatización CI/CD y documentación se organiza en la raíz del repositorio y dentro del directorio `.github/workflows/`:

```text
geonotecam/
├── .github/
│   └── workflows/
│       ├── ci.yml                                            # Integración continua (PR y push a develop/main)
│       ├── release-qa.yml                                    # Pipeline de empaquetado y firma para ambiente QA
│       └── release-prod.yml                                  # Pipeline de release firmado (AAB) y publicación a Play Store
├── build-logic/convention/src/main/kotlin/
│   └── extensions/
│       └── SigningConfiguration.kt                           # Helper de firma condicional leyendo variables de entorno
├── app/
│   ├── build.gradle.kts                                      # Configuración de signingConfigs y build types
│   ├── proguard-rules.pro                                    # Reglas de ofuscación y preservación para R8
│   └── src/
│       ├── dev/google-services.json                          # Template o archivo local de desarrollo
│       ├── qa/google-services.json                           # Plantilla inyectada en CI para QA
│       └── prod/google-services.json                         # Plantilla inyectada en CI para Producción
└── README.md                                                 # Documentación maestra integral del proyecto
```

---

## 2. Mapeo de Componentes y Cobertura de Requisitos

| Componente | Capa Arquitectónica | Requisitos Cubiertos | Responsabilidad Principal |
|---|---|---|---|
| `.github/workflows/ci.yml` | CI/CD | `RF-001`, `RF-007` | Verificación de formato, linteo estático, tests unitarios y build de desarrollo. |
| `.github/workflows/release-qa.yml` | CI/CD | `RF-002`, `RF-004`, `RF-008` | Ensamblado y firma de variantes QA ofuscadas para distribución interna. |
| `.github/workflows/release-prod.yml` | CI/CD | `RF-003`, `RF-004`, `RF-007`, `RF-008` | Verificación estricta, empaquetado AAB ofuscado y despliegue a Play Store. |
| `SigningConfiguration.kt` | Infraestructura Build | `RF-005` | Resolución segura de Keystore vía variables de entorno sin romper compilaciones locales. |
| `app/proguard-rules.pro` | Infraestructura Build | `RF-008` | Reglas de ofuscación R8 preservando Koin, DataStore Proto, CameraX, Compose y Firebase. |
| `README.md` | Documentación | `RF-006` | Documentación integral de arquitectura, Firebase, CI/CD y despliegue. |

---

## 3. Catálogo de Secretos de GitHub Actions

Para cumplir con la política de **Cero Secretos en Git** (Principio 10 de la Constitución), los workflows consumen los siguientes secretos configurados en el repositorio:

| Nombre del Secreto | Formato / Tipo | Propósito | Usado en |
|---|---|---|---|
| `GOOGLE_SERVICES_JSON_DEV` | String Base64 | Archivo `google-services.json` del proyecto Firebase Dev. | `ci.yml` (opcional) |
| `GOOGLE_SERVICES_JSON_QA` | String Base64 | Archivo `google-services.json` del proyecto Firebase QA. | `release-qa.yml` |
| `GOOGLE_SERVICES_JSON_PROD` | String Base64 | Archivo `google-services.json` del proyecto Firebase Producción. | `release-prod.yml` |
| `RELEASE_KEYSTORE_BASE64` | String Base64 | Archivo binario `.jks` de la clave de firma de Producción. | `release-prod.yml`, `release-qa.yml` |
| `RELEASE_KEYSTORE_PASSWORD` | Texto plano | Contraseña del almacén de claves (Keystore password). | `release-prod.yml`, `release-qa.yml` |
| `RELEASE_KEY_ALIAS` | Texto plano | Alias de la llave de firma. | `release-prod.yml`, `release-qa.yml` |
| `RELEASE_KEY_PASSWORD` | Texto plano | Contraseña de la llave privada (Key password). | `release-prod.yml`, `release-qa.yml` |
| `PLAY_SERVICE_ACCOUNT_JSON` | Texto JSON plano | Credencial Service Account de Google Cloud con rol *Release Manager* en Google Play Console. | `release-prod.yml` |

---

## 4. Especificación Técnica de los Flujos de GitHub Actions

### 1. `ci.yml` (Integración Continua)
```yaml
name: CI

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main, develop ]

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true

jobs:
  validate:
    name: Lint, Test & Assemble Dev
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4

      - name: Set up JDK 17
        uses: actions/setup-java@v4
        with:
          distribution: 'temurin'
          java-version: '17'

      - name: Setup Gradle
        uses: gradle/actions/setup-gradle@v4
        with:
          cache-read-only: ${{ github.ref != 'refs/heads/main' }}

      - name: Run ktlint Check
        run: ./gradlew ktlintCheck

      - name: Run Unit Tests
        run: ./gradlew testDebugUnitTest

      - name: Assemble Dev Debug APK
        run: ./gradlew assembleDevDebug
```

### 2. `release-qa.yml` (Compilación QA y Artefactos)
```yaml
name: Release QA

on:
  push:
    tags:
      - 'qa-v*'
  workflow_dispatch:

jobs:
  build-qa:
    name: Build & Sign QA
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4

      - name: Set up JDK 17
        uses: actions/setup-java@v4
        with:
          distribution: 'temurin'
          java-version: '17'

      - name: Setup Gradle
        uses: gradle/actions/setup-gradle@v4

      - name: Decode Google Services JSON (QA)
        env:
          GOOGLE_SERVICES_QA: ${{ secrets.GOOGLE_SERVICES_JSON_QA }}
        run: |
          mkdir -p app/src/qa
          echo "$GOOGLE_SERVICES_QA" | base64 --decode > app/src/qa/google-services.json

      - name: Run Unit Tests
        run: ./gradlew testDebugUnitTest

      - name: Assemble QA Release
        run: ./gradlew assembleQaRelease

      - name: Upload QA APK Artifact
        uses: actions/upload-artifact@v4
        with:
          name: geonotecam-qa-release
          path: app/build/outputs/apk/qa/release/*.apk
```

### 3. `release-prod.yml` (Despliegue a Google Play Store)
```yaml
name: Release Production (Play Store)

on:
  push:
    tags:
      - 'v*'

jobs:
  deploy-playstore:
    name: Deploy to Google Play Store
    runs-on: ubuntu-latest
    steps:
      - name: Checkout Repository
        uses: actions/checkout@v4

      - name: Set up JDK 17
        uses: actions/setup-java@v4
        with:
          distribution: 'temurin'
          java-version: '17'

      - name: Setup Gradle
        uses: gradle/actions/setup-gradle@v4

      - name: Decode Google Services JSON (Prod)
        env:
          GOOGLE_SERVICES_PROD: ${{ secrets.GOOGLE_SERVICES_JSON_PROD }}
        run: |
          mkdir -p app/src/prod
          echo "$GOOGLE_SERVICES_PROD" | base64 --decode > app/src/prod/google-services.json

      - name: Decode Release Keystore
        env:
          KEYSTORE_BASE64: ${{ secrets.RELEASE_KEYSTORE_BASE64 }}
        run: |
          echo "$KEYSTORE_BASE64" | base64 --decode > release.jks

      - name: Run Quality Gate (Linters & Tests)
        run: |
          ./gradlew ktlintCheck
          ./gradlew testDebugUnitTest

      - name: Bundle Production Release (AAB)
        env:
          KEYSTORE_PATH: ../../release.jks
          KEYSTORE_PASSWORD: ${{ secrets.RELEASE_KEYSTORE_PASSWORD }}
          KEY_ALIAS: ${{ secrets.RELEASE_KEY_ALIAS }}
          KEY_PASSWORD: ${{ secrets.RELEASE_KEY_PASSWORD }}
        run: ./gradlew bundleProdRelease

      - name: Publish to Google Play Store (Internal Testing Track)
        uses: r0adkll/upload-google-play@v1
        with:
          serviceAccountJsonPlainText: ${{ secrets.PLAY_SERVICE_ACCOUNT_JSON }}
          packageName: com.oqaris.geonotecam
          releaseFiles: app/build/outputs/bundle/prodRelease/*.aab
          track: internal
          status: completed
```

---

## 5. Decisiones de Diseño y Alternativas Descartadas

### Decisión 1: Publicación vía GitHub Action Oficial `upload-google-play`
- **Opción elegida:** Utilizar la acción probada en la industria `r0adkll/upload-google-play@v1` autenticando mediante Service Account de Google Cloud.
- **Alternativa descartada:** Carga manual vía web en Google Play Console o scripts de Fastlane pesados con Ruby.
- **Justificación técnica:** Reduce la sobrecarga de dependencias (no requiere entorno Ruby/Bundler en el runner de CI), es 100% nativa de GitHub Actions y garantiza un despliegue trazable, atómico y auditado.

### Decisión 2: Inyección de Archivos Binarios mediante Base64 en Secretos
- **Opción elegida:** Codificar `.jks` y `.json` en cadenas Base64 y decodificarlos en tiempo de ejecución en el runner de CI.
- **Alternativa descartada:** Subir los certificados al repositorio cifrados con git-crypt o contraseñas en scripts.
- **Justificación técnica:** Los secretos cifrados de GitHub no quedan registrados en el historial de Git, impiden filtraciones accidentales de credenciales y son fáciles de rotar desde la consola de configuración de GitHub.

### Decisión 3: Minificación y Ofuscación R8 Condicional por Build Type
- **Opción elegida:** Activar `isMinifyEnabled = true` e `isShrinkResources = true` exclusivamente en el build type `release` y desactivarlo en `debug`.
- **Alternativa descartada:** Activar ofuscación en todos los build types o no ofuscar las versiones de QA.
- **Justificación técnica:** La compilación de desarrollo (`devDebug`) debe ser ágil e inmediata para depuración en vivo, mientras que QA y Producción (`qaRelease`, `prodRelease`) deben validar los binarios con ofuscación idéntica a la que recibirán los usuarios finales en Google Play Store.

---

## 6. Estructura del `README.md` Maestro

El archivo `README.md` se diseñará bajo la siguiente estructura temática:
1. **Badges:** CI status, Kotlin version, Android Target 35, Licencia Apache 2.0.
2. **Visión General y Funcionalidades:** Explicación de la app GeoNote Cam (captura, watermark con fecha, dirección, coordenadas, altitud y notas).
3. **Arquitectura del Proyecto:** Clean Architecture (Puertos y Adaptadores), MVI reactivo en Compose y diagrama de capas.
4. **Estructura Multimódulo:** Tabla explicativa de los módulos `:app`, `:core:*`, `:feature:*`, y `build-logic/`.
5. **Configuración Multi-Ambiente y Firebase:**
   - Detalle de flavors (`dev`, `qa`, `prod`).
   - Ubicación y setup de `google-services.json`.
   - Parámetros de Remote Config documentados.
6. **Estrategia de CI/CD y Despliegue en Google Play:**
   - Descripción de los 3 pipelines de GitHub Actions.
   - Diccionario de Secretos requeridos en el repositorio.
   - Guía de publicación mediante tags Git (`v1.0.0`).
7. **Instrucciones de Compilación Local:** Requisitos de entorno, comandos de test y formateo (`ktlint`).
8. **Flujo de Trabajo SDD y Licencia:** Compromiso con Spec-Driven Development.

---

## 7. Especificación de Ofuscación y Reglas ProGuard (R8)

### Configuración en `build-logic/convention/src/main/kotlin/AndroidApplicationConventionPlugin.kt`:
```kotlin
buildTypes {
    release {
        isMinifyEnabled = true
        isShrinkResources = true
        proguardFiles(
            getDefaultProguardFile("proguard-android-optimize.txt"),
            "proguard-rules.pro"
        )
    }
    debug {
        isMinifyEnabled = false
    }
}
```

### Reglas ProGuard Requeridas (`app/proguard-rules.pro`):
1. **Koin DSL:**
   ```proguard
   -keep class org.koin.** { *; }
   -dontwarn org.koin.**
   ```
2. **Kotlin Coroutines & Flow:**
   ```proguard
   -keepnames class kotlinx.coroutines.**
   -keepclassmembers class kotlinx.coroutines.** {
       volatile <fields>;
   }
   ```
3. **Protocol Buffers & Proto DataStore:**
   ```proguard
   -keep class com.google.protobuf.** { *; }
   -dontwarn com.google.protobuf.**
   -keep class com.oqaris.geonotecam.core.datastore.** { *; }
   ```
4. **CameraX & AndroidX Lifecycle:**
   ```proguard
   -keep class androidx.camera.** { *; }
   -keep class androidx.lifecycle.** { *; }
   ```
5. **Google Play Services Location:**
   ```proguard
   -keep class com.google.android.gms.location.** { *; }
   ```
6. **Firebase BoM (Analytics, Crashlytics, Remote Config):**
   ```proguard
   -keepattributes *Annotation*,Signature,InnerClasses,EnclosingMethod
   -keepattributes SourceFile,LineNumberTable
   ```
7. **Jetpack Compose:**
   ```proguard
   -keep class androidx.compose.runtime.** { *; }
   ```

---

## 8. Arquitectura Multi-Ecosistema: Matriz de Variantes y Huawei AppGallery

### Matriz de Variantes (6 combinaciones)
| Ambiente (`environment`) | Servicios (`services`) | BuildType | Tarea de Ensamblado | Artefacto de Salida | Destino |
|---|---|---|---|---|---|
| `dev` | `gms` | `debug` | `assembleDevGmsDebug` | `app-devGms-debug.apk` | Desarrollo local GMS / Emulador |
| `dev` | `hms` | `debug` | `assembleDevHmsDebug` | `app-devHms-debug.apk` | Desarrollo local HMS / Dispositivo Huawei |
| `qa` | `gms` | `release` | `assembleQaGmsRelease` | `app-qaGms-release.apk` | QA interno Google |
| `qa` | `hms` | `release` | `assembleQaHmsRelease` | `app-qaHms-release.apk` | QA interno Huawei |
| `prod` | `gms` | `release` | `bundleProdGmsRelease` | `app-prodGms-release.aab` | Google Play Store |
| `prod` | `hms` | `release` | `bundleProdHmsRelease` / `assembleProdHmsRelease` | `app-prodHms-release.aab` / `.apk` | Huawei AppGallery |

### Pipeline `release-huawei.yml`
- Disparador: Tag `huawei-v*` o manual `workflow_dispatch`.
- Secretos consumidos: `AGCONNECT_SERVICES_JSON_PROD`, `RELEASE_KEYSTORE_BASE64`, contraseñas de firma.
- Compilación: `assembleProdHmsRelease` y `bundleProdHmsRelease`.
- Artefactos: Exportados a GitHub Actions artifacts listos para carga en AppGallery Connect.

