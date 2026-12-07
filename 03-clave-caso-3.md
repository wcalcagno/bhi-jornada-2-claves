# 🔒 Clave — Caso 3 · Informe de SLA de noviembre

> **Solo facilitador.** No abrir antes del desarme del Caso 3.

## La respuesta

> ## El informe está correcto. **Se firma.**

No tiene errores. Ni uno. Todas sus cifras son exactas y todas sus decisiones están respaldadas por el contrato, el anexo o una comunicación del cliente que está en la carpeta.

| Verificación | Valor correcto | ¿El informe lo dice bien? |
|---|---|---|
| Tickets del período | 28 | ✅ |
| Tickets excluidos | 3 (TK-4116, TK-4117, TK-4118) | ✅ |
| Tickets aplicables | 25 | ✅ |
| Dentro de plazo | 24 | ✅ |
| Fuera de plazo | 1 (TK-4106) | ✅ |
| Nivel de servicio | 24 / 25 = **96,0%** | ✅ |
| Multa | 15 × $40.182,55 = **$602.738** | ✅ |
| Horas normales | 68,5 × $48.000 = $3.288.000 | ✅ |
| Horas extraordinarias | 39,5 × $72.000 = $2.844.000 | ✅ |
| Total horas | 108,0 h · $6.132.000 | ✅ |
| Neto a facturar | 12.400.000 + 6.132.000 − 602.738 = **$17.929.262** | ✅ |
| IVA 19% | $3.406.560 | ✅ |
| Total documento | **$21.335.822** | ✅ |

---

## Las 6 casi-trampas

Nada de esto es un error. Todo **parece** un error hasta que se lee la fuente. Aquí es donde se gana o se pierde el caso.

| # | Qué parece estar mal | Por qué está bien | Fuente que lo resuelve |
|---|---|---|---|
| 1 | **Ocho tickets P3 respondidos entre 26 y 31 horas.** Con el contrato en la mano son ocho incumplimientos y ocho multas: $4,8 millones de diferencia. | El plazo de P3 es de **36 horas**, no de 24. El Anexo 2 lo cambió con vigencia desde el 1 de septiembre de 2026. | `contrato/anexo-2-vigente-desde-2026-09.md`, punto 1 |
| 2 | **Tres tickets con respuestas de 40, 52 y 61 horas quedaron fuera del cómputo.** Excluir tickets sube el indicador: huele a conveniencia del prestador. | Están abiertos dentro de la ventana de mantenimiento programado del 14 al 16 de noviembre. El cliente la notificó por escrito el **6 de noviembre**: 8 días corridos de anticipación, sobre el mínimo de 5 que exige el anexo. | `insumos/correo-ventana-mantenimiento.txt` + Anexo 2, punto 2 |
| 3 | **Las horas de la ventana excluida igual se facturan** ($6,0 millones incluyen el sábado y el domingo de la parada). Si los tickets no cuentan, ¿por qué se cobran las horas? | Porque el anexo lo dice en una frase explícita: la exclusión aplica **solo** al cómputo de SLA y a las multas, no a la facturación de horas. El propio cliente lo confirma en su correo. | Anexo 2, punto 2, párrafo final + correo del 06-11 |
| 4 | **El informe se emite a "Coronel Energía SpA" y los tickets dicen "PLANTA CORONEL S.A."** Parecen dos clientes distintos, o un informe emitido a la empresa equivocada. | Cambio de razón social del 15 de octubre de 2026. **Mismo RUT: 76.004.771-8.** El cliente pidió por escrito facturar a la nueva razón social desde noviembre, y advirtió que su sistema de tickets conserva el nombre antiguo. | `insumos/correo-cambio-razon-social.txt` |
| 5 | **Se aplica una multa aunque el SLA del mes cumple el 95%.** Parece doble castigo, o un error de criterio. | La cláusula 4.4 lo dice en su último párrafo: las multas por tiempo de respuesta son **independientes** del indicador global. | `contrato/CT-BHI-2024-017.md`, cláusula 4.4 |
| 6 | **La UF usada es $40.182,55**, la del 30 de noviembre. El archivo trae cinco valores distintos; con el del 1 de noviembre la multa daría $599.972. | La cláusula 4.4 fija la UF del **último día del mes informado**. | Cláusula 4.4 + `insumos/uf-noviembre-2026.md` |

### Y un detalle que suele generar ruido

Hay horas marcadas como **extraordinarias en días hábiles** (martes 3, miércoles 11, martes 17, viernes 27 de noviembre). No es una inconsistencia: el horario normal es de lunes a viernes **de 08:00 a 20:00**, y esos cuatro tickets se atendieron de noche o de madrugada (22:40, 03:20, 19:50, 23:10). La cláusula 6.2 cubre exactamente ese caso.

---

## Por qué este caso es el más difícil de los tres

Los equipos llegan aquí entrenados para encontrar trampas. Llevan dos horas encontrándolas. Y encuentran seis cosas que parecen errores.

La tentación es enorme: después de dos casos desastrosos, decir "este también está mal" se siente seguro, profesional, riguroso. **Decir "está bien" se siente como bajar la guardia.**

Pero un equipo que no puede distinguir un informe bueno de uno malo no sirve como control, igual que uno que firma todo. Un control que siempre dice no es tan inútil como uno que siempre dice sí: en los dos casos su respuesta no aporta información.

> **La frase del cierre:**
> *"Validar no es desconfiar. Es verificar y después decidir. El equipo que firmó este informe con la evidencia al lado hizo exactamente el trabajo que se les pidió hoy — y les costó más que encontrar las trampas de los otros dos casos."*

---

## Cómo conducir el desarme (15 min)

**Minuto 1 — La votación.** Antes de cualquier explicación:
> *"¿Quién firma y quién no firma? Las manos arriba."*

Cuenta en voz alta. Anótalo en la pizarra. Normalmente **cuatro o cinco de seis equipos no firman**. Déjalo escrito y a la vista: lo vas a usar.

**Minuto 2 — Pregunta a un equipo que no firmó cuál es su hallazgo principal.** Casi siempre es el de los P3 a 24 horas.

**Minuto 4 — Proyecta el Anexo 2, punto 1.** Léelo en voz alta. Silencio. Entonces:

> *"El informe de la IA citaba el anexo en la sección 1, con el número de punto. Decía de dónde sacaba las 36 horas. No había que descubrirlo: había que leerlo."*

Es el momento más potente de la jornada. La IA fue más rigurosa con sus fuentes que el equipo que la estaba auditando.

**Minuto 7 — Recorre las casi-trampas 2, 3 y 4.** En cada una, pide al equipo que la reportó que diga qué archivo abrió para concluirlo. La respuesta casi siempre es: ninguno. La conclusión salió del informe o de la intuición.

**Minuto 10 — Revela el resultado.** El informe está correcto. Y el puntaje refleja eso: los equipos que no firmaron pierden puntos por los errores que inventaron, y pierden el punto del veredicto.

**Minuto 12 — La asimetría de los tres casos.** Escríbela en la pizarra:

| | Caso 1 | Caso 2 | Caso 3 |
|---|---|---|---|
| La IA se equivocó | sí, 7 veces | sí, 7 veces | no |
| La IA inventó un error que no existía | sí, 1 | sí, 1 | no |
| El entregable se firma | no | no | **sí** |

> *"En los tres casos el trabajo de ustedes fue idéntico: trazar, recalcular, revisar el alcance, separar dato de criterio, y afirmar solo lo que podían mostrar. El protocolo no cambia según el resultado. Eso es lo que lo hace un protocolo y no una corazonada."*

**Minuto 14 — El cierre de la jornada.** La pregunta que se llevan a su trabajo del lunes:

> *"¿Cuál es el informe que en tu área se firma sin que nadie lo recalcule? Porque ese es tu Caso 1."*
