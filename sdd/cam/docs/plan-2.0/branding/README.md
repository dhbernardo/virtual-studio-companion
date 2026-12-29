# Icono de GeoNote Cam 2.0 · paleta Expedición

Entrega de la spec 018 (RF-011, decisión Q-17 y aclaración A-03). Los recursos de marca de producción viven en el submódulo
`app/src/prod/res` (repositorio `geonotecam-branding`), al que esta sesión no tiene acceso; por eso los vectores se entregan aquí
listos para copiar.

![Vista previa: color y monocromo](preview.png)

## Archivos

| Archivo | Capa | Destino en el submódulo |
|---------|------|-------------------------|
| `ic_launcher_background.xml` | Fondo grafito `#0F1214` | `drawable/ic_launcher_background.xml` |
| `ic_launcher_foreground.xml` | Pin con lente | `drawable/ic_launcher_foreground.xml` (sustituye al actual) |
| `ic_launcher_monochrome.xml` | Monocromo (iconos temáticos, Android 13+) | `drawable/ic_launcher_monochrome.xml` |

Colores: pin `#FF7A1A` (naranja señal), bisel `#262C31`, anillo de la lente `#FF7A1A`, pupila `#0F1214`, retícula blanca y punto de
flash `#5FB6FF`. Todo el dibujo cabe en la zona segura de 66 dp (círculo punteado de la vista previa).

## Pasos en local

1. En el submódulo: copiar los tres XML a `app/src/prod/res/drawable/`.
2. Actualizar `app/src/prod/res/mipmap-anydpi-v26/ic_launcher.xml` e `ic_launcher_round.xml`:

   ```xml
   <adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
       <background android:drawable="@drawable/ic_launcher_background" />
       <foreground android:drawable="@drawable/ic_launcher_foreground" />
       <monochrome android:drawable="@drawable/ic_launcher_monochrome" />
   </adaptive-icon>
   ```

   Si el submódulo define `@color/ic_launcher_background`, cambiarlo a `#0F1214` o quitarlo.
3. Regenerar los `mipmap-*/ic_launcher*.webp` heredados (Android 7 y anteriores no aplican: `minSdk` 26, pero algunos lanzadores
   los usan) con *Image Asset Studio* a partir del primer plano y el fondo nuevos.
4. Icono de tienda 512×512 y gráfico 1024×500: exportar desde la vista previa con las capturas de la interfaz 2.0 (fuera de alcance
   de la spec; se generan desde la app instalada).
5. Commit en `geonotecam-branding` y actualizar el puntero del submódulo en este repositorio.
6. Comprobar en el lanzador (claro, oscuro e icono temático) que el pin naranja se ve sobre grafito y que nada queda recortado
   por las máscaras circular, cuadrada y de gota.

Los sabores `dev` y `qa` conservan su icono propio (`app/src/main/res`).
