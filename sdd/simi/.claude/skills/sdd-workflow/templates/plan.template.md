# Plan técnico {{FEATURE_ID}}: {{FEATURE_TITLE}}

> **Estado:** Borrador
> **Especificación:** [spec.md](spec.md) · **Constitución:** `docs/constitution.md`

<!-- Cómo se construye lo que pide spec.md. Sin código de producción: solo diseño y contratos. -->

<!-- OPCIONAL: solo si la constitución declara «## Proyectos» (ver references/08-monorepo.md).
     Añadir entonces, sin numerar y antes de la sección 1:

## Proyectos afectados

| Proyecto | Qué cambia en él |
|----------|------------------|
| nombre-del-proyecto | ... |

Si afecta a más de uno, añadir también «## Contratos entre proyectos» (lo que uno expone y otro consume,
escrito una sola vez), dividir la sección 3 en una subsección «### nombre-del-proyecto» por proyecto
y poner una columna «Proyecto» en la tabla de trazabilidad.
-->

## 1. Resumen del enfoque

[COMPLETAR: en un párrafo, la idea central de la solución.]

## 2. Componentes existentes a reutilizar

<!-- Resultado de inspeccionar el código actual. Si el proyecto está vacío, decirlo. -->

| Componente existente | Ubicación | Para qué se usa aquí |
|----------------------|-----------|----------------------|
| [COMPLETAR] | `[COMPLETAR]` | [COMPLETAR] |

## 3. Diseño

```text
[COMPLETAR: árbol de archivos y módulos que se crean o modifican, marcando (nuevo) o (modificado)]
```

[COMPLETAR: responsabilidad de cada pieza y cómo se relacionan.]

## 4. Trazabilidad

| Requisito | Componentes que lo implementan | Prueba que lo demuestra |
|-----------|--------------------------------|-------------------------|
| RF-001 | `[COMPLETAR]` | `[COMPLETAR]` |
| RF-002 | `[COMPLETAR]` | `[COMPLETAR]` |

## 5. Contratos

<!-- Interfaces, firmas, formas de petición y respuesta, eventos. En el lenguaje del proyecto, sin implementación. -->

```text
[COMPLETAR]
```

## 6. Modelo de datos

[COMPLETAR: entidades, campos, restricciones, índices y migraciones necesarias. «Sin cambios» si no aplica.]

## 7. Decisiones

### D-01: [COMPLETAR: título]

- **Elegido:** [COMPLETAR]
- **Descartado:** [COMPLETAR: alternativa y por qué no]
- **Motivo:** [COMPLETAR]

## 8. Riesgos

| Riesgo | Impacto | Mitigación |
|--------|---------|------------|
| [COMPLETAR] | [COMPLETAR] | [COMPLETAR] |

## 9. Estrategia de pruebas

- **Unitarias:** [COMPLETAR: qué se prueba y con qué comando.]
- **Integración:** [COMPLETAR]
- **De extremo a extremo:** [COMPLETAR: o «no aplica» con motivo.]

## 10. Cumplimiento de la constitución

| Principio | Cómo lo cumple este plan |
|-----------|--------------------------|
| P1 | [COMPLETAR] |
| P2 | [COMPLETAR] |

## 11. Auditoría de consistencia

<!-- La rellena la auditoría (puerta 2). El plan no se aprueba sin «APROBADA». -->

**Resultado:** PENDIENTE
**Fecha:** —

| Comprobación | Resultado | Observaciones |
|--------------|-----------|---------------|
| Cada requisito de spec.md tiene diseño y prueba | — | |
| Nada del plan excede el alcance de spec.md | — | |
| Ningún principio de la constitución se incumple | — | |
| El stack usado está autorizado | — | |
| Se reutiliza lo existente; no hay abstracciones duplicadas | — | |
| Cada caso límite y cada RNF tiene respuesta | — | |
