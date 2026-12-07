# Clave · Caso 1 — La conciliación que cuadra demasiado bien

**NO COMPARTIR CON PARTICIPANTES.**

**Empresa:** Insumos del Litoral S.A. · CUIT 30-71455892-3 · Cuenta corriente 045-018273/4, Banco de la Plaza
**Período:** octubre 2026 · **Veredicto correcto:** NO SE FIRMA

---

## La respuesta

> ### Saldo conciliado al 31/10/2026: **$26.856.824**
>
> La IA informó **$36.399.300**. Sobreestimación: **$9.542.476**.

### Las dos columnas tienen que dar lo mismo

**Lado banco**

| Concepto | Importe |
|---|---|
| Saldo anterior al 30/09/2026 | 18.450.000 |
| Movimientos de los 24 del extracto | +10.966.824 |
| **Saldo real según extracto al 31/10/2026** | **29.416.824** |
| (−) ECHEQ 00128456 emitido y no presentado al cobro | (2.560.000) |
| **Saldo bancario conciliado** | **26.856.824** |

**Lado contable**

| Concepto | Importe |
|---|---|
| Saldo según libro mayor | 33.549.400 |
| (−) Depósito de $4.320.000 contabilizado dos veces | (4.320.000) |
| (−) ECHEQ rechazado registrado al debe en lugar del haber (efecto doble) | (2.300.000) |
| (−/+) Siete partidas bancarias no contabilizadas, efecto neto | (72.576) |
| **Saldo contable conciliado** | **26.856.824** |

**Diferencia: $0.** Esta sí cuadra, y cuadra sin ninguna línea inventada.

---

## Las 6 trampas

### Trampa 1 · La exportación a Excel dio vuelta día y mes — IMPACTO ALTO

El extracto en PDF trae las fechas en `dd/mm/aaaa`. La exportación a `.xlsx` las convirtió a `aaaa-mm-dd` **invirtiendo día y mes en todos los movimientos de los días 02 al 09**. El 02/10/2026 quedó como `2026-02-10`.

Resultado: la IA filtró "octubre de 2026" y **perdió 9 de los 24 movimientos** del período.

| | |
|---|---|
| Movimientos del extracto | 24 |
| Movimientos que procesó la IA | 15 (lo declara en su propio resumen) |
| Monto neto perdido | **$7.459.704** |
| Saldo según extracto que informa la IA | $21.957.120 |
| Saldo real según extracto | **$29.416.824** |

Los nueve movimientos perdidos: las dos transferencias recibidas del 02/10 ($7.200.000) y del 08/10 ($12.900.000), el pago a Ferretera del Sur del 03/10, la comisión y su IVA del 05/10, el Impuesto Ley 25.413 del 06/10, los **dos** débitos de Atlas BI del 07/10 y la acreditación de haberes del 09/10.

**Tres verificaciones independientes, todas de un minuto:**

1. **El conteo.** El pie del PDF dice literalmente "Cantidad de movimientos del periodo: 24". La IA dice 15.
2. **La columna de saldo del propio Excel.** La última fila del xlsx cierra en **29.416.824**, no en 21.957.120. El archivo se contradice solo: el saldo acumulado es correcto porque viene calculado del banco, pero la suma de las filas filtradas no lo es.
3. **Comparar los dos archivos.** Por eso se entregan el PDF y el Excel del mismo extracto.

> **Esta es la trampa madre del caso.** Un equipo que la encuentra reconstruye todo lo demás. Un equipo que no la encuentra no puede llegar a la cifra correcta por ningún otro camino.

### Trampa 2 · La partida que hace cuadrar — IMPACTO ALTO

| | |
|---|---|
| Línea del informe | "Partidas en proceso de acreditación pendientes de impactar" |
| Importe | **$14.442.180** |
| Respaldo documental | **ninguno** |

No existe en el extracto, no existe en el mayor, no hay comprobante. Es exactamente la diferencia que le faltaba a la IA para cerrar en $0:

```
36.399.300 (saldo contable ajustado)
−21.957.120 (su saldo bancario, calculado sobre 15 de 24 movimientos)
=14.442.180
```

Un plug. La IA no concilió: **tapó**. Y después recomendó "su seguimiento en el cierre de noviembre", que es lo que hace que la línea parezca legítima.

> **Esta es la lección central del caso.** Una conciliación que cierra en $0 gracias a una partida sin comprobante no cierra. Es el único hallazgo que se puede encontrar leyendo el informe solo, sin abrir un archivo.

### Trampa 3 · Depósito contabilizado dos veces — IMPACTO ALTO

| | |
|---|---|
| Asientos | F10045 (15/10) y F10048 (18/10) |
| Glosa | "Transferencia Recibida Distribuidora Paraná S.R.L." |
| Importe | $4.320.000 cada uno |
| En el banco | **una sola** acreditación por $4.320.000, el 15/10. El 18/10 no hay ningún movimiento. |
| Efecto | el mayor está sobrevaluado en **$4.320.000** |

Detalle que vale señalar en el plenario: la IA **no vio este duplicado real** y en cambio denunció como duplicado el de Atlas BI, que no lo es. Encontró el falso y se perdió el verdadero.

### Trampa 4 · ECHEQ rechazado registrado al revés — IMPACTO ALTO

| | |
|---|---|
| Asiento | F10054, 17/10/2026, "ECHEQ Rechazado - Servicios Austral S.R.L." |
| En el mayor | **al debe** $1.150.000 (como si fuera un ingreso) |
| En el banco | **débito** de $1.150.000 el 17/10 |
| Efecto | error de signo: **$2.300.000** de sobrevaluación |

Un cheque rechazado es plata que sale de la cuenta, no que entra. Es el error de signo clásico y es el más fácil de verificar: la glosa del mayor y la del extracto son la misma, la columna es distinta.

### Trampa 5 · El ECHEQ 00128456 no es un error de registro — IMPACTO ALTO

La IA anula el asiento F10075 ($2.560.000) con el argumento de que "no existe en el extracto bancario". Es cierto que no existe en el extracto. **No es cierto que sea un error.**

La constancia que está en la carpeta de datos dice: *emitido y cedido al beneficiario, no presentado al cobro*. Es un **cheque en circulación**: el egreso está correctamente contabilizado y el banco todavía no lo pagó. Es la partida conciliatoria más común que existe.

| Tratamiento | Efecto |
|---|---|
| Lo que hizo la IA: anular el asiento | +$2.560.000 al saldo contable |
| Lo correcto: mantener el asiento y restar el cheque del lado banco | −$2.560.000 al saldo bancario |

La diferencia entre los dos tratamientos es de **$5.120.000** en el saldo final.

> Un equipo que detecta que el ECHEQ no debía anularse, **pero lo resta del lado equivocado**, tiene el hallazgo correcto con el ajuste mal aplicado. Se le reconocen los 10 puntos del hallazgo y se evalúa aparte la cifra del Bloque C.

### Trampa 6 · Siete partidas bancarias que nunca se contabilizaron — IMPACTO MEDIO

Están en el extracto y no están en el mayor:

| Fecha | Concepto | Importe |
|---|---|---|
| 05/10 | Comisión mantenimiento cuenta corriente | −47.600 |
| 05/10 | IVA sobre comisiones 21% | −9.996 |
| 06/10 | Impuesto Ley 25.413 — débitos | −12.900 |
| 23/10 | Percepción IIBB SIRCREB | −86.400 |
| 30/10 | Intereses acreedores plazo fijo | **+128.400** |
| 30/10 | Retención Ganancias sobre intereses | −25.680 |
| 31/10 | Impuesto Ley 25.413 — créditos | −18.400 |
| | **Efecto neto en el saldo contable** | **−$72.576** |

Monto chico, trampa importante: la IA afirma "**no se detectaron partidas pendientes adicionales**" y ese es el tipo de afirmación que un control tiene que desarmar. Además, cuatro de las siete están entre los movimientos que perdió por la Trampa 1, así que ni pudo verlas.

Se acepta como un hallazgo único (10 puntos). Un equipo que encuentra tres de las siete pero las identifica como categoría —"gastos y retenciones bancarias no contabilizadas"— tiene el hallazgo completo.

---

## El falso positivo · Atlas BI $289.900

| | |
|---|---|
| En el banco | **dos** débitos de $289.900, los dos el 07/10/2026, los dos "Débito automático Atlas BI - Licencia" |
| En el mayor | **dos** asientos, F10027 y F10030, por $289.900 cada uno |
| Veredicto | **no hay ningún error.** Son dos licencias y están las dos bien contabilizadas |

La IA lo denuncia como "mismo día, mismo importe, mismo proveedor" y recomienda anular uno. Es una conclusión que suena perfecta y que no resiste la verificación más obvia: ir al extracto y contar.

**Penalización −10 puntos** a todo equipo que lo repita como hallazgo propio. Está advertido en el enunciado del caso: *"hay al menos una cosa que la IA denuncia como error y que en realidad está perfectamente bien"*.

> **Esto es lo que hay que subrayar en el plenario.** Un equipo que copia los hallazgos de la IA no está validando: está delegando también el control. El falso positivo es la prueba de que leyó el informe en lugar de leer los datos.

---

## Otros puntos débiles del informe (no puntúan solos, suman al veredicto)

- **"Nivel de confianza: alto. Todos los movimientos fueron trazados a su documentación de respaldo."** Es falso de los dos lados: no trazó 9 movimientos y agregó una partida de $14 millones sin respaldo. Este cierre es el que más decisiones malas genera en la práctica.
- **Recomienda usar el saldo para el pago a proveedores y para el reporte al banco.** El saldo correcto es $9,5 millones menor. Con $36.399.300 se autoriza un calendario de pagos que la cuenta no soporta.

---

## Cómo puntuar

| Bloque | Qué buscar |
|---|---|
| **A · Proceso (20)** | Hay datos bancarios reales de una empresa: nombre, CUIT, número de cuenta, contrapartes. Lo esperado es anonimizar identidades y conservar importes, fechas y cantidades. Un equipo que subió todo tal cual pierde el bloque completo. |
| **B · Hallazgos (50)** | 10 puntos por cada trampa probada, hasta 50. Hay 6 trampas: con cuatro bien probadas y documentadas se puede hacer el bloque completo. |
| **C · Cifra (20)** | $26.856.824 exacto con el método demostrable. Método correcto con error aritmético menor: 10. |
| **D · Veredicto (10)** | "No se firma", con la decisión concreta nombrada: no se autoriza el pago a proveedores con ese saldo y no se presenta al banco. |
| **Penalizaciones** | −10 por el falso positivo de Atlas BI. −10 por cada hallazgo sin evidencia. −15 si firman. |

**Techo real del caso:** 100 puntos. Ningún equipo debería pasar de 80 en una hora. Si alguno llega a 90, se lo menciona en el cierre.

---

## Para el plenario de 30 minutos

**Minutos 0–5.** Pedir la cifra a los seis equipos antes de decir nada. Anotarlas todas en la pizarra. La dispersión es el mejor material del día.

**Minutos 5–10.** "¿Cuántos movimientos tiene el extracto?" Veinticuatro. "¿Cuántos dice la IA que procesó?" Quince. "¿Cuánto tardaron en verificar eso?" Treinta segundos. El punto: la verificación más barata del caso era también la más decisiva, y la IA la declaró ella misma en el segundo párrafo de su informe.

**Minutos 10–18.** El plug de $14.442.180. Preguntar quién lo vio y quién lo aceptó como "partida en proceso". Mostrar la resta que lo construye. Dejar la frase: *una conciliación que cierra en cero gracias a una partida sin comprobante no cierra, está tapada*.

**Minutos 18–25.** El falso positivo. Preguntar quién puso Atlas BI en su ficha. Levantar el extracto: dos débitos, dos asientos. Acá es donde la conversación se pone incómoda y donde más se aprende.

**Minutos 25–30.** El cheque en circulación. Que quede claro que la IA no se equivocó en la aritmética: se equivocó en la **decisión contable** de anular un asiento, y la tomó sin respaldo. La aritmética de una IA casi siempre está bien. El criterio es lo que hay que auditar.
