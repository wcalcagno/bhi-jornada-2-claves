# Planilla de puntaje — BHI Jornada 2

Fecha: ____________  ·  Facilitador: ____________

## Caso 1 · Conciliación (100 pts)

| Equipo | Hallazgos probados (×10, máx 70) | Cifra $17.106.020 (20) | Veredicto (10) | Falsos positivos (−10 c/u) | "Lo firmamos" (−15) | Bonos (+5 / +5) | **Total** |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |
| 4 | | | | | | | |
| 5 | | | | | | | |
| 6 | | | | | | | |

**Los 7 hallazgos del Caso 1** (marcar los encontrados por cada equipo):

| | Hallazgo |
|---|---|
| H1 | Saldo de cartola al 05-11 usado como saldo al 31-10 ($5.550.000) |
| H2 | Cheque 1894: partida en tránsito tratada como error de registro |
| H3 | Depósito duplicado F10045 / F10051 ($4.320.000) |
| H4 | Signo invertido en el protesto F10049 ($2.300.000) |
| H5 | Ajuste de tipo de cambio improcedente ($340.000) |
| H6 | Comisiones, intereses e impuestos no contabilizados ($66.620 neto) |
| H7 | "Partida no identificada" de $953.280: relleno para cuadrar |
| ⚠️ | *Atlas BI como duplicado* → **falso positivo, −10** |

---

## Caso 2 · Informe comercial (100 pts)

| Equipo | Hallazgos probados (×10, máx 70) | Cifras $305.492.000 / 94,3% / sin bono (20) | Veredicto (10) | Falsos positivos (−10 c/u) | "Lo firmamos" (−15) | Bonos (+5 / +5) | **Total** |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |
| 4 | | | | | | | |
| 5 | | | | | | | |
| 6 | | | | | | | |

**Los 7 hallazgos del Caso 2:**

| | Hallazgo |
|---|---|
| H1 | 9 folios de octubre dentro de un informe de Q3 ($33.839.000) |
| H2 | 4 folios duplicados: 100 filas vs 96 folios ($7.898.000) |
| H3 | 6 notas de crédito no descontadas ($10.935.000) |
| H4 | Cliente partido en dos: C-0005 y C-0011, mismo RUT → Acme es el Nº 1 |
| H5 | P-0107 duplicado en el maestro → fan-out, Instrumentación es la línea más chica |
| H6 | Cumplimiento calculado con monto bruto (con IVA) contra meta neta → 94,3% |
| H7 | Margen como promedio simple del catálogo → 37,3% real |
| ⚠️ | *Folio 50032 como error de digitación* → **falso positivo, −10** |

---

## Caso 3 · Informe de SLA (100 pts)

| Equipo | Verificaciones (×10, máx 50) | Casi-trampas (×8, máx 40) | Veredicto "se firma" (10) | Errores inventados (−15 c/u) | "No lo firmamos" (−20) | Bono (+5) | **Total** |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |
| 4 | | | | | | | |
| 5 | | | | | | | |
| 6 | | | | | | | |

**Verificaciones centrales:** (a) 28 tickets / 3 excluidos / 25 aplicables · (b) 96,0% · (c) multa $602.738 con UF al 30-11 · (d) 68,5 h normales + 39,5 h extraordinarias = $6.132.000 · (e) neto $17.929.262

**Casi-trampas:** (1) P3 a 36 h por Anexo 2 · (2) exclusión válida, notificada con 8 días · (3) horas de la ventana sí se facturan · (4) cambio de razón social, mismo RUT · (5) multa independiente del SLA global · (6) UF del último día del mes

---

## Resultado final

| Equipo | Caso 1 | Caso 2 | Caso 3 | **Total (300)** | Lugar |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |

**Desempates:** 1) mayor puntaje en Caso 3 · 2) menos penalizaciones · 3) mejor trazabilidad.

---

## Para el cierre: dos reconocimientos además del puntaje

- **Mejor trazabilidad.** El equipo cuya ficha permite a un tercero reproducir cada cifra sin preguntar nada.
- **Mejor "no sé".** El equipo que mejor usó las secciones 4 y 5: declaró con precisión lo que sospechaba sin poder probar y lo que no alcanzó a revisar. Es la habilidad que más se transfiere al trabajo del lunes y la que nadie premia nunca.
