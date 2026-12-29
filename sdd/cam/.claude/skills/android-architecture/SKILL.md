---
name: android-architecture
description: Arquitectura de apps Android nativas (Kotlin, Jetpack Compose) - estructura multimódulo core/feature, puertos y adaptadores, reglas de dependencia entre módulos, plugins de convención en build-logic, catálogo de versiones, inyección con Hilt y estrategia de pruebas. Usar al crear un proyecto Android o un módulo nuevo, decidir en qué módulo o carpeta va una clase, añadir una dependencia o un plugin de Gradle, cablear dependencias con Hilt, o revisar que un cambio respeta las fronteras entre módulos.
---

# Arquitectura de la app Android

Convenciones para apps Android nativas en Kotlin con Jetpack Compose, organizadas en módulos con puertos y adaptadores. Los ejemplos usan una app ficticia de venta de entradas para eventos; los nombres de módulos, features y paquetes son ilustrativos.

Skills relacionados, cada uno con su tema:

| Skill | Cubre |
|-------|-------|
| `android-architecture` (este) | Módulos, Gradle, Hilt, dónde va cada cosa, pruebas |
| `android-mvi-compose` | Pantallas: estado, intents, efectos, ViewModel, navegación |
| `android-design-system` | Tokens, tema y componentes reutilizables |
| `android-data-layer` | Retrofit, DTOs, repositorios, errores, corrutinas, almacenamiento |
| `android-security` | Keystore, biometría, red segura, R8, manifiesto |
| `android-compose-animations` | Animaciones y transiciones |

El código Kotlin y Gradle de estos skills no se ha compilado. Al aplicarlo, comprobar contra las versiones instaladas de AGP, Kotlin y Compose y corregir aquí lo que difiera.

## Stack y convenciones

| Tema | Decisión |
|------|----------|
| Lenguaje y UI | Kotlin + Jetpack Compose; sin XML de vistas |
| SDK mínimo | El que fije el producto. Los ejemplos asumen API 26 o superior (`java.time` sin desugaring) |
| Arquitectura | Multimódulo con puertos y adaptadores; presentación en MVI |
| Inyección | Hilt |
| Red | Retrofit + OkHttp + kotlinx.serialization |
| Asincronía | Corrutinas y Flow |
| Build | Gradle Kotlin DSL, plugins de convención en `build-logic`, catálogo `libs.versions.toml` |
| Pruebas | JUnit en JVM con fakes de `core:testing`; pruebas instrumentadas solo donde hace falta el dispositivo |
| Paquete base | `com.example.myapp` y el prefijo `myapp` de los plugins son marcadores: sustituirlos por los del proyecto |

## Archivos de este skill

| Archivo | Cuándo leerlo |
|---------|---------------|
| [references/build-logic.md](references/build-logic.md) | Al crear el proyecto, un módulo o un plugin de convención; al añadir dependencias |
| [references/hilt.md](references/hilt.md) | Al cablear puertos con adaptadores, casos de uso o ViewModels |
| [references/testing.md](references/testing.md) | Al decidir qué probar, dónde y con qué |
| [scripts/audit_modules.py](scripts/audit_modules.py) | Antes de dar por terminado un cambio que toque módulos o dependencias |

## Estructura

```text
myapp-android/
├── build-logic/                     # Plugins de convención (build compuesto)
│   └── convention/
├── gradle/
│   ├── libs.versions.toml           # Única fuente de versiones
│   └── verification-metadata.xml    # Verificación de dependencias
├── app/                             # Composition root: Application, MainActivity, NavHost
├── core/
│   ├── model/                       # Entidades, value objects y TODOS los puertos. Kotlin puro
│   ├── common/                      # AppResult, dispatchers, extensiones de lenguaje. Kotlin puro
│   ├── designsystem/                # Tokens, tema y componentes atómicos
│   ├── ui/                          # Composables compartidos con conocimiento del dominio y formateo
│   ├── network/                     # Adaptador Retrofit/OkHttp: API del backend
│   ├── datastore/                   # Adaptador de preferencias y sesión
│   ├── security/                    # Adaptador Keystore y biometría
│   ├── notifications/               # Adaptador de notificaciones push
│   └── testing/                     # Fakes en memoria de los puertos y reglas de prueba
├── feature/
│   ├── auth/                        # Registro, login, recuperación de contraseña
│   │   ├── domain/                  # Casos de uso. Kotlin puro
│   │   └── presentation/            # Screens, ViewModels, contratos MVI
│   ├── events/                      # Listado y detalle
│   ├── purchase/                    # Selección, pago y resultado
│   └── orders/                      # Historial de compras
└── docs/
```

Cada `feature/<x>/domain` y `feature/<x>/presentation` es un módulo de Gradle: `:feature:purchase:domain`, `:feature:purchase:presentation`. Así el compilador impide que un caso de uso importe Compose o Android.

## Reglas de dependencia

| Módulo | Puede depender de | Nunca de |
|--------|-------------------|----------|
| `:app` | Todo | Nadie depende de `:app` |
| `:feature:<x>:presentation` | `:feature:<x>:domain`, `:core:model`, `:core:common`, `:core:designsystem`, `:core:ui` | Otra feature; adaptadores (`:core:network`, `:core:datastore`, `:core:security`, `:core:notifications`) |
| `:feature:<x>:domain` | `:core:model`, `:core:common` | Android, Compose, adaptadores, otra feature |
| `:core:model` | `:core:common` | Todo lo demás; el SDK de Android |
| `:core:common` | Nada | Todo |
| `:core:designsystem` | Solo librerías de Compose | `:core:model`, features, adaptadores |
| `:core:ui` | `:core:designsystem`, `:core:model`, `:core:common` | Features, adaptadores |
| Adaptadores `:core:network`, `:core:datastore`, `:core:security`, `:core:notifications` | `:core:model`, `:core:common` | Features, `:core:designsystem`, `:core:ui`, otro adaptador salvo necesidad justificada |
| `:core:testing` | `:core:model`, `:core:common` | Solo se consume desde `testImplementation` / `androidTestImplementation` |

Consecuencias:

- **Una feature no conoce a otra.** La navegación entre features la resuelve `:app`, que recibe callbacks (`onEventClick: (EventId) -> Unit`).
- **La presentación no conoce los adaptadores.** Pide un caso de uso; Hilt entrega la implementación que `:app` ensambla.
- **Los módulos puros** (`:core:model`, `:core:common`, `:feature:*:domain`) no aplican el plugin de Android ni importan `android.*` o `androidx.*`. Se admite `javax.inject` para `@Inject constructor`.

## Dónde va cada cosa

| Elemento | Módulo |
|----------|--------|
| Entidades y value objects (`Event`, `Ticket`, `Cents`, `NationalId`) | `:core:model` |
| Puertos: interfaces de repositorio y de servicios (`EventRepository`, `PaymentGateway`, `SessionStore`, `BiometricAuthenticator`) | `:core:model` |
| `AppResult`, `DispatcherProvider`, extensiones de Kotlin sin Android | `:core:common` |
| Casos de uso (`CreateOrderUseCase`, `ObserveActiveEventsUseCase`) | `:feature:<x>:domain` |
| ViewModel, `UiState`, `UiIntent`, `UiEffect`, Screens, rutas | `:feature:<x>:presentation` |
| DTOs, servicio Retrofit, interceptores, mapeadores DTO a dominio, implementación de repositorios remotos | `:core:network` |
| Preferencias y sesión (DataStore) | `:core:datastore` |
| Cifrado con Keystore, `BiometricPrompt` | `:core:security` |
| Tokens de color, tipografía, espaciado; botones, campos, tarjetas | `:core:designsystem` |
| Composables que muestran un tipo de dominio (precio formateado, número de entrada, cuenta regresiva) y formateadores | `:core:ui` |
| Fakes de puertos, datos de ejemplo, regla de dispatcher para pruebas | `:core:testing` |
| `Application`, `MainActivity`, `NavHost`, módulos Hilt que no pertenecen a un adaptador | `:app` |

No existe un paquete `utils` global. Una función auxiliar vive junto a lo que ayuda: de lenguaje en `:core:common`, de formato visual en `:core:ui`, de un módulo concreto dentro de ese módulo como `internal`.

## Reglas

1. **`build-logic`, no `buildSrc`.** Cambiar `buildSrc` invalida la caché de todo el proyecto.
2. **Toda versión vive en `libs.versions.toml`.** Ningún `build.gradle.kts` contiene un número de versión. Versiones dinámicas (`1.+`, `latest.release`) prohibidas.
3. **Los módulos aplican plugins de convención**, no configuran `android { }` a mano más allá del `namespace`.
4. **`implementation` por defecto.** `api` solo cuando el tipo aparece en la API pública del módulo (por ejemplo, `:core:model` expone `:core:common` porque sus puertos devuelven `AppResult`).
5. **Visibilidad mínima**: todo lo que no sea API del módulo es `internal`. Las implementaciones de adaptadores son `internal`; se exponen por su puerto mediante Hilt.
6. **Un `namespace` por módulo**, derivado de su ruta: `com.example.myapp.feature.purchase.presentation`.
7. **Los puertos se nombran por rol** (`EventRepository`, `PaymentGateway`), sin prefijo `I` ni sufijo `Impl`; los adaptadores, por tecnología (`RetrofitEventRepository`, `KeystoreTokenCipher`).
8. **El dominio no conoce la hora ni el azar**: recibe `Clock` e `IdGenerator` como puertos.
9. **Fallos esperables como `AppResult`**, no como excepciones. Ver `android-data-layer`.
10. **Un módulo nuevo se justifica** por una frontera real (otra feature, otro adaptador, otra tecnología). No crear módulos por capa técnica dentro de una feature más allá de `domain` y `presentation`.

## Añadir una funcionalidad

1. Tipos y puertos nuevos en `:core:model`.
2. Caso de uso y su prueba (con fakes) en `:feature:<x>:domain`.
3. Fake del puerto en `:core:testing`.
4. Contrato MVI, ViewModel, Screen y sus pruebas en `:feature:<x>:presentation`.
5. Adaptador que implementa el puerto en el `:core:*` que corresponda, con su `@Binds`.
6. Ruta de navegación en `:app`.
7. Verificar.

## Verificación

```bash
python .claude/skills/android-architecture/scripts/audit_modules.py <carpeta-del-proyecto-android>
./gradlew lint test
./gradlew assembleRelease
```

`audit_modules.py` lee `settings.gradle.kts` y los `build.gradle.kts`, y comprueba las reglas de dependencia de la tabla, que los módulos puros no usen Android, que no haya versiones escritas a mano ni dinámicas y que no exista `buildSrc`. Sale con código 1 si hay errores; `--strict` trata los avisos como errores. Un módulo con `projectDir` propio en `settings.gradle.kts` y un `build.gradle` en Groovy (código generado por otra herramienta, como el módulo exportado por Unity) se considera externo: se incluye tal cual y no se auditan sus dependencias.

## Lista de comprobación

- [ ] Cada clase está en el módulo que indica la tabla.
- [ ] Ninguna feature depende de otra ni de un adaptador.
- [ ] Los módulos puros no importan `android.*` ni `androidx.*`.
- [ ] Sin versiones fuera del catálogo; sin versiones dinámicas.
- [ ] Implementaciones `internal`, expuestas por su puerto con Hilt.
- [ ] Caso de uso con prueba en JVM usando fakes.
- [ ] `audit_modules.py`, `lint` y `test` en verde; la compilación `release` con R8 funciona.
