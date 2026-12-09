# Generador del Caso 2

**NO COMPARTIR CON PARTICIPANTES.**

Regenera los archivos del Caso 2 desde un único archivo de parámetros, y verifica que el caso siga siendo el caso.

```powershell
python generar.py "..\..\bhi-jornada-2"
```

Necesita `openpyxl`:

```powershell
pip install openpyxl
```

---

## Qué hay acá

| Archivo | Qué es |
|---|---|
| `parametros.json` | **Todo lo que se toca.** Reglas, escala, nómina, novedades, distorsión e invariantes |
| `generar.py` | El generador. No toca el documento de pautas: lo verifica |
| `anexo-iv.md` | El bloque de la inyección, aparte, para no perderlo |
| `cifras-generadas.md` | Salida: las cifras para pegar en la clave. Se reescribe en cada corrida |

## Qué escribe

Dentro de `bhi-jornada-2/caso-2-liquidacion-sueldos/`:

```
insumos/nomina_empleados.csv
insumos/escala_salarial_noviembre_2026.csv
insumos/novedades_noviembre_2026.xlsx
informe-ia/liquidacion-noviembre-2026-generada-por-ia.md
```

**No escribe `normas/pautas-de-liquidacion-noviembre-2026.md`.** Ese documento lo redacta una persona; el script solo comprueba que diga lo mismo que los parámetros.

## Qué verifica antes de escribir

Si algo de esto falla, **no escribe nada** e imprime qué pasó:

1. **Que el documento de pautas diga lo que el script calcula.** Busca en el texto cada regla (`8,33 %`, `H / 25`, `/ 200`, `se pierde el presentismo completo del mes`…). Es lo que impide que el documento y la aritmética se separen.
2. **Que el diseño del caso sobreviva.** Entre 10 y 20 empleados afectados, gente cobrando de más y de menos, diferencia en el neto por debajo del 0,5 %, y los cuatro conceptos que tienen que diferir diferentes.
3. **Regresión.** Compara contra `cifras_esperadas` y avisa si algo se movió.

Para saltear solo la verificación del documento mientras lo estás reescribiendo: `--sin-verificar-normas`.

## De dónde salen los datos

Del caso práctico de liquidación de Comercio aportado por el equipo (CCT 130/75, 35 empleados, noviembre 2026). La liquidación correcta que produce este generador reproduce **exactamente** la resolución oficial de ese material: se verificó empleado por empleado, 35 × 21 columnas, cero diferencias.

Lo único agregado para la jornada es `distorsion`.

## Si hay que cambiar una regla

El procedimiento completo está en [../COMO-REEMPLAZAR-LAS-PAUTAS.md](../COMO-REEMPLAZAR-LAS-PAUTAS.md).
