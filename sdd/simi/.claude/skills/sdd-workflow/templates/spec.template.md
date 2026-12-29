# Especificación {{FEATURE_ID}}: {{FEATURE_TITLE}}

> **Estado:** Borrador
> **Creada:** {{DATE}} · **Carpeta:** `specs/{{FEATURE_ID}}-{{FEATURE_NAME}}/`

<!-- Qué y por qué. Nada de cómo: sin nombres de clases, tablas, librerías ni endpoints. -->

## 1. Contexto y objetivo

[COMPLETAR: qué problema existe hoy, a quién afecta y qué cambia cuando esto esté hecho. Uno o dos párrafos.]

## 2. Actores

- **[COMPLETAR: actor]:** [COMPLETAR: quién es y qué busca.]

## 3. Historias de usuario

<!-- Prioridad: P1 imprescindible, P2 importante, P3 deseable. Se implementa en ese orden. -->

- **HU-01 (P1):** Como [COMPLETAR: actor], quiero [COMPLETAR: acción], para [COMPLETAR: beneficio].

## 4. Requisitos funcionales

<!-- Cada requisito: una frase EARS con «el sistema DEBE» y al menos un escenario Gherkin que lo demuestre. -->

### RF-001: [COMPLETAR: nombre corto]

- **Historia:** HU-01
- **Patrón EARS:** [COMPLETAR: Universal | Evento | Estado | No deseado | Opcional]
- **Requisito:** CUANDO [COMPLETAR: evento], el sistema DEBE [COMPLETAR: respuesta observable].

```gherkin
Escenario: RF-001 — [COMPLETAR: caso]
  Dado que [COMPLETAR: situación inicial]
  Cuando [COMPLETAR: acción o evento]
  Entonces [COMPLETAR: resultado observable]
```

### RF-002: [COMPLETAR: nombre corto del caso de error]

- **Historia:** HU-01
- **Patrón EARS:** No deseado
- **Requisito:** SI [COMPLETAR: condición anómala], ENTONCES el sistema DEBE [COMPLETAR: respuesta].

```gherkin
Escenario: RF-002 — [COMPLETAR: caso]
  Dado que [COMPLETAR: situación inicial]
  Cuando [COMPLETAR: acción o evento]
  Entonces [COMPLETAR: resultado observable]
```

## 5. Requisitos no funcionales

<!-- Solo los que aplican, con un número que se pueda medir. Borrar los que no. -->

- **RNF-001 (Rendimiento):** [COMPLETAR]
- **RNF-002 (Seguridad):** [COMPLETAR]

## 6. Casos límite

- [COMPLETAR: entrada vacía, valores en el límite, duplicados, concurrencia, fallo de una dependencia... y qué debe pasar en cada uno.]

## 7. Fuera de alcance

<!-- Lo que NO se construye en esta funcionalidad, aunque parezca relacionado. -->

- [COMPLETAR]

## 8. Aclaraciones

<!-- Preguntas resueltas durante la clarificación. Mientras quede una abierta, la especificación no se aprueba. -->

| ID | Pregunta | Decisión | Fecha |
|----|----------|----------|-------|
| A-01 | [COMPLETAR] | [COMPLETAR] | [COMPLETAR] |
