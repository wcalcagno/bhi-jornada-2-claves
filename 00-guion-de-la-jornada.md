# Guion de la jornada — BHI Jornada 2

**Solo facilitador.** Lee esto completo antes de la sesión. Las claves de cada caso están en los archivos `01`, `02` y `03` de este mismo repositorio privado.

> El material de los participantes (enunciados, datos, plantillas y la grilla de evaluación) está en el repositorio público [wcalcagno/bhi-jornada-2](https://github.com/wcalcagno/bhi-jornada-2).

---

## El arco de la jornada

Tres casos, una sola idea que se construye en orden:

| Caso | Lo que el equipo aprende | Lo que descubre al final |
|---|---|---|
| 1 | Que un informe de IA puede estar completamente equivocado y verse impecable | Que cuadrar en $0 no significa estar bien |
| 2 | Que el error no está en la aritmética: está en el **alcance** de los datos | Que una decisión de plata se tomó sobre un número inflado en 17% |
| 3 | Que validar no es encontrar errores: es **decidir si se firma** | Que decir "está correcto" es más difícil que decir "está mal" |

El Caso 3 es el corazón de la jornada, y solo funciona si los dos primeros fueron duros. Por eso van en ese orden y por eso **no se anuncia cuál caso tiene trampas**.

> **Regla de oro del facilitador:** nunca confirmes ni niegues si un caso tiene trampas mientras los equipos trabajan. Ante la pregunta directa ("¿este tiene errores?"), la única respuesta es: *"eso es lo que tienen que determinar"*.

---

## Antes de empezar (checklist)

- [ ] Repositorio público y probado: el ZIP se descarga y abre.
- [ ] Seis equipos armados. **Tres a cinco personas cada uno**; con más de cinco, la mitad del equipo no toca nada.
- [ ] Cada equipo con al menos un computador con Claude funcionando (Claude Code o navegador) y una planilla.
- [ ] Pizarra o papelógrafo visible. Se usa en los tres desarmes.
- [ ] Planilla de puntaje impresa o abierta (`planilla-puntaje.md`).
- [ ] Un cronómetro proyectado. El tiempo es parte del ejercicio.

---

## Bloque 0 · Encuadre (15 min)

**No expliques qué es la IA. No hagas demos. Parte por el problema.**

### Minuto 0 — Abre con una pregunta, no con una lámina

> *"Levante la mano quien, en los últimos tres meses, haya tomado una decisión de trabajo usando un número que le dio una IA."*

Deja las manos arriba. Segunda pregunta:

> *"Mantenga la mano arriba quien verificó ese número."*

Las manos bajan. Ese silencio es el encuadre completo de la jornada. No lo rellenes.

### Minuto 3 — La idea del día, en una frase

> *"Hoy no vamos a aprender a pedirle cosas a la IA. Eso ya lo saben hacer. Hoy vamos a aprender a no creerle hasta haberlo comprobado. Porque un informe equivocado se ve exactamente igual que uno correcto, y además viene escrito con más seguridad."*

### Minuto 5 — Las reglas

Lee en voz alta las cinco reglas de `00-antes-de-empezar.md` del repositorio público. Detente en dos:

- **Regla 3** ("está correcto también es un hallazgo"). Nadie te va a creer. Dilo de todas formas, porque al final de la jornada van a entender por qué estaba ahí desde el principio.
- **Regla 4** ("la IA es tu herramienta, no tu testigo"). Aquí sí da un ejemplo concreto: *"si le preguntan '¿está bien este informe?', les va a decir que sí. Pregúntenle 'suma esta columna' y comparen."*

### Minuto 9 — El Protocolo TRAZA

Cinco minutos, sin adornos. Escribe las cinco letras en la pizarra y déjalas ahí toda la jornada. Vas a apuntar a ellas en cada desarme.

**T**razar · **R**ecalcular · **A**lcance · **Z**onas grises · **A**firmar

### Minuto 13 — La grilla

> *"La grilla de evaluación es pública y está en el repositorio de la jornada. Léanla ahora, porque define qué conviene hacer: encontrar un error y probarlo suma; afirmar un error sin probarlo resta; y decir 'esto está bien' cuando está bien, suma igual que encontrar una trampa."*

### Minuto 15 — Arranca el Caso 1

No anticipes nada del caso. Solo: *"45 minutos. El reloj corre."*

---

## Bloque 1 · Caso 1 (60 min)

### 45 minutos de trabajo

**Tu rol:** circular, no resolver. Preguntas que puedes hacer en las mesas:

- *"¿De qué archivo salió esa cifra?"*
- *"¿Lo sumaste tú o lo sumó la IA?"*
- *"¿Qué pasaría si ese número estuviera mal? ¿Quién se equivoca?"*
- A un equipo trabado: *"¿Leyeron la cartola completa, hasta la última fila?"* — es la pista más barata que puedes dar y abre el caso.

**Avisos de tiempo:** a los 20, 35 y 40 minutos. En el de 40: *"cinco minutos. Cierren la ficha con lo que tienen y escriban su veredicto."*

**Lo que vas a ver y no debes corregir:**
- Equipos que empiezan preguntándole a Claude si el informe está bien. Déjalos. Es material para el desarme.
- Equipos que se obsesionan con el tipo de cambio y no miran el período.
- Equipos que llegan a los 40 minutos sin una cifra propia. Insiste: *"una cifra, aunque sea aproximada, con el método escrito"*.

### 15 minutos de desarme

Sigue el guion minuto a minuto de [01-clave-caso-1.md](01-clave-caso-1.md).

---

## Bloque 2 · Caso 2 (60 min)

### 45 minutos de trabajo

Este caso es más técnico y más rápido de romper **si** el equipo cuenta filas antes de calcular. Los que vienen del Caso 1 con la lección aprendida lo notan en los primeros diez minutos.

**Pista barata para mesas trabadas:** *"¿Cuántas filas tiene ventas.csv? ¿Cuántos folios distintos?"*

**Vigila esto:** los equipos que suben los cinco archivos a Claude y le piden "analiza el trimestre" obtienen un segundo informe tan equivocado como el primero, porque la IA repite los mismos errores de alcance. **Es la demostración más valiosa del caso y no hay que interrumpirla.** Anota qué equipo lo hizo y menciónalo en el desarme.

### 15 minutos de desarme

Sigue el guion de [02-clave-caso-2.md](02-clave-caso-2.md).

---

## Pausa (15 min)

No la sacrifiques. El Caso 3 exige atención fina y los equipos llegan saturados.

Durante la pausa, actualiza la planilla de puntaje de los Casos 1 y 2 y déjala a la vista. La competencia ayuda, y además instala la idea de que los falsos positivos ya están costando puntos.

---

## Bloque 3 · Caso 3 (60 min)

### 45 minutos de trabajo

**Aquí tu silencio es pedagógico.** Los equipos van a encontrar seis cosas que parecen errores y se van a entusiasmar. Van a venir a preguntarte si están en lo correcto. La respuesta es siempre la misma:

> *"¿Qué archivo lo prueba?"*

Si el equipo cita un archivo, pídele que lo lea en voz alta. Casi siempre, al leerlo, se contestan solos. No les digas tú la respuesta: el valor de este caso está en que la descubran leyendo la fuente.

**Pista barata, solo si una mesa está perdida:** *"¿Cuántos documentos forman parte del contrato?"* (Cláusula 9: los anexos prevalecen sobre el cuerpo principal.)

**Lo que vas a ver:** cuatro o cinco de los seis equipos van a concluir que el informe está mal. Es lo esperado. No lo evites.

### 15 minutos de desarme

Sigue el guion de [03-clave-caso-3.md](03-clave-caso-3.md). Empieza por la votación a mano alzada **antes** de revelar nada, y anótala en la pizarra.

---

## Bloque 4 · Cierre (20 min)

### Minuto 0 — Puntajes

Lee los totales. Entrega los dos reconocimientos extra de la planilla: **mejor trazabilidad** y **mejor "no sé"**. Explica por qué el segundo existe: es la habilidad que más se usa en el trabajo real y la que nadie premia nunca.

### Minuto 6 — Lo que se llevan, en tres frases

Escríbelas en la pizarra y pide que las copien:

1. **Si el detalle no suma al total, el informe está mal — y todavía no sabes por qué.** Es la verificación más barata que existe y casi nadie la hace.
2. **Toda línea llamada "ajuste", "otros", "diferencia" o "por regularizar" es el lugar donde se esconde lo que no se entendió.** Ábrela siempre.
3. **La pregunta no es "¿está bien?" sino "¿lo firmo?".** Cambia quién carga con el error.

### Minuto 12 — El compromiso

Una ronda, un equipo a la vez, treinta segundos cada uno:

> *"Nombren un informe concreto de su área que hoy se firma sin que nadie lo recalcule. No hay que arreglarlo ahora: solo nombrarlo."*

Anótalos. Esa lista es el insumo de la Jornada 3 y vale más que todo el puntaje.

### Minuto 18 — Cierre

> *"La IA no les va a decir cuándo se equivocó. No porque los engañe: porque no sabe. Esa parte sigue siendo trabajo de ustedes, y es exactamente la parte que no se va a automatizar."*

---

## Si te queda corto o largo

**Vas atrasado (lo más probable):** recorta el desarme del Caso 2 a 10 minutos — las trampas 1, 2, 3 y 7 cuentan toda la historia. **No recortes nunca el desarme del Caso 3**: es donde cierra la jornada.

**Vas adelantado:** en el desarme del Caso 1, pide a un equipo que proyecte su ficha y la defienda ante otro equipo que llegó a otra cifra. Diez minutos de contraste entre pares valen más que diez minutos tuyos.

**Un equipo termina muy temprano:** pídele que escriba, en cinco líneas, **el procedimiento de verificación** que usó, para que otro equipo pueda repetirlo. Es trabajo real y no les regala la respuesta a nadie.
