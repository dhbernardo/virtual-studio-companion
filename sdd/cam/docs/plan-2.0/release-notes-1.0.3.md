# GeoNote Cam 1.0.3 · notas de versión

> `versionName` 1.0.3 · `versionCode` 5 · fecha de corte: 2026-10-25 · specs 010 a 018.

## Resumen

GeoNote Cam 2.0 rediseña la app con la dirección visual «Expedición» y añade las funcionalidades decididas en
[`README.md`](README.md) (Q-01 a Q-17). Todo se publica en una sola versión, sin versión intermedia (Q-14). El propietario decidió el 2026-10-26 publicarla como **1.0.3** (no 2.x); incluye también el rediseño visual de las specs 019 a 022.

| Spec | Qué trae |
|------|----------|
| 010 | Design System 2.0: grafito + naranja señal, Archivo + IBM Plex Mono, componentes nuevos, tema claro y oscuro |
| 011 | Navegación tipada, preferencias de cámara v2, puertos de sensores y telemetría por feature |
| 012 | Formatos 4:3, 16:9, 1:1 y completo; vista previa fiel de la marca (misma spec de layout que el motor); calidad JPEG |
| 013 | Enfoque y exposición al tocar, bloqueo AE/AF, zoom con dial y gestos |
| 014 | Cuadrícula, nivel, temporizador, disparo con volumen, sonido y espejo de la cámara frontal |
| 015 | Plantillas, tamaño, colores, márgenes, logo, brújula, formatos de coordenadas (UTM incluido), fecha, unidades, proyecto, autor y contador |
| 016 | Ajustes en pestañas, perfiles de marca, notas rápidas con historial y fijadas, idioma de la app |
| 017 | Galería propia en rejilla por días, selección múltiple, compartir sin ubicación, mapa, copiar coordenadas, carpeta `DCIM/GeoNoteCam` |
| 018 | Estampar una foto existente (selector de fotos, datos de la foto o actuales), versión 1.0.3, privacidad e icono |

## Notas para las tiendas (≤ 500 caracteres)

- Español (`distribution/whatsnew/whatsnew-es-419`): 465 caracteres.
- Inglés (`distribution/whatsnew/whatsnew-en-US`): 441 caracteres.

El flujo `release-prod.yml` sube `distribution/whatsnew` a Google Play. En AppGallery las notas se pegan a mano en la consola
(el flujo `release-huawei.yml` no las sube).

## Cambios visibles para el usuario que conviene comunicar

- Las fotos nuevas se guardan en `DCIM/GeoNoteCam` (antes `DCIM/Camera`). Las fotos antiguas no se mueven.
- Compartir envía por defecto una copia sin ubicación; se puede desactivar en el diálogo o en Ajustes.
- En Android 8 y 9 se pide el permiso de almacenamiento al guardar en la carpeta propia.
- El idioma de la app se elige en Ajustes > General (Android 13+ usa el selector del sistema).

## Privacidad

[`docs/PRIVACY_POLICY.md`](../PRIVACY_POLICY.md) actualizada: sensores de orientación (brújula y nivel), importación con el selector
de fotos, logo guardado en el almacenamiento privado, copias para compartir sin ubicación, carpeta de guardado, perfiles y notas
locales y servicios de Huawei AppGallery Connect. Actualizar también la sección de seguridad de datos de Google Play y AppGallery.

## Icono

Vectores recoloreados en [`branding/`](branding/README.md), pendientes de copiar al submódulo de marca.

## Validación pendiente

Ver la lista consolidada en [`implementation-notes.md`](implementation-notes.md).
