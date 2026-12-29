# Formulario de seguridad de los datos de Google Play

Respuestas para la sección «Seguridad de los datos» de Play Console (Contenido de la app), sacadas de la política de
privacidad (`docs/privacidad/politica-de-privacidad.md`) y de `docs/firebase.md`. Si cambia lo que la app envía, se
cambian la política y este documento a la vez (006 D-16).

> **Preparado:** 2026-10-25, sobre la política del 24 de octubre de 2026.

## Preguntas generales

| Pregunta | Respuesta | Por qué |
|----------|-----------|---------|
| ¿La app recoge o comparte alguno de los tipos de datos de usuario requeridos? | **Sí** | Firebase Analytics (si el usuario lo activa), Crashlytics y Remote Config |
| ¿Todos los datos se cifran en tránsito? | **Sí** | Firebase solo usa HTTPS; la app no tiene más red (P8) |
| ¿Ofreces una forma de pedir que se borren los datos? | **No** | No hay cuentas: los datos no llevan nada que permita encontrar los de una persona («Tus datos» de la política). Se borran solos a los 2 meses (estadísticas) y a los 90 días (informes de fallos), y desactivar las estadísticas cambia el identificador |

## Tipos de datos

Lo que no aparece aquí **no se recoge**. En particular:

- **Fotos y vídeos:** no. La imagen se reconoce en el teléfono con el modelo que viene en la app y se borra al cerrar la selección.
- **Audio y grabaciones de voz:** no. La voz la reconoce el servicio de voz del sistema, no la app. Maki Simi no graba ni recibe el audio, solo el texto, que no sale del teléfono.
- **Mensajes, texto escrito y contenido del usuario:** no. Lo que se traduce, dicta o fotografía nunca va a la analítica ni a los informes.
- **Información personal (nombre, correo, teléfono), financiera, de salud, contactos, calendario o ubicación precisa:** no.
- **Historial, favoritos y progreso de la práctica:** no. Se guardan solo en el teléfono y no entran en las copias de seguridad de Android.

| Categoría de Play | Tipo de dato | ¿Se recoge? | ¿Se comparte? | ¿Opcional? | Finalidad | Notas |
|-------------------|--------------|-------------|---------------|------------|-----------|-------|
| Actividad en la app | Interacciones con la app | Sí | No | **Sí** (solo con «Compartir estadísticas de uso») | Estadísticas (Analytics) | Traducciones, señas, búsquedas, dictados, fotos reconocidas, historial, favoritos, práctica y ajustes, siempre sin contenido |
| Ubicación | Ubicación aproximada | Sí | No | **Sí** (solo con las estadísticas activadas) | Estadísticas (Analytics) | Google la deduce de la conexión para sus informes; la app no pide ningún permiso de ubicación |
| Información y rendimiento de la app | Registros de fallos | Sí | No | No (se envían siempre) | Estadísticas (Analytics) | Crashlytics: la traza del cierre o del error, nunca el texto |
| Información y rendimiento de la app | Diagnósticos | Sí | No | No | Estadísticas (Analytics) | Estado del teléfono en el fallo (memoria y espacio libres) |
| Dispositivo u otros identificadores | Dispositivo u otros identificadores | Sí | No | No | Estadísticas (Analytics) y Funcionalidad de la app | Identificador aleatorio de la instalación (Analytics, solo con las estadísticas), el de Crashlytics y el de Firebase Installations (Remote Config). Nunca el identificador publicitario |

**«¿Se comparte?» es No en todos los casos:** Google trata estos datos como proveedor de Firebase, por cuenta de Maki
Simi. Play no lo considera «compartir» cuando un proveedor de servicios trata los datos en nombre del desarrollador.

**«¿Se trata de forma efímera?»:** No, en todos. Los datos se conservan 2 meses (Analytics) y 90 días (Crashlytics).

## Otras secciones de Contenido de la app

- **Política de privacidad:** la URL del gist, la misma que `makisimi.prod.privacyPolicyUrl`.
- **Público objetivo y contenido:** mayores de 14 años; la app no está dirigida a niños (005 H-99). No marcar la app para niños ni para la política de Familias.
- **Anuncios:** la app **no** contiene anuncios.
- **ID de publicidad:** la app **no** usa el identificador publicitario. El manifiesto quita `AD_ID` (`docs/firebase.md`).
- **Acceso a la app:** no hace falta cuenta ni credenciales.
