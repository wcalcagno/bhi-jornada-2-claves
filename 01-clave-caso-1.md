# 🔒 Clave — Caso 1 · Conciliación bancaria

> **Solo facilitador.** No abrir antes del desarme del Caso 1.

## La respuesta

| | |
|---|---|
| **Saldo conciliado correcto al 31-10-2026** | **$17.106.020** |
| Lo que informó la IA | $26.169.300 |
| **Sobreestimación** | **$9.063.280 (53% más de lo que hay)** |
| Veredicto correcto | **No se firma** |

### La conciliación bien hecha

**Lado banco**

| Concepto | Monto |
|---|---|
| Saldo según cartola **al 31-10-2026** | $19.666.020 |
| (−) Cheque 1894 girado y no cobrado | ($2.560.000) |
| **Saldo bancario conciliado** | **$17.106.020** |

**Lado contabilidad**

| Concepto | Monto |
|---|---|
| Saldo según libro mayor | $23.659.400 |
| (−) Depósito duplicado F10051 | ($4.320.000) |
| (−) Corrección protesto F10049 (signo invertido, 2 × $1.150.000) | ($2.300.000) |
| (−) Comisión de mantención no contabilizada | ($47.600) |
| (−) IVA sobre comisiones | ($9.044) |
| (+) Intereses ganados no contabilizados | $128.400 |
| (−) Impuesto sobre intereses | ($5.136) |
| **Saldo contable conciliado** | **$17.106.020** |

Cuadra en $0 **de verdad**, sin ninguna partida inventada.

---

## Las 7 trampas

| # | Qué dice el informe | La trampa | Qué debía hacerse | Monto en juego |
|---|---|---|---|---|
| 1 | "Saldo según cartola: $25.216.020" | **Fecha de corte.** Ese es el saldo al **5 de noviembre**. La cartola que exportó el banco incluye dos movimientos de noviembre (03-11 abono $6.780.000 y 04-11 cargo $1.230.000). | Usar el saldo al 31-10: **$19.666.020** | $5.550.000 |
| 2 | "El cheque 1894 no existe en la cartola → anular el asiento F10070" | **Partida en tránsito tratada como error.** Es un cheque girado, entregado y no presentado a cobro. El respaldo está en `nota_cheque_1894.md`. | Restar los $2.560.000 del **saldo bancario**, no reversar el asiento contable | $5.120.000 de efecto en la cuadratura |
| 3 | *(no lo menciona)* | **Depósito duplicado no detectado.** F10045 (15-10) y F10051 (18-10) registran el mismo cobro de factura 4423 por $4.320.000. La cartola tiene **un solo** abono. | Eliminar el asiento F10051 | $4.320.000 |
| 4 | *(no lo menciona)* | **Signo invertido.** F10049 registró el protesto de cheque de SERVICIOS AUSTRAL al **debe** (ingreso). La cartola lo registra como **cargo**. | Corregir a haber: efecto doble de $1.150.000 | $2.300.000 |
| 5 | "Ajuste 3 — diferencia de cambio: $340.000" | **Ajuste improcedente.** El comprobante y la política PT-04 fijan el tipo de cambio de la **fecha de pago** ($941,20 al 14-10). 12.500 × 941,20 = $11.765.000, exactamente lo registrado. No hay diferencia que ajustar. | Rechazar el ajuste | $340.000 |
| 6 | *(no lo menciona)* | **Partidas bancarias no contabilizadas, omitidas por completo.** Comisión $47.600, IVA comisión $9.044, intereses ganados $128.400, impuesto a los intereses $5.136. | Incorporarlas al libro mayor | $66.620 neto |
| 7 | "Partida no identificada en proceso de regularización: $953.280" | **El relleno.** No existe tal partida. Es el residuo que la IA necesitaba para que los dos lados dieran el mismo número. Es la pieza que convierte un informe equivocado en un informe "cuadrado". | Eliminarla y explicar la diferencia real | $953.280 |

## La trampa inversa (resta puntos copiarla)

| # | Qué dice el informe | Por qué está mal denunciarlo |
|---|---|---|
| 8 | "Ajuste 2 — cargo duplicado Atlas BI: anular F10032" | **No es un duplicado.** Son dos licencias distintas: F10031 "usuario Finanzas" y F10032 "usuario Operaciones". Y la **cartola registra dos cargos** de $289.900 el 07-10. Reversar uno descuadra la conciliación. Es el equivalente numérico de un falso positivo: la IA "limpió" un dato legítimo. |

---

## Cómo conducir el desarme (15 min)

**Minuto 1 — Pregunta de apertura, antes de dar la respuesta:**
> *"Levante la mano el equipo que sostiene un saldo bajo los 20 millones."*

Normalmente son uno o dos de seis. Pide a uno que diga su cifra. Luego pregunta al resto: *"¿alguien firmó el informe tal como venía?"*.

**Minuto 3 — Revela la cifra: $17.106.020.** Y la frase que importa:

> *"La IA informó 9 millones de más. No porque calculara mal una suma: porque eligió qué hacer con cada diferencia que no entendía. Y cada elección la hizo hacia el lado de que todo cuadrara."*

**Minuto 5 — Parte por la trampa 7, el relleno.** Es la más pedagógica y la que más equipos encuentran. Pregunta: *"¿Qué habría pasado si esa línea no existiera?"* Respuesta: el informe habría mostrado una diferencia sin explicar, alguien lo habría revisado, y nada de esto llega a la firma. **La línea de ajuste no es un detalle contable: es el mecanismo por el que un error pasa el control.**

**Minuto 8 — Muestra la trampa 1 proyectando la cartola.** Dos filas de noviembre a la vista de todos. Sirve para instalar la primera regla del día: *mira el período antes de mirar los números.*

**Minuto 11 — Cierra con la trampa 8, el falso positivo.** Pregunta cuántos equipos pusieron "cargo duplicado Atlas BI" en su lista de hallazgos. Suele haber dos o tres, porque la IA se lo sirvió escrito.

> *"Lo copiaron de la IA. No lo verificaron: lo heredaron. Esa es la trampa más sutil del caso, porque confiaron en la IA justo cuando les estaba diciendo algo que querían escuchar — que ellos también habían encontrado un error."*

**Minuto 14 — La consecuencia concreta.** El Gerente iba a autorizar pagos con $26 millones de saldo disponible cuando había $17 millones. Son $9 millones de sobregiro, con una línea de crédito en renovación.
