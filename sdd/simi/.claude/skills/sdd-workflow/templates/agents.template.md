# [COMPLETAR: nombre del proyecto]

[COMPLETAR: una o dos frases: qué es y para quién.]

## Stack

- [COMPLETAR: lenguaje y versión]
- [COMPLETAR: framework principal]
- [COMPLETAR: base de datos / servicios]
- [COMPLETAR: gestor de paquetes]

## Comandos

- Instalar: `[COMPLETAR]`
- Ejecutar en desarrollo: `[COMPLETAR]`
- Pruebas: `[COMPLETAR]`
- Una sola prueba: `[COMPLETAR]`
- Lint y tipos: `[COMPLETAR]`
- Compilar: `[COMPLETAR]`

## Flujo de trabajo

- Las leyes del proyecto están en `docs/constitution.md`. Léela antes de proponer un diseño.
- Todo cambio de comportamiento, contrato, datos o reglas de negocio parte de una especificación en `specs/NNN-nombre/` (`spec.md`, `plan.md`, `tasks.md`).
- Si cambia un requisito, primero se actualiza `spec.md`; después, el código.
- Solo los cambios cosméticos o internos de un archivo pueden hacerse sin especificación.

## Límites

- NUNCA [COMPLETAR: archivos o carpetas que no se tocan a mano, p. ej. código generado o migraciones aplicadas].
- NUNCA incluyas secretos, credenciales ni archivos `.env` en un commit.
- NUNCA añadas una dependencia que no figure en el stack de la constitución sin pedirlo.
- [COMPLETAR: otro límite propio del proyecto]

## Convenciones

- [COMPLETAR: solo lo que no se deduce leyendo el código ni lo impone ya el linter.]
- [COMPLETAR: para el detalle de un tema, enlazar: «Para X, ver `docs/X.md`».]

## Antes de terminar una tarea

1. Las pruebas pasan: `[COMPLETAR]`.
2. El lint y los tipos pasan: `[COMPLETAR]`.
3. Si trabajas sobre una especificación, la tarea cumple su «Hecho cuando» y queda marcada en `tasks.md`.
