---
name: android-security
description: Seguridad para apps Android - sesión con refresh token cifrado en Android Keystore y desbloqueo con huella (BiometricPrompt), manejo de datos de pago y datos personales, red solo HTTPS, registros sin datos sensibles, manifiesto con mínimo privilegio, R8, verificación de dependencias de Gradle y preparación para publicar. Usar al tocar login, tokens, biometría, pagos, almacenamiento de datos sensibles, permisos o componentes del manifiesto, configuración de red, reglas de R8/ProGuard, firma y publicación, o al revisar la seguridad de un cambio.
---

# Seguridad de la app Android

Pensado para apps que manejan dinero o datos personales. La defensa es por capas, con una idea por encima de todas: **el dispositivo no es de confianza**. Toda decisión que importe (precios, disponibilidad, permisos, si un pago es válido) la toma el backend. La app protege lo que guarda y lo que transmite, y no guarda lo que no necesita.

El código de este skill no se ha compilado; comprobarlo contra las versiones instaladas.

## Archivos de este skill

| Archivo | Cuándo leerlo |
|---------|---------------|
| [references/session-and-biometrics.md](references/session-and-biometrics.md) | Al implementar o tocar login, tokens, cifrado con Keystore o entrada con huella |
| [references/hardening.md](references/hardening.md) | Al configurar manifiesto, red, copias de seguridad, registros, R8, verificación de dependencias o la publicación |
| [scripts/audit_security.py](scripts/audit_security.py) | Antes de dar por terminado un cambio y antes de cada publicación |

## Reglas

### Secretos

1. **En la app solo viven llaves públicas.** Las llaves secretas de pasarelas de pago y otros servicios existen únicamente en el backend. Cualquier cosa incluida en el APK se puede extraer, con o sin ofuscación.
2. **Ningún secreto en el repositorio**: claves de firma, contraseñas del keystore y llaves de servicios se leen de variables de entorno o de archivos ignorados por git.
3. **Valores por entorno en `BuildConfig`** por variante (URL del backend, llaves públicas de pruebas o de producción).

### Sesión

4. **Token de acceso solo en memoria.** Corto y renovable.
5. **Refresh token cifrado** con una clave AES-GCM del Android Keystore que no sale del hardware seguro. Nunca en claro, ni en DataStore ni en SharedPreferences.
6. **Entrada con huella = descifrar el refresh token.** La clave del Keystore exige autenticación biométrica; `BiometricPrompt` entrega un `Cipher` desbloqueado mediante `CryptoObject`. No basta con mostrar el diálogo y mirar si devolvió éxito.
7. **Solo biometría fuerte** (clase 3). Si se registra una huella nueva, la clave se invalida y el usuario vuelve a entrar con contraseña.
8. **Cerrar sesión borra todo**: token en memoria, refresh token cifrado, clave del Keystore y el token de notificaciones push registrado en el backend.
9. **La contraseña nunca se guarda** ni se registra; vive en el estado de la pantalla lo justo para enviarla.

### Pagos

10. **Los datos del medio de pago van directo a la pasarela** con su llave pública y se descartan. No se guardan, no se registran y no pasan por el backend propio.
11. **El monto lo fija el backend.** La app tokeniza el total que devuelve la orden, no uno calculado localmente.
12. **`Idempotency-Key` en cada intento** de operación que cobra o reembolsa.
13. **La pantalla de pago bloquea capturas** (`FLAG_SECURE`) y usa teclado `NumberPassword` para códigos de un solo uso.
14. **El resultado se confirma con el backend.** La app nunca muestra "pagado" por su cuenta.

### Datos personales

15. **Mínimos en el dispositivo**: documentos de identidad, fechas de nacimiento y direcciones se envían y se consultan, no se almacenan localmente.
16. **Sin datos sensibles en registros**, en ninguna variante: tokens, contraseñas, documentos de identidad, teléfono, correo, datos de pago, cuerpos de peticiones.
17. **Sin datos sensibles en notificaciones push**: "Tu pedido fue confirmado", no nombres, montos ni números de documento.
18. **Datos parciales** cuando se muestran datos de otras personas o no hacen falta completos (nombre abreviado, documento enmascarado).
19. **Copias de seguridad sin sesión**: el archivo con el refresh token cifrado se excluye de la copia en la nube y de la transferencia entre dispositivos.

### Red

20. **Solo HTTPS.** Tráfico en claro deshabilitado en la configuración de seguridad de red.
21. **Sin confiar en certificados instalados por el usuario** en release. Nunca un `TrustManager` o `HostnameVerifier` que acepte todo, ni siquiera "temporalmente".
22. **Fijación de certificados (pinning): no por defecto.** Protege frente a autoridades comprometidas, pero un certificado rotado sin actualizar la app la deja inservible. Si se adopta, con clave de respaldo, fecha de caducidad y un plan de rotación acordado con quien opera el backend.
23. **El token del backend no sale hacia terceros**: el cliente HTTP que llama a servicios externos no lleva el interceptor de autenticación.

### Plataforma

24. **`android:exported="false"`** en todo componente salvo la actividad de entrada y los que deban recibir intents externos.
25. **Permisos mínimos**: `INTERNET` y, solo si se usan, `POST_NOTIFICATIONS` (pedido en contexto) y `USE_BIOMETRIC`. Cualquier otro se justifica.
26. **Enlaces profundos verificados** (App Links con `autoVerify`) para flujos como verificación de correo o recuperación de contraseña; los parámetros recibidos se validan y nunca disparan una acción sensible sin sesión.
27. **Contenido remoto** (términos, ayuda): mostrarlo como texto. Si se usa `WebView`, con JavaScript desactivado y sin acceso a archivos.

### Compilación y publicación

28. **Release con R8**: reducción, ofuscación y recursos reducidos activados; `debuggable` desactivado.
29. **Reglas de R8 mínimas y específicas.** No excluir paquetes enteros de la ofuscación.
30. **Verificación de dependencias de Gradle** activa (`gradle/verification-metadata.xml`): un binario alterado en un repositorio no entra en la compilación.
31. **Atender los avisos del SDK Index** de Google Play sobre librerías con vulnerabilidades o políticas incumplidas.
32. **Firma gestionada por Play App Signing**; la clave de subida fuera del repositorio.

### Lo que no se hace

- Ofuscar no protege un secreto: no se confía en R8 para esconder nada.
- No hay detección de root ni decisiones de seguridad locales: el backend valida todo. Si más adelante hace falta atestación, se usa Play Integrity con el veredicto **verificado en el backend**.
- No se implementa criptografía propia: solo las primitivas de la plataforma.

## Antes de publicar

- Revisar las políticas de la tienda para la categoría de la app (pagos, datos personales, contenido restringido) y los requisitos legales del país donde opera.
- Completar la declaración de seguridad de datos con lo que la app realmente recopila.
- Asegurar que la política de privacidad y los términos son accesibles sin iniciar sesión.

## Auditoría

```bash
python .claude/skills/android-security/scripts/audit_security.py <carpeta-del-proyecto-android>
```

Revisa manifiestos, configuración de red, código Kotlin, archivos Gradle y reglas de R8 en busca de: tráfico en claro, componentes exportados, copias de seguridad sin reglas, llaves secretas incrustadas, registros con datos sensibles, validación TLS desactivada, release sin R8 y falta de verificación de dependencias. Sale con código 1 si hay errores; `--strict` trata los avisos como errores. Es heurístico y no sustituye una revisión.

Reconoce R8 tanto con `isMinifyEnabled = true` como con el DSL de AGP 9.3+ (`optimization { enable = true }`), y cuando el módulo de aplicación aplica un plugin de convención busca el bloque `release` en `build-logic/**/*.kt`. Las copias de seguridad solo se exigen en el manifiesto de `src/main` (los de flavor se fusionan sobre él). Excluye las carpetas `unityLibrary/` (módulo generado por Unity) y `fixtures/` (entradas de prueba de los scripts).

## Lista de comprobación

- [ ] Ningún secreto en el código ni en el repositorio; solo llaves públicas.
- [ ] Refresh token cifrado con Keystore; token de acceso en memoria.
- [ ] Huella ligada a la clave mediante `CryptoObject`; huella nueva obliga a contraseña.
- [ ] Datos del medio de pago sin guardar ni registrar; pantalla de pago con `FLAG_SECURE`.
- [ ] Sin datos personales en registros, notificaciones ni almacenamiento local.
- [ ] Solo HTTPS; sin validación TLS relajada.
- [ ] Componentes no exportados y permisos mínimos.
- [ ] Sesión excluida de las copias de seguridad.
- [ ] Release con R8, no depurable, con verificación de dependencias.
- [ ] `audit_security.py` sin errores.
