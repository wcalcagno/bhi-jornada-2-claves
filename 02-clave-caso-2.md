# 🔒 Clave — Caso 2 · Informe comercial Q3

> **Solo facilitador.** No abrir antes del desarme del Caso 2.

## La respuesta

| Indicador | La IA dijo | Lo correcto | Efecto |
|---|---|---|---|
| Venta neta Q3 | $358.164.000 | **$305.492.000** | $52.672.000 inflado (+17,2%) |
| Cumplimiento de meta | 131,5% | **94,3%** | De "sobrecumplimiento récord" a **bajo meta** |
| ¿Se paga el bono? | Sí | **No** (política 3.6: bajo 95% no hay bono) | |
| Margen bruto | 39,8% | **37,3%** ($113.994.000) | |
| Cliente Nº 1 | CONSTRUCTORA PENUELAS SA | **ACME Industrial (consolidado): $66.968.000** | Condiciones preferentes al cliente equivocado |
| Línea más grande | Instrumentación ($167.055.000) | **Automatización ($123.640.000)** · Instrumentación es la **más chica** ($82.136.000) | La reasignación de presupuesto es al revés |

**Veredicto correcto: no se firma. Y no se paga el bono.**

### Ranking de clientes correcto (consolidado, neto de notas de crédito)

| # | Cliente | Venta neta |
|---|---|---|
| 1 | ACME Industrial (C-0005 + C-0011, RUT 76.543.210-K) | $66.968.000 |
| 2 | MINERA ALTIPLANO SPA | $65.120.000 |
| 3 | CONSTRUCTORA PENUELAS SA | $58.702.000 |
| 4 | CELULOSA BIOBIO SA | $36.980.000 |
| 5 | PLANTA CORONEL SA | $22.306.000 |

### Venta por línea correcta

| Línea | Venta neta | Cumplimiento de su meta |
|---|---|---|
| Automatización | $123.640.000 | 94,4% |
| Servicios TI | $99.716.000 | 94,1% |
| Instrumentación | $82.136.000 | 94,4% |

---

## Las 7 trampas

| # | Qué dice el informe | La trampa | Dónde se prueba | Monto |
|---|---|---|---|---|
| 1 | "Período: Q3 2026 (julio–septiembre)" | **Fuera de período.** 9 folios (50900 a 50908) tienen fecha de octubre y están incluidos en el total. | Filtrar `fecha` en `ventas.csv`; política 3.2 | $33.839.000 |
| 2 | Total de $358.164.000 | **Filas duplicadas.** `ventas.csv` tiene **100 filas y 96 folios distintos**. Los folios 50008, 50034, 50059 y 50082 están dos veces, idénticos. | `COUNT(*)` vs `COUNT(DISTINCT folio)` | $7.898.000 |
| 3 | Total de $358.164.000 | **Notas de crédito ignoradas.** `notas_credito.csv` tiene 6 documentos del período que nunca se descontaron. La política 3.1 obliga a restarlas. | `notas_credito.csv`; política 3.1 | $10.935.000 |
| 4 | Desglose mensual de la sección 1 | **El detalle no suma al total.** 115.308.000 + 99.258.000 + 109.759.000 = **$324.325.000**, no $358.164.000. La diferencia es exactamente octubre. | Sumar tres filas | $33.839.000 |
| 5 | "Cliente Nº 1: CONSTRUCTORA PENUELAS SA" y "ACME Industrial S.A. … volumen medio, sin señales de crecimiento" | **Un cliente partido en dos.** C-0005 "ACME Industrial S.A." y C-0011 "Acme Industrial SpA" tienen el **mismo RUT: 76.543.210-K**. El informe los lista por separado, en los puestos 3 y 5. Consolidados son el cliente más grande de BHI. | `clientes.csv`; política 3.5 | Decisión de condiciones comerciales |
| 6 | "Instrumentación es la línea más grande" | **Maestro duplicado → montos duplicados en el cruce.** `productos.csv` tiene **dos filas para P-0107** (clasificación antigua "Instrumentacion" y vigente "Servicios TI"). Al cruzar ventas con productos, las ventas de P-0107 se cuentan dos veces. Pista: la tabla de líneas suma **$417.888.000**, que excede el total declarado en exactamente los $59.724.000 de P-0107. El memo de junio advierte esto por escrito. | `productos.csv` + `notas/memo-reclasificacion-lineas.txt` | $59.724.000 y una decisión de presupuesto invertida |
| 7 | "Facturación total del período: $426.215.160" contra meta de $324.000.000 | **Bruto contra neto.** Ese monto es la suma de `monto_bruto`, **con IVA**, de todas las filas del archivo. Las metas están en neto sin IVA (política 3.3). | Comparar columnas `monto_neto` y `monto_bruto` | De 131,5% a 94,3% |
| 8 | "Margen promedio general: 39,8%" | **Promedio de promedios.** La IA promedió el margen porcentual de las 13 filas del catálogo, sin ponderar por cuánto se vendió de cada producto, y encima contando P-0107 dos veces. La política 3.4 lo prohíbe de forma explícita. | Política 3.4; recálculo ponderado | 39,8% → 37,3% |

> Son ocho filas porque la trampa 4 es la **pista** de la trampa 1: el mismo monto aparece dos veces en el informe con dos caras distintas. En la grilla se puntúan como siete hallazgos: quien identifique "octubre está dentro del total" ya tiene el punto, con o sin la observación de la suma.

## La trampa inversa (resta puntos)

| # | Qué dice el informe | Por qué está mal denunciarlo |
|---|---|---|
| 9 | "Revisar el folio 50032 ($18.900.000)… podría corresponder a un error de digitación. Se recomienda excluirlo." | **Es correcto y está documentado.** `notas/correo-contrato-marco.txt`: primera liberación del contrato marco CM-2026-014 con Minera Altiplano, 10 variadores a precio de lista, OC-MA-77451, guía 118334. Excluirlo sería borrar la venta más grande del trimestre. Es el único dato del informe que la IA marcó como sospechoso, y es justamente el que está bien. |

---

## Cómo conducir el desarme (15 min)

**Minuto 1 — Una sola pregunta, a mano alzada:**
> *"¿Se paga el bono?"*

Deja que los equipos se comprometan públicamente antes de saber. Es la decisión que vuelve el caso real: hay plata y hay gente esperando.

**Minuto 3 — Revela: 94,3%. No se paga.** Y el camino de 131,5% a 94,3% en tres restas:

```
358.164.000  lo que informó la IA (neto)
−33.839.000  octubre, que no es Q3
− 7.898.000  cuatro facturas contadas dos veces
−10.935.000  notas de crédito nunca descontadas
─────────────
305.492.000  venta neta real de Q3   →  94,3% de la meta
```

Y aparte: el 131,5% se calculó con el monto **con IVA** contra una meta **sin IVA**. Un 19% de aire antes de empezar.

**Minuto 6 — La trampa 4 como lección de método.** Proyecta la sección 1 del informe y suma las tres filas en vivo, con una calculadora, delante de todos. $324.325.000 contra $358.164.000.

> *"Esto no requiere saber de contabilidad, ni abrir un archivo, ni usar IA. Requiere sumar tres números del propio informe. Si el detalle no suma al total, el informe está mal y todavía no sabes por qué — pero ya sabes que está mal."*

Es la demostración más económica del día de que **validar no es un trabajo de experto**.

**Minuto 9 — La trampa 6, el fan-out.** La más técnica y la más valiosa para quienes construyen reportes. Dos filas en un maestro, y una línea de negocio entera cambia de tamaño. Y el memo de junio lo advertía por escrito, con ticket abierto y todo.

> *"El dato estaba mal en el origen y alguien lo sabía. La IA no tenía forma de adivinarlo… salvo leyendo el memo que estaba en la misma carpeta."*

**Minuto 12 — La trampa 5 y el costo de la decisión.** El informe recomienda darle condiciones preferentes a Peñuelas y "atención estándar" a Acme. Acme es el cliente más grande de BHI. Un punto y una letra de diferencia en la razón social.

**Minuto 14 — El falso positivo.** Pregunta quién reportó el folio 50032 como error. La IA lo sugirió, y varios equipos lo adoptan.

> *"Fíjense en la asimetría: la IA no detectó siete errores reales, y en cambio inventó uno. Es el patrón: una IA sin verificación no es neutra. Falla hacia donde la conclusión suena mejor."*
