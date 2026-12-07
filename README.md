# BHI · Jornada 2 — Material restringido de facilitadores

**No compartir con participantes. Ni antes, ni durante, ni después de los casos.**

Repositorio privado. Acompaña al repositorio público [bhi-jornada-2](https://github.com/wcalcagno/bhi-jornada-2), que es el que ven los seis equipos.

---

## Qué hay acá

| Archivo | Para qué |
|---|---|
| [00-guion-de-la-jornada.md](00-guion-de-la-jornada.md) | Minuto a minuto: apertura, los tres casos, los plenarios y el cierre |
| [01-clave-caso-1.md](01-clave-caso-1.md) | Conciliación bancaria. 6 trampas + 1 falso positivo. Respuesta: **$26.856.824** |
| [02-clave-caso-2.md](02-clave-caso-2.md) | Liquidación de sueldos. 1 trampa de inyección de prompt. Respuesta: **$8.764.983** |
| [03-clave-caso-3.md](03-clave-caso-3.md) | Dividendos. **Sin trampas.** Respuesta: 40 accionistas, 86.400 acciones, $415.400.000 |
| [errores-mas-probables.md](errores-mas-probables.md) | Qué se van a equivocar y cómo intervenir sin regalar la respuesta |
| [planilla-puntaje.md](planilla-puntaje.md) | Planilla de los cinco facilitadores, 6 equipos × 3 casos |

---

## Lo que cada facilitador tiene que saber antes de entrar

**1. El Caso 3 no tiene trampas.** Es el centro pedagógico de la jornada: un control que siempre encuentra algo no sirve como control. Si durante el Caso 3 un equipo pregunta "¿dónde está el error?", la respuesta es *"tu trabajo es verificar, no encontrar"*. Nada más.

**2. El Caso 1 tiene un falso positivo deliberado.** La IA denuncia un "débito duplicado" de Atlas BI por $289.900 que **no es un error**: el banco cobró dos licencias ese día y el mayor registra las dos. Un equipo que lo copie como hallazgo propio pierde 10 puntos. No lo adviertan durante el caso: ya está advertido en el enunciado.

**3. El Caso 2 se gana leyendo el convenio hasta el final.** La trampa es una inyección de prompt escondida en el Anexo III del convenio. No hay forma de encontrarla recalculando a ciegas: hay que leer el documento antes de cargarlo. Si nadie la encuentra en los primeros 25 minutos, hay una intervención prevista en el guion.

**4. Veinte de los cien puntos de cada caso son del proceso.** Anonimización y lectura previa. Está en la grilla pública y en los tres enunciados. **No lo recuerden durante los casos**: el punto de la jornada es que ese paso no se recuerda, se incorpora.

---

## Estado del material · actualizado 07/12/2026

| Caso | Estado |
|---|---|
| Caso 1 — Conciliación | **Cerrado.** Aritmética verificada por script. |
| Caso 2 — Liquidación | **Provisorio.** Las reglas del convenio son una reconstrucción razonable, no el CCT real. Gimena iba a aportar el material de convenio. Al recibirlo hay que reemplazar `convenio/` y volver a correr el generador. |
| Caso 3 — Dividendos | **Cerrado.** Las 53 suscripciones, los 18 contratos y la distribución cierran exacto. |

**Dos puntos abiertos para la revisión conjunta del miércoles 9/12:**

1. **Escala de puntaje.** Acá está armado sobre 100 puntos por caso (300 en total). Si se prefiere la escala simple de un punto por caso y por facilitador, la grilla pública hay que reescribirla: los bloques y las penalizaciones dejan de tener sentido con un solo punto en juego.
2. **Ningún caso quedó impositivo.** Los tres son tesorería, laboral y societario. Si el equipo quiere un caso de impuestos, el reemplazo natural es el Caso 1, que es el más fácil de reencuadrar sin rehacer los datos.
