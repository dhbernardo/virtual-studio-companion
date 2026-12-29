---
name: android-data-layer
description: Capa de datos para apps Android - puertos y adaptadores, Retrofit + OkHttp + kotlinx.serialization contra una API REST, DTOs y mapeadores, AppResult y mapeo de códigos de error, interceptores de autenticación con rotación del refresh token, cabecera Idempotency-Key, corrutinas y Flow, DataStore y pruebas con MockWebServer. Usar al crear o modificar un repositorio, un servicio Retrofit, un DTO, un interceptor, el manejo de errores de red, el almacenamiento local, o código con corrutinas y Flow.
---

# Capa de datos

Convenciones para la capa de datos de una app que consume una API REST. Los casos de uso piden datos a **puertos** definidos en `:core:model`; los **adaptadores** de `:core:network` y `:core:datastore` los implementan. La estructura de módulos está en `android-architecture`; el almacenamiento cifrado de tokens, en `android-security`. Los ejemplos usan una app ficticia de venta de entradas.

El código de este skill no se ha compilado; comprobarlo contra las versiones instaladas de Retrofit, OkHttp y kotlinx.serialization.

## Archivos de este skill

| Archivo | Cuándo leerlo |
|---------|---------------|
| [references/domain-types.md](references/domain-types.md) | Al definir `AppResult`, tipos de dominio (`Cents`, identificadores), puertos y casos de uso |
| [references/network.md](references/network.md) | Al escribir un servicio Retrofit, DTOs, mapeadores, repositorios, interceptores o sus pruebas |
| [references/coroutines-and-storage.md](references/coroutines-and-storage.md) | Al usar corrutinas, Flow, dispatchers o DataStore |

## Flujo de una petición

```text
Caso de uso -> Puerto (core:model) -> Adaptador (core:network)
                                          |-> Servicio Retrofit -> DTO
                                          |-> Mapeador DTO -> dominio
                                          '-> AppResult<Dato, Fallo>
```

Fuera del adaptador nadie ve un DTO, un `Response`, una `HttpException` ni un código HTTP.

## Reglas

### Contratos

1. **Los puertos viven en `:core:model`** y hablan en tipos de dominio. Devuelven `AppResult<T, E>` para operaciones puntuales y `Flow<T>` para datos que se observan.
2. **Cada operación declara sus fallos** con un tipo sellado propio (`CreateOrderFailure`), no con un `Exception` genérico ni un `String`.
3. **Las excepciones no cruzan el adaptador.** Se capturan dentro y se convierten en `AppResult.Failure`. La única que siempre se relanza es `CancellationException`.
4. **Los DTO son `internal` del adaptador** y reflejan el JSON tal cual. Los tipos de dominio no llevan `@Serializable`.
5. **Un mapeador por DTO**, como función de extensión `internal` (`EventDto.toDomain()`). Es el único sitio donde se validan y convierten formatos.

### Contrato con el backend

6. **El backend manda.** La app no decide si una operación es válida: envía la petición y muestra la respuesta. Las validaciones locales son ayuda para el usuario.
7. **Los errores de la API se traducen en un único sitio.** Si la API devuelve un código estable (por ejemplo `{ "statusCode": 409, "code": "sold-out" }`), el adaptador lo convierte en el fallo de dominio correspondiente; un código desconocido es `Unknown`, nunca un fallo de la app.
8. **Montos en céntimos como enteros** (`Cents`). Nunca `Double` ni `Float` para dinero.
9. **Fechas en ISO 8601 UTC**, como `Instant`. La conversión a hora local ocurre al mostrar.
10. **`Idempotency-Key` en operaciones que cobran o crean órdenes.** La genera la presentación (un UUID por intento) y viaja por el puerto hasta la cabecera. El mismo intento reintentado usa la misma clave.
11. **Un 409 con `Idempotency-Key`** significa que la petición original sigue en curso: se trata como "procesando", no como error.
12. **Los nombres de campos y los códigos de error** deben coincidir con el contrato de la API (su OpenAPI, si existe). No inventar campos ni renombrarlos.

### Red

13. **Un `OkHttpClient` compartido** (un solo pool de conexiones), con variantes derivadas mediante `newBuilder()`.
14. **Autenticación en un interceptor**; la renovación del token en un `Authenticator`, protegida para que varias peticiones simultáneas con 401 provoquen una sola renovación.
15. **Tiempos de espera explícitos.** Las operaciones de pago no se reintentan automáticamente: el reintento lo decide el usuario y conserva la clave de idempotencia.
16. **Sin registro de cuerpos en release**, y nunca de tokens, contraseñas, documentos de identidad o datos de pago en ninguna variante.
17. **`ignoreUnknownKeys = true`** en el `Json`: un campo nuevo en el backend no rompe versiones antiguas de la app.

### Corrutinas

18. **Las funciones `suspend` son seguras para el hilo principal**: quien hace trabajo bloqueante cambia de dispatcher por dentro con `withContext`.
19. **Dispatchers inyectados** (`DispatcherProvider`), nunca `Dispatchers.IO` escrito en una clase.
20. **Sin `GlobalScope`** ni scopes creados a mano en repositorios. El trabajo que debe sobrevivir a la pantalla usa un scope de aplicación inyectado o WorkManager.
21. **`Flow` frío expuesto por los repositorios**; la conversión a `StateFlow` la hace el ViewModel con `stateIn`.

### Almacenamiento

22. **DataStore, no SharedPreferences.**
23. **Nada sensible en claro.** El refresh token se guarda cifrado con una clave del Keystore; el token de acceso solo en memoria.
24. **La app no guarda datos de pago** (números de tarjeta, códigos de aprobación, credenciales de billeteras).
25. **Caché local solo si aporta**: un listado puede mostrarse desde caché mientras se actualiza; lo que implica dinero o derechos del usuario (compras, saldos) se pide siempre al backend.

### Ejemplo: pago con tokenización

Cuando el pago pasa por una pasarela, el caso de uso orquesta tres pasos, cada uno tras un puerto:

1. `OrderRepository.create(eventId, quantity, idempotencyKey)`: el backend valida, reserva y devuelve la orden pendiente con su monto.
2. `PaymentTokenizer.tokenize(...)`: la app envía los datos del medio de pago a la pasarela con la **llave pública** y obtiene un token. Esos datos no pasan por el backend ni se guardan.
3. `OrderRepository.pay(orderId, token, idempotencyKey)`: el backend crea el cargo con su llave secreta y devuelve el resultado.

Si el paso 2 o el 3 fallan, la orden no se confirma y el usuario puede reintentar con la misma clave.

## Lista de comprobación

- [ ] El puerto está en `:core:model` y no expone tipos de red.
- [ ] Fallos modelados con un tipo sellado; ningún `throw` cruza el adaptador.
- [ ] `CancellationException` se relanza.
- [ ] DTOs `internal`, con su mapeador; dominio sin anotaciones de serialización.
- [ ] Códigos de error del backend traducidos, con `Unknown` como caso por defecto.
- [ ] Céntimos enteros e `Instant` en UTC de extremo a extremo.
- [ ] `Idempotency-Key` en órdenes, pagos y reembolsos.
- [ ] Sin datos sensibles en registros ni en almacenamiento en claro.
- [ ] Prueba del adaptador con MockWebServer: éxito, cada código de error, sin red.
