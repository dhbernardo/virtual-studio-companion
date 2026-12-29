# Gradle: build-logic, catálogo de versiones y módulos

Código sin compilar. Las APIs de AGP y del plugin de Kotlin cambian entre versiones mayores (por ejemplo, las versiones recientes de AGP integran Kotlin y no admiten aplicar además `org.jetbrains.kotlin.android`): al crear el proyecto, partir de lo que genera Android Studio y adaptar estos plugins a esa versión.

## Contenido

- [Build compuesto](#build-compuesto)
- [Catálogo de versiones](#catálogo-de-versiones)
- [Plugins de convención](#plugins-de-convención)
- [build.gradle.kts de un módulo](#buildgradlekts-de-un-módulo)
- [Configuraciones de dependencia](#configuraciones-de-dependencia)
- [Reglas de Gradle](#reglas-de-gradle)

---

## Build compuesto

`build-logic` es un build independiente que Gradle compila antes que el proyecto. A diferencia de `buildSrc`, modificarlo no invalida la caché de todos los módulos.

```kotlin
// settings.gradle.kts (raíz)
pluginManagement {
    includeBuild("build-logic")
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}

dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        mavenCentral()
    }
}

rootProject.name = "myapp-android"

include(":app")
include(":core:model", ":core:common", ":core:designsystem", ":core:ui")
include(":core:network", ":core:datastore", ":core:security", ":core:notifications")
include(":core:testing")
include(":feature:auth:domain", ":feature:auth:presentation")
include(":feature:events:domain", ":feature:events:presentation")
include(":feature:purchase:domain", ":feature:purchase:presentation")
```

`build-logic` no hereda el catálogo de versiones de la raíz: hay que declararlo.

```kotlin
// build-logic/settings.gradle.kts
pluginManagement {
    repositories {
        google()
        mavenCentral()
        gradlePluginPortal()
    }
}

dependencyResolutionManagement {
    repositories {
        google()
        mavenCentral()
    }
    versionCatalogs {
        create("libs") {
            from(files("../gradle/libs.versions.toml"))
        }
    }
}

rootProject.name = "build-logic"
include(":convention")
```

```kotlin
// build-logic/convention/build.gradle.kts
plugins {
    `kotlin-dsl`
}

group = "com.example.myapp.buildlogic"

dependencies {
    compileOnly(libs.android.gradlePlugin)
    compileOnly(libs.kotlin.gradlePlugin)
    compileOnly(libs.compose.gradlePlugin)
    compileOnly(libs.ksp.gradlePlugin)
}

gradlePlugin {
    plugins {
        register("androidApplication") {
            id = "myapp.android.application"
            implementationClass = "AndroidApplicationConventionPlugin"
        }
        register("androidLibrary") {
            id = "myapp.android.library"
            implementationClass = "AndroidLibraryConventionPlugin"
        }
        register("androidLibraryCompose") {
            id = "myapp.android.library.compose"
            implementationClass = "AndroidLibraryComposeConventionPlugin"
        }
        register("androidFeature") {
            id = "myapp.android.feature"
            implementationClass = "AndroidFeatureConventionPlugin"
        }
        register("jvmLibrary") {
            id = "myapp.jvm.library"
            implementationClass = "JvmLibraryConventionPlugin"
        }
        register("hilt") {
            id = "myapp.hilt"
            implementationClass = "HiltConventionPlugin"
        }
    }
}
```

## Catálogo de versiones

`gradle/libs.versions.toml` es la única fuente de versiones. Los números de abajo son marcadores: usar los que genere Android Studio al crear el proyecto y mantenerlos al día.

```toml
[versions]
agp = "<versión>"
kotlin = "<versión>"
ksp = "<versión>"
composeBom = "<versión>"
hilt = "<versión>"
retrofit = "<versión>"
okhttp = "<versión>"
compileSdk = "<nivel>"
minSdk = "<nivel>"
targetSdk = "<nivel>"

[libraries]
# Plugins como librerías, para build-logic
android-gradlePlugin = { group = "com.android.tools.build", name = "gradle", version.ref = "agp" }
kotlin-gradlePlugin = { group = "org.jetbrains.kotlin", name = "kotlin-gradle-plugin", version.ref = "kotlin" }
compose-gradlePlugin = { group = "org.jetbrains.kotlin", name = "compose-compiler-gradle-plugin", version.ref = "kotlin" }
ksp-gradlePlugin = { group = "com.google.devtools.ksp", name = "com.google.devtools.ksp.gradle.plugin", version.ref = "ksp" }

androidx-compose-bom = { group = "androidx.compose", name = "compose-bom", version.ref = "composeBom" }
androidx-compose-ui = { group = "androidx.compose.ui", name = "ui" }
androidx-compose-ui-tooling = { group = "androidx.compose.ui", name = "ui-tooling" }
androidx-compose-ui-tooling-preview = { group = "androidx.compose.ui", name = "ui-tooling-preview" }
androidx-compose-material3 = { group = "androidx.compose.material3", name = "material3" }

hilt-android = { group = "com.google.dagger", name = "hilt-android", version.ref = "hilt" }
hilt-compiler = { group = "com.google.dagger", name = "hilt-compiler", version.ref = "hilt" }
javax-inject = { group = "javax.inject", name = "javax.inject", version = "1" }

retrofit = { group = "com.squareup.retrofit2", name = "retrofit", version.ref = "retrofit" }
okhttp = { group = "com.squareup.okhttp3", name = "okhttp", version.ref = "okhttp" }
okhttp-mockwebserver = { group = "com.squareup.okhttp3", name = "mockwebserver", version.ref = "okhttp" }

[bundles]
compose = ["androidx-compose-ui", "androidx-compose-ui-tooling-preview", "androidx-compose-material3"]

[plugins]
android-application = { id = "com.android.application", version.ref = "agp" }
android-library = { id = "com.android.library", version.ref = "agp" }
kotlin-jvm = { id = "org.jetbrains.kotlin.jvm", version.ref = "kotlin" }
kotlin-compose = { id = "org.jetbrains.kotlin.plugin.compose", version.ref = "kotlin" }
kotlin-serialization = { id = "org.jetbrains.kotlin.plugin.serialization", version.ref = "kotlin" }
ksp = { id = "com.google.devtools.ksp", version.ref = "ksp" }
hilt = { id = "com.google.dagger.hilt.android", version.ref = "hilt" }

# Plugins de convención propios
myapp-android-application = { id = "myapp.android.application", version = "unspecified" }
myapp-android-library = { id = "myapp.android.library", version = "unspecified" }
myapp-android-library-compose = { id = "myapp.android.library.compose", version = "unspecified" }
myapp-android-feature = { id = "myapp.android.feature", version = "unspecified" }
myapp-jvm-library = { id = "myapp.jvm.library", version = "unspecified" }
myapp-hilt = { id = "myapp.hilt", version = "unspecified" }
```

El `build.gradle.kts` de la raíz declara todos los plugins externos con `apply false`, para que cada uno se resuelva una sola vez y los plugins de convención puedan aplicarlos por id:

```kotlin
// build.gradle.kts (raíz)
plugins {
    alias(libs.plugins.android.application) apply false
    alias(libs.plugins.android.library) apply false
    alias(libs.plugins.kotlin.jvm) apply false
    alias(libs.plugins.kotlin.compose) apply false
    alias(libs.plugins.kotlin.serialization) apply false
    alias(libs.plugins.ksp) apply false
    alias(libs.plugins.hilt) apply false
}
```

- Nombres en kebab-case; Gradle los convierte en accesores con puntos (`libs.androidx.compose.ui`).
- Las librerías de Compose no llevan versión: la fija el BOM.
- `compileSdk`, `minSdk` y `targetSdk` también viven aquí, para que los plugins de convención los lean.

## Plugins de convención

Un acceso común al catálogo:

```kotlin
// build-logic/convention/src/main/kotlin/ProjectExtensions.kt
import org.gradle.api.Project
import org.gradle.api.artifacts.VersionCatalog
import org.gradle.api.artifacts.VersionCatalogsExtension
import org.gradle.kotlin.dsl.getByType

internal val Project.libs: VersionCatalog
    get() = extensions.getByType<VersionCatalogsExtension>().named("libs")

internal fun VersionCatalog.intVersion(alias: String): Int =
    findVersion(alias).get().requiredVersion.toInt()
```

Librería Android:

```kotlin
// AndroidLibraryConventionPlugin.kt
import com.android.build.api.dsl.LibraryExtension
import org.gradle.api.JavaVersion
import org.gradle.api.Plugin
import org.gradle.api.Project
import org.gradle.kotlin.dsl.configure

class AndroidLibraryConventionPlugin : Plugin<Project> {
    override fun apply(target: Project) = with(target) {
        pluginManager.apply("com.android.library")

        extensions.configure<LibraryExtension> {
            compileSdk = libs.intVersion("compileSdk")
            defaultConfig {
                minSdk = libs.intVersion("minSdk")
                consumerProguardFiles("consumer-rules.pro")
            }
            compileOptions {
                sourceCompatibility = JavaVersion.VERSION_17
                targetCompatibility = JavaVersion.VERSION_17
            }
        }
    }
}
```

Compose encima de una librería Android:

```kotlin
// AndroidLibraryComposeConventionPlugin.kt
class AndroidLibraryComposeConventionPlugin : Plugin<Project> {
    override fun apply(target: Project) = with(target) {
        pluginManager.apply("myapp.android.library")
        pluginManager.apply("org.jetbrains.kotlin.plugin.compose")

        extensions.configure<LibraryExtension> {
            buildFeatures { compose = true }
        }

        dependencies {
            val bom = libs.findLibrary("androidx-compose-bom").get()
            add("implementation", platform(bom))
            add("androidTestImplementation", platform(bom))
            add("implementation", libs.findBundle("compose").get())
            add("debugImplementation", libs.findLibrary("androidx-compose-ui-tooling").get())
        }
    }
}
```

Módulo de presentación de una feature: junta lo que todas comparten.

```kotlin
// AndroidFeatureConventionPlugin.kt
class AndroidFeatureConventionPlugin : Plugin<Project> {
    override fun apply(target: Project) = with(target) {
        pluginManager.apply("myapp.android.library.compose")
        pluginManager.apply("myapp.hilt")

        dependencies {
            add("implementation", project(":core:model"))
            add("implementation", project(":core:common"))
            add("implementation", project(":core:designsystem"))
            add("implementation", project(":core:ui"))
            add("testImplementation", project(":core:testing"))
        }
    }
}
```

Módulo Kotlin puro (`:core:model`, `:core:common`, `:feature:*:domain`):

```kotlin
// JvmLibraryConventionPlugin.kt
import org.gradle.api.Plugin
import org.gradle.api.Project
import org.gradle.kotlin.dsl.configure
import org.jetbrains.kotlin.gradle.dsl.KotlinJvmProjectExtension

class JvmLibraryConventionPlugin : Plugin<Project> {
    override fun apply(target: Project) = with(target) {
        pluginManager.apply("org.jetbrains.kotlin.jvm")

        extensions.configure<KotlinJvmProjectExtension> {
            jvmToolchain(17)
            explicitApi()
        }
    }
}
```

`explicitApi()` obliga a declarar la visibilidad de todo lo público: un tipo que debería ser `internal` no se escapa por descuido.

Hilt:

```kotlin
// HiltConventionPlugin.kt
class HiltConventionPlugin : Plugin<Project> {
    override fun apply(target: Project) = with(target) {
        pluginManager.apply("com.google.devtools.ksp")
        pluginManager.apply("com.google.dagger.hilt.android")

        dependencies {
            add("implementation", libs.findLibrary("hilt-android").get())
            add("ksp", libs.findLibrary("hilt-compiler").get())
        }
    }
}
```

## build.gradle.kts de un módulo

Con los plugins de convención, cada módulo declara solo lo propio.

```kotlin
// feature/purchase/presentation/build.gradle.kts
plugins {
    alias(libs.plugins.myapp.android.feature)
}

android {
    namespace = "com.example.myapp.feature.purchase.presentation"
}

dependencies {
    implementation(project(":feature:purchase:domain"))
}
```

```kotlin
// feature/purchase/domain/build.gradle.kts
plugins {
    alias(libs.plugins.myapp.jvm.library)
}

dependencies {
    implementation(project(":core:model"))
    implementation(project(":core:common"))
    implementation(libs.javax.inject)

    testImplementation(project(":core:testing"))
}
```

```kotlin
// core/model/build.gradle.kts
plugins {
    alias(libs.plugins.myapp.jvm.library)
}

dependencies {
    // api: los puertos de model devuelven AppResult, definido en common
    api(project(":core:common"))
}
```

```kotlin
// core/network/build.gradle.kts
plugins {
    alias(libs.plugins.myapp.android.library)
    alias(libs.plugins.myapp.hilt)
    alias(libs.plugins.kotlin.serialization)
}

android {
    namespace = "com.example.myapp.core.network"
}

dependencies {
    implementation(project(":core:model"))
    implementation(project(":core:common"))
    implementation(libs.retrofit)
    implementation(libs.okhttp)

    testImplementation(libs.okhttp.mockwebserver)
}
```

## Configuraciones de dependencia

| Configuración | Uso |
|---------------|-----|
| `implementation` | Por defecto. No se filtra a quien depende del módulo |
| `api` | Solo si el tipo aparece en la API pública del módulo |
| `compileOnly` | Necesario al compilar, no se empaqueta (anotaciones) |
| `ksp` | Procesadores de anotaciones (Hilt, Room) |
| `debugImplementation` | Solo en la variante debug (herramientas de Compose, LeakCanary) |
| `testImplementation` | Pruebas en JVM (`src/test`) |
| `androidTestImplementation` | Pruebas instrumentadas (`src/androidTest`) |
| `lintChecks` | Reglas de lint propias aplicadas al módulo |

Abusar de `api` rompe el aislamiento y alarga las recompilaciones: un cambio en la dependencia recompila a todos los que la reciben transitivamente.

## Reglas de Gradle

- Sin versiones dinámicas (`1.+`, `latest.release`): hacen la compilación no reproducible y más lenta.
- Sin repositorios declarados en los módulos (`FAIL_ON_PROJECT_REPOS`).
- Activar en `gradle.properties` la caché de configuración y la de compilación, y la compilación en paralelo.
- Las firmas de release y las claves no van al repositorio: se leen de variables de entorno o de un archivo ignorado por git.
- Los valores por entorno (URL del backend, llaves públicas de servicios externos) se definen como campos de `BuildConfig` por variante (`debug`, `release`), nunca escritos en el código. Las llaves secretas no existen en la app.
