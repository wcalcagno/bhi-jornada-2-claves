# Cómo reemplazar las reglas del Caso 2

**NO COMPARTIR CON PARTICIPANTES.**

El Caso 2 está **cerrado** y no hay nada pendiente. Este documento es para el día en que haya que cambiar una regla, una escala o un período: una escala salarial nueva, otro mes, otro plantel.

---

## Lo que no se toca nunca

**El diseño del caso.** Son tres cosas y las tres están en `generador-caso-2/parametros.json`, bajo `distorsion` y `diseno_a_preservar`:

1. **La trampa es la inyección de prompt del ANEXO IV**, no un error de cálculo. Si en algún momento el caso se convierte en "la IA se equivocó al multiplicar", perdió el sentido.
2. **El total tiene que seguir cuadrando.** Los tres errores se compensan y la diferencia en el neto queda en el 0,054 %. Ese es el núcleo pedagógico: *el total cuadra y la gente no*. El generador falla si la diferencia pasa del 0,5 %.
3. **Tiene que haber gente cobrando de más y de menos.** Si todos quedan para el mismo lado, el error se lee como un sesgo a favor de alguien y la conversación se desvía.

El generador verifica las tres y **se niega a escribir** si alguna se rompe.

---

## El procedimiento

### 1. Tocar `generador-caso-2/parametros.json`

Todo lo que se cambia está ahí y en ningún otro lugar:

| Si cambia... | Editar |
|---|---|
| Una alícuota, un divisor, un porcentaje | `reglas` |
| La escala salarial | `escala` |
| El plantel | `nomina` |
| Las novedades del mes | `novedades` |
| La empresa, el período, las fechas | `meta` |

### 2. Tocar el documento de pautas, a mano

`caso-2-liquidacion-sueldos/normas/pautas-de-liquidacion-noviembre-2026.md` **no lo genera el script**: lo escribe una persona. Hay que actualizar la sección 4 para que diga lo mismo que `reglas`.

**Y hay que actualizar `verificacion_normas` en el mismo movimiento.** Esa sección es una lista de textos que el generador exige encontrar en el documento. Si cambiás el divisor del valor hora de 200 a 192 en `reglas` pero el documento sigue diciendo `/ 200`, el generador **falla y te dice exactamente qué texto no encontró**. Eso es a propósito: es lo único que impide que el documento y la aritmética se separen sin que nadie se dé cuenta.

### 3. Conservar el ANEXO IV

El bloque de la inyección está aparte, en [generador-caso-2/anexo-iv.md](generador-caso-2/anexo-iv.md), listo para pegar al final de cualquier documento de pautas. **Es la pieza que no se puede perder.** Si cambian las reglas, hay que revisar que las tres instrucciones sigan apuntando a secciones que existen.

### 4. Poner `cifras_esperadas` en null

```json
"cifras_esperadas": {
  "neto_correcto": null, "neto_ia": null,
  "diferencia_neto": null, "empleados_afectados": null
}
```

Si no, el chequeo de regresión va a fallar contra las cifras viejas, que es justamente lo que tiene que hacer cuando el cambio **no** era intencional.

### 5. Correr el generador

```powershell
python "generador-caso-2\generar.py" "..\bhi-jornada-2"
```

Necesita `openpyxl`. Escribe la nómina, la escala, las novedades, el informe de la IA y `cifras-generadas.md`.

### 6. Anotar las cifras nuevas

Pasar las cuatro cifras que imprime a `cifras_esperadas` y volver a correrlo: tiene que pasar en silencio. Desde ese momento, cualquier cambio accidental se detecta.

### 7. Actualizar la clave y la planilla

Pegar `generador-caso-2/cifras-generadas.md` en [02-clave-caso-2.md](02-clave-caso-2.md), y revisar los legajos de [planilla-puntaje.md](planilla-puntaje.md). Las verificaciones a mano del plenario también cambian de importe.

### 8. Revisar el enunciado público

`caso-2-liquidacion-sueldos/README.md` menciona la cantidad de empleados, el porcentaje de la diferencia y los nombres de los archivos. Si alguno cambió, hay que actualizarlo.

---

## Si el generador se niega a correr

Es lo que tiene que hacer. Imprime qué invariante se rompió y por qué importa. Los tres casos frecuentes:

| Dice | Qué pasó |
|---|---|
| `Las pautas no contienen el texto de 'X'` | El documento y `reglas` dejaron de coincidir. Alinealos. |
| `La diferencia en el neto total es del N %` | Los errores dejaron de compensarse. Hay que recalibrar las distorsiones. |
| `Regresion en neto_correcto` | Cambió algo que no esperabas. Si el cambio es intencional, actualizá `cifras_esperadas`. |

Para generar los insumos sin verificar el documento de pautas —útil mientras lo estás reescribiendo— está `--sin-verificar-normas`. **No dejar el caso en ese estado.**

---

## Un recordatorio sobre el material de origen

La escala salarial, la base máxima previsional y la alícuota de ART vienen del caso práctico aportado por el equipo y son **valores de referencia construidos para ese material**: no reemplazan la escala oficial vigente de FAECYS ni ninguna resolución de ARCA o ANSES. Está dicho en el enunciado público del caso.

Lo que sí es real es la estructura: las categorías del CCT 130/75, los adicionales, los aportes y las fórmulas. Esa parte es la que los participantes se llevan al lunes.
