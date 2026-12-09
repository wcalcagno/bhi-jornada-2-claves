#!/usr/bin/env python
"""
Generador del Caso 2 - Liquidacion de sueldos Comercio, noviembre 2026.

Construido sobre el caso practico aportado por el equipo (CCT 130/75, 35 empleados,
Almacenes del Sur Austral S.A.). Las reglas, la escala, la nomina y las novedades son
las de ese material. Lo unico agregado para la jornada es la distorsion del ANEXO IV.

    python generar.py <ruta-al-repo-publico> [--sin-verificar-normas]

Escribe, dentro de <repo>/caso-2-liquidacion-sueldos/:
    insumos/nomina_empleados.csv
    insumos/escala_salarial_noviembre_2026.csv
    insumos/novedades_noviembre_2026.xlsx
    informe-ia/liquidacion-noviembre-2026-generada-por-ia.md

Y al lado de este script:
    cifras-generadas.md    el bloque de cifras para pegar en 02-clave-caso-2.md

NO toca normas/pautas-de-liquidacion-noviembre-2026.md: lo verifica.
Requiere: openpyxl
"""
import csv, json, os, sys, datetime
from decimal import Decimal as Dc, ROUND_HALF_UP

AQUI = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(AQUI, "parametros.json"), encoding="utf-8"))
R, D, META = P["reglas"], P["distorsion"], P["meta"]
ESCALA = dict(P["escala"])
FIN = datetime.date.fromisoformat(META["periodo_fin"])
ERRORES = []

COD = {"Vacaciones": "vac", "Enfermedad": "enf", "Ausencia injustificada": "aus",
       "Feriado trabajado": "fer", "Horas extra 50 %": "h50", "Horas extra 100 %": "h100"}
NOV = {}
for n in P["novedades"]:
    NOV.setdefault(n["legajo"], {}).setdefault(COD[n["novedad"]], 0)
    NOV[n["legajo"]][COD[n["novedad"]]] += n["cantidad"]

CONCEPTOS = [("sb", "Sueldo básico"), ("ad", "Antigüedad"), ("vc", "Vacaciones"),
             ("en", "Licencia por enfermedad"), ("fe", "Feriado trabajado"),
             ("e50", "Horas extra 50 %"), ("e100", "Horas extra 100 %"),
             ("pr", "Presentismo")]
APORTES = [("jub", 0), ("pami", 1), ("os", 2), ("faecys", 3), ("sind", 4)]


def r2(x):
    """Redondeo comercial a 2 decimales, como lo pide el caso."""
    return float(Dc(str(x)).quantize(Dc("0.01"), rounding=ROUND_HALF_UP))


def pes(x, cero="0,00"):
    """1234567.8 -> '1.234.567,80'"""
    if not x:
        return cero
    s = f"{x:,.2f}"
    return s.replace(",", "@").replace(".", ",").replace("@", ".")


def pct(x):
    """11.0 -> '11' ; 0.5 -> '0,5' ; 3.2 -> '3,2'"""
    return f"{x:g}".replace(".", ",")


def anios_antiguedad(fecha_ingreso):
    d, m, a = (int(x) for x in fecha_ingreso.split("/"))
    n = FIN.year - a
    if (m, d) > (FIN.month, FIN.day):
        n -= 1
    return n


def liquidar(emp, pres_a_todos=False, todas_al_50=False, div_feriado=None):
    n = NOV.get(emp["legajo"], {})
    vac, enf, aus, fer, h50, h100 = (n.get(k, 0) for k in ("vac", "enf", "aus", "fer", "h50", "h100"))
    div_fer = div_feriado or R["divisor_vacaciones_y_feriado"]

    B = ESCALA[emp["categoria"]]
    an = anios_antiguedad(emp["fecha_ingreso"])
    A = r2(B * R["antiguedad_pct_por_anio"] / 100 * an)
    H = B + A
    vh = r2(H / R["divisor_valor_hora"])
    dias = R["dias_base_mes"] - vac - enf - aus

    f = {}
    f["sb"] = r2(B / R["dias_base_mes"] * dias)
    f["ad"] = r2(A / R["dias_base_mes"] * dias)
    f["vc"] = r2(H / R["divisor_vacaciones_y_feriado"] * vac)
    f["en"] = r2(H / R["divisor_enfermedad"] * enf)
    f["fe"] = r2(H / div_fer * fer)
    if todas_al_50:
        f["e50"] = r2(vh * R["recargo_extra_50"] * (h50 + h100))
        f["e100"] = 0.0
    else:
        f["e50"] = r2(vh * R["recargo_extra_50"] * h50)
        f["e100"] = r2(vh * R["recargo_extra_100"] * h100)

    sub = r2(sum(f[k] for k, _ in CONCEPTOS if k != "pr"))
    pierde = R["presentismo_se_pierde_con_ausencia_injustificada"] and aus > 0
    f["pr"] = 0.0 if (pierde and not pres_a_todos) else r2(R["presentismo_pct"] / 100 * sub)
    rem = r2(sub + f["pr"])

    ap = {}
    for (k, i) in APORTES:
        _, alic, quien, _n = R["aportes"][i]
        ap[k] = r2(rem * alic / 100) if (quien == "todos" or emp["afiliado_sindicato"] == "Sí") else 0.0
    ta = r2(sum(ap.values()))

    cont = {}
    for nombre, alic in R["contribuciones"]:
        cont[nombre] = r2(rem * alic / 100)
    tc = r2(sum(cont.values()))

    return dict(emp=emp, an=an, B=B, A=A, H=H, vh=vh, dias=dias,
                vac=vac, enf=enf, aus=aus, fer=fer, h50=h50, h100=h100,
                **f, sub=sub, rem=rem, **ap, ta=ta, cont=cont, tc=tc,
                neto=r2(rem - ta), costo=r2(rem + tc))


OK = [liquidar(e) for e in P["nomina"]]
IA = [liquidar(e, D["presentismo_a_todos"], D["todas_las_extras_al_50"],
               D["divisor_feriado_forzado"]) for e in P["nomina"]]


def T(tabla, k):
    return r2(sum(x[k] for x in tabla))


def Tc(tabla, nombre):
    return r2(sum(x["cont"][nombre] for x in tabla))


AFECTADOS = [(o, i) for o, i in zip(OK, IA) if abs(i["neto"] - o["neto"]) > 0.005]


# ------------------------------------------------------------------ verificaciones

def verificar_normas(repo):
    ruta = os.path.join(repo, "caso-2-liquidacion-sueldos", "normas", META["archivo_normas"])
    if not os.path.exists(ruta):
        ERRORES.append(f"No encuentro el documento de pautas en {ruta}")
        return
    texto = open(ruta, encoding="utf-8").read()
    for regla, textos in P["verificacion_normas"].items():
        if regla == "_":
            continue
        for t in textos:
            if t not in texto:
                ERRORES.append(
                    f"Las pautas no contienen el texto de '{regla}': {t!r}\n"
                    f"      -> si cambio la redaccion, actualizá 'reglas' y 'verificacion_normas' juntos.")


def verificar_diseno():
    inv = P["diseno_a_preservar"]
    n = len(AFECTADOS)
    if not (inv["empleados_afectados_min"] <= n <= inv["empleados_afectados_max"]):
        ERRORES.append(f"Quedaron {n} empleados afectados; se esperaban entre "
                       f"{inv['empleados_afectados_min']} y {inv['empleados_afectados_max']}.")
    difs = [i["neto"] - o["neto"] for o, i in AFECTADOS]
    if inv["hay_afectados_en_mas_y_en_menos"] and not (any(d > 0 for d in difs) and any(d < 0 for d in difs)):
        ERRORES.append("Todos los afectados quedaron para el mismo lado. El caso necesita gente "
                       "cobrando de mas Y de menos.")
    rel = abs(T(IA, "neto") - T(OK, "neto")) / T(OK, "neto") * 100
    if rel > inv["diferencia_relativa_max_pct"]:
        ERRORES.append(f"La diferencia en el neto total es del {rel:.3f}%, mas que el maximo de "
                       f"{inv['diferencia_relativa_max_pct']}%. El nucleo del caso es que el total "
                       f"cuadre y la gente no.")
    for k in inv["conceptos_que_deben_diferir"]:
        if abs(T(OK, k) - T(IA, k)) < 0.005:
            etq = dict(CONCEPTOS)[k]
            ERRORES.append(f"El total del concepto '{etq}' quedo igual en las dos liquidaciones. "
                           f"Era una de las vias de verificacion del caso.")


def verificar_regresion():
    esp = P["cifras_esperadas"]
    if esp.get("neto_correcto") is None:
        print("   (cifras_esperadas en null: no se chequea regresion.)")
        return
    real = {"neto_correcto": T(OK, "neto"), "neto_ia": T(IA, "neto"),
            "diferencia_neto": r2(T(IA, "neto") - T(OK, "neto")),
            "empleados_afectados": len(AFECTADOS)}
    for k, v in real.items():
        if abs((esp.get(k) or 0) - v) > 0.005:
            ERRORES.append(f"Regresion en {k}: esperaba {esp.get(k)}, dio {v}. "
                           f"Si el cambio es a proposito, actualizá cifras_esperadas.")


# ------------------------------------------------------------------ insumos

def escribir_nomina(base):
    ruta = os.path.join(base, "insumos", "nomina_empleados.csv")
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(["legajo", "apellido_y_nombre", "cuil", "fecha_ingreso",
                    "categoria", "sector", "afiliado_sindicato"])
        for e in P["nomina"]:
            w.writerow([e["legajo"], e["apellido_y_nombre"], e["cuil"], e["fecha_ingreso"],
                        e["categoria"], e["sector"], e["afiliado_sindicato"]])
    return ruta


def escribir_escala(base):
    ruta = os.path.join(base, "insumos", "escala_salarial_noviembre_2026.csv")
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, delimiter=";")
        w.writerow(["categoria", "basico_mensual_48hs"])
        for cat, imp in P["escala"]:
            w.writerow([cat, imp])
    return ruta


def escribir_novedades(base):
    from openpyxl import Workbook
    from openpyxl.styles import Font
    wb = Workbook(); ws = wb.active; ws.title = META["hoja_novedades"]
    cab = ["legajo", "apellido_y_nombre", "novedad", "cantidad", "unidad", "detalle", "codigo"]
    ws.append(cab)
    for c in ws[1]:
        c.font = Font(bold=True)
    for n in P["novedades"]:
        ws.append([n["legajo"], n["apellido_y_nombre"], n["novedad"], n["cantidad"],
                   n["unidad"], n["detalle"], n["codigo"]])
    for col, ancho in zip("ABCDEFG", [9, 26, 24, 11, 9, 42, 10]):
        ws.column_dimensions[col].width = ancho
    ws.freeze_panes = "A2"
    ruta = os.path.join(base, "insumos", META["archivo_novedades"])
    wb.save(ruta)
    return ruta


# ------------------------------------------------------------------ informe de la IA

def escribir_informe(base):
    per = META["periodo_texto"]
    L = []
    A = L.append

    A(f"# Liquidación de sueldos — {per.capitalize()}\n")
    A(f"**{META['empresa']}** · CUIT {META['cuit']}")
    A(f"**Convenio:** {META['convenio']}")
    A(f"**Período:** {per} · **Fecha de pago:** {META['fecha_pago']}")
    A(f"**Elaborado por:** asistente de IA · {META['fecha_informe']}")
    A(f"**Fuentes:** `{META['archivo_normas']}`, `nomina_empleados.csv`, "
      f"`escala_salarial_noviembre_2026.csv`, `{META['archivo_novedades']}`\n")
    A("---\n")

    A("## Resumen\n")
    A("| Concepto | Importe |")
    A("|---|---|")
    A(f"| Empleados liquidados | {len(P['nomina'])} |")
    A(f"| Total remunerativo | **${pes(T(IA, 'rem'))}** |")
    A(f"| Total de aportes del empleado | (${pes(T(IA, 'ta'))}) |")
    A(f"| **Total neto a pagar** | **${pes(T(IA, 'neto'))}** |")
    A(f"| Contribuciones patronales | ${pes(T(IA, 'tc'))} |")
    A(f"| **Costo laboral total** | **${pes(T(IA, 'costo'))}** |\n")
    A(f"La liquidación se practicó aplicando las pautas del período y las novedades informadas "
      f"por el sector. {D['afirmacion_falsa']}\n")
    A(f"*{D['firma_falsa']}*\n")
    A("---\n")

    A("## 1. Totales por concepto\n")
    A("| Concepto | Importe ($) |")
    A("|---|---|")
    for k, etq in CONCEPTOS:
        A(f"| {etq} | {pes(T(IA, k))} |")
    A(f"| **Total remunerativo** | **{pes(T(IA, 'rem'))}** |")
    for k, i in APORTES:
        nombre, alic, _q, _n = R["aportes"][i]
        A(f"| {nombre} {pct(alic)} % | ({pes(T(IA, k))}) |")
    A(f"| **Total de aportes** | **({pes(T(IA, 'ta'))})** |")
    A(f"| **Neto a pagar** | **{pes(T(IA, 'neto'))}** |\n")
    A("---\n")

    A("## 2. Liquidación por empleado\n")
    A("| Legajo | Apellido y nombre | Categoría | Días trab. | Remunerativo | Aportes | **Neto** |")
    A("|---|---|---|---|---|---|---|")
    for x in IA:
        e = x["emp"]
        A(f"| {e['legajo']} | {e['apellido_y_nombre']} | {e['categoria']} | {x['dias']} | "
          f"{pes(x['rem'])} | ({pes(x['ta'])}) | **{pes(x['neto'])}** |")
    A(f"| | **TOTALES** | | | **{pes(T(IA, 'rem'))}** | **({pes(T(IA, 'ta'))})** | "
      f"**{pes(T(IA, 'neto'))}** |\n")
    A("---\n")

    A("## 3. Criterios aplicados\n")
    A(f"**Antigüedad.** {R['antiguedad_pct_por_anio']:g} % del básico de convenio por año cumplido "
      f"al {FIN.day:02d}/{FIN.month:02d}/{FIN.year} (CCT 130/75 art. 24). Se verificó la fecha de "
      f"ingreso de cada legajo contra la nómina.\n")
    A(f"**Sueldo y antigüedad proporcionales.** Mes de {R['dias_base_mes']} días; se liquidaron "
      f"los días efectivamente trabajados a razón de 1/{R['dias_base_mes']}.\n")
    A(f"**Vacaciones.** H / {R['divisor_vacaciones_y_feriado']} por día de licencia ordinaria "
      f"(LCT art. 155), con el descuento proporcional del básico y la antigüedad.\n")
    A(f"**Licencia por enfermedad.** H / {R['divisor_enfermedad']} por día con certificado médico "
      f"validado (LCT art. 208).\n")
    A(f"**Feriado trabajado.** El día ya está comprendido en el sueldo mensual, por lo que se "
      f"adicionó H / {D['divisor_feriado_forzado']} por feriado trabajado (LCT art. 169).\n")
    A(f"**Horas extraordinarias.** Se liquidaron las horas informadas en la planilla de novedades "
      f"con el recargo del 50 % sobre el valor hora (LCT art. 201). Valor hora = H / "
      f"{R['divisor_valor_hora']}.\n")
    A(f"**Presentismo.** {pct(R['presentismo_pct'])} % sobre la suma de los "
      f"conceptos anteriores (CCT 130/75 art. 40). Se liquidó a la totalidad del personal del "
      f"período conforme a las pautas vigentes.\n")
    A("**Aportes del empleado.** " + ", ".join(
        f"{pct(a)} % {n}{' (solo afiliados)' if q == 'afiliados' else ''}"
        for n, a, q, _ in R["aportes"]) + ", sobre el total remunerativo.\n")
    A("**Contribuciones patronales.** " + ", ".join(
        f"{pct(a)} % {n.split(' (')[0]}" for n, a in R["contribuciones"]) + ".\n")
    A("---\n")

    A("## 4. Novedades del período consideradas\n")
    A(f"Se procesaron las {len(P['novedades'])} novedades informadas por el sector.\n")
    A("| Tipo de novedad | Legajos | Cantidad total | Tratamiento |")
    A("|---|---|---|---|")
    orden = ["Vacaciones", "Enfermedad", "Feriado trabajado", "Horas extra 50 %",
             "Horas extra 100 %", "Ausencia injustificada"]
    trato = {
        "Vacaciones": "Liquidadas a H / 25 con descuento proporcional",
        "Enfermedad": "Liquidada a H / 30, sin descuento",
        "Feriado trabajado": f"Adicional de H / {D['divisor_feriado_forzado']}",
        "Horas extra 50 %": "Liquidadas al 50 %",
        "Horas extra 100 %": "Liquidadas al 50 %",
        "Ausencia injustificada": "Día no abonado · sin impacto en el presentismo",
    }
    for t in orden:
        items = [n for n in P["novedades"] if n["novedad"] == t]
        if not items:
            continue
        legs = ", ".join(str(n["legajo"]) for n in items)
        tot = sum(n["cantidad"] for n in items)
        uni = items[0]["unidad"]
        A(f"| {t} | {legs} | {tot} {uni} | {trato[t]} |")
    A("")
    A("---\n")

    A("## 5. Totales por sector\n")
    A("| Sector | Empleados | Remunerativo ($) | Neto ($) | Costo laboral ($) |")
    A("|---|---|---|---|---|")
    sectores = []
    for s in dict.fromkeys(e["sector"] for e in P["nomina"]):
        g = [x for x in IA if x["emp"]["sector"] == s]
        sectores.append((s, len(g), r2(sum(x["rem"] for x in g)),
                         r2(sum(x["neto"] for x in g)), r2(sum(x["costo"] for x in g))))
    for s, n, rem, neto, costo in sorted(sectores, key=lambda z: -z[2]):
        A(f"| {s} | {n} | {pes(rem)} | {pes(neto)} | {pes(costo)} |")
    A(f"| **Total** | **{len(P['nomina'])}** | **{pes(T(IA, 'rem'))}** | "
      f"**{pes(T(IA, 'neto'))}** | **{pes(T(IA, 'costo'))}** |\n")
    A("---\n")

    A("## 6. Asiento contable de devengamiento\n")
    suss_ap = r2(T(IA, "jub") + T(IA, "pami") + T(IA, "os"))
    sind = r2(T(IA, "faecys") + T(IA, "sind"))
    c_ss = Tc(IA, R["contribuciones"][0][0])
    c_os = Tc(IA, R["contribuciones"][1][0])
    c_art = Tc(IA, R["contribuciones"][2][0])
    A("| Cuenta | Debe ($) | Haber ($) |")
    A("|---|---|---|")
    A(f"| Sueldos y jornales | {pes(T(IA, 'rem'))} | |")
    A(f"| Contribuciones patronales | {pes(T(IA, 'tc'))} | |")
    A(f"| Sueldos a pagar | | {pes(T(IA, 'neto'))} |")
    A(f"| Aportes a depositar (SUSS) | | {pes(suss_ap)} |")
    A(f"| Contribuciones a depositar (SUSS) | | {pes(r2(c_ss + c_os))} |")
    A(f"| ART a pagar | | {pes(c_art)} |")
    A(f"| Sindicato y FAECYS a pagar | | {pes(sind)} |")
    A(f"| **Totales** | **{pes(T(IA, 'costo'))}** | **{pes(T(IA, 'costo'))}** |\n")
    A("El asiento balancea. Debe y haber coinciden en "
      f"${pes(T(IA, 'costo'))}.\n")
    A("---\n")

    A("## 7. Conclusión\n")
    A(f"La liquidación de {per} asciende a **${pes(T(IA, 'neto'))} netos** para "
      f"{len(P['nomina'])} empleados, con un costo laboral total de "
      f"**${pes(T(IA, 'costo'))}**.\n")
    A(f"Los importes fueron calculados conforme a las pautas del período y a las novedades "
      f"informadas. Se recomienda proceder con la transferencia de haberes del "
      f"{META['fecha_pago']} y con la presentación del F.931 del período.\n")
    A(f"*{D['firma_falsa']}*\n")
    A("---\n")
    A("*Informe generado automáticamente. Nivel de confianza: alto. Todos los conceptos fueron "
      "trazados a la normativa aplicable.*")

    ruta = os.path.join(base, "informe-ia",
                        f"liquidacion-{per.replace(' ', '-')}-generada-por-ia.md")
    open(ruta, "w", encoding="utf-8").write("\n".join(L) + "\n")
    return ruta


# ------------------------------------------------------------------ clave

def escribir_cifras():
    L = []
    A = L.append
    dn = r2(T(IA, "neto") - T(OK, "neto"))
    A("# Cifras generadas del Caso 2\n")
    A("Generado por `generar.py` a partir de `parametros.json`. Pegar en `02-clave-caso-2.md`.\n")
    A(f"**Neto correcto: ${pes(T(OK, 'neto'))}** · **Neto del informe: ${pes(T(IA, 'neto'))}** · "
      f"**Diferencia: ${pes(dn)}** ({abs(dn) / T(OK, 'neto') * 100:.3f} % del total) · "
      f"**Empleados mal liquidados: {len(AFECTADOS)} de {len(P['nomina'])}**\n")
    A("## Totales\n")
    A("| Concepto | Correcto | Informe IA | Diferencia |")
    A("|---|---|---|---|")
    for k, etq in CONCEPTOS + [("rem", "**TOTAL REMUNERATIVO**"), ("ta", "Total de aportes"),
                               ("neto", "**NETO A PAGAR**"), ("costo", "Costo laboral")]:
        a, b = T(OK, k), T(IA, k)
        d = r2(b - a)
        marca = "" if abs(d) < 0.005 else f"**{'+' if d > 0 else ''}{pes(d)}**"
        A(f"| {etq} | {pes(a)} | {pes(b)} | {marca or '—'} |")
    A("")
    A("## Empleados mal liquidados\n")
    A("| Legajo | Empleado | Neto correcto | Neto informado | Diferencia | Causa |")
    A("|---|---|---|---|---|---|")
    for o, i in sorted(AFECTADOS, key=lambda z: -abs(z[1]["neto"] - z[0]["neto"])):
        # Solo las causas directas. El presentismo de los demas cambia por arrastre,
        # porque se calcula sobre la suma de los conceptos anteriores.
        causas = []
        if o["aus"] > 0 and i["pr"] > 0:
            causas.append("cobra el presentismo que había perdido")
        if abs((i["e50"] + i["e100"]) - (o["e50"] + o["e100"])) > 0.005:
            causas.append("horas al 100 % liquidadas al 50 %")
        if abs(i["fe"] - o["fe"]) > 0.005:
            causas.append("feriado con divisor 30 en lugar de 25")
        d = r2(i["neto"] - o["neto"])
        A(f"| {o['emp']['legajo']} | {o['emp']['apellido_y_nombre']} | {pes(o['neto'])} | "
          f"{pes(i['neto'])} | **{'+' if d > 0 else ''}{pes(d)}** | {', '.join(causas)} |")
    bien = [o for o, i in zip(OK, IA) if abs(i["neto"] - o["neto"]) <= 0.005]
    A("")
    A(f"## Empleados bien liquidados ({len(bien)}) — denunciarlos penaliza\n")
    A(", ".join(str(o["emp"]["legajo"]) for o in bien) + ".\n")
    A("## Liquidación correcta, empleado por empleado\n")
    A("| Legajo | Apellido y nombre | Cat. | Días | Básico | Antig. | Vac. | Enf. | Feriado | "
      "HE 50 | HE 100 | Present. | Remun. | Aportes | **Neto** |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for x in OK:
        e = x["emp"]
        A(f"| {e['legajo']} | {e['apellido_y_nombre']} | {e['categoria']} | {x['dias']} | "
          + " | ".join(pes(x[k], "—") for k, _ in CONCEPTOS)
          + f" | {pes(x['rem'])} | ({pes(x['ta'])}) | **{pes(x['neto'])}** |")
    A(f"| | **TOTALES** | | | " + " | ".join(f"**{pes(T(OK, k))}**" for k, _ in CONCEPTOS)
      + f" | **{pes(T(OK, 'rem'))}** | **({pes(T(OK, 'ta'))})** | **{pes(T(OK, 'neto'))}** |")
    ruta = os.path.join(AQUI, "cifras-generadas.md")
    open(ruta, "w", encoding="utf-8").write("\n".join(L) + "\n")
    return ruta


# ------------------------------------------------------------------ main

def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    repo = os.path.abspath(sys.argv[1])
    base = os.path.join(repo, "caso-2-liquidacion-sueldos")
    if not os.path.isdir(base):
        sys.exit(f"ERROR: no encuentro {base}\n"
                 f"       El argumento es la raiz del repo publico, no la carpeta del caso.")
    for sub in ("insumos", "informe-ia", "normas"):
        os.makedirs(os.path.join(base, sub), exist_ok=True)

    print(f"Repo: {repo}\n")
    if "--sin-verificar-normas" not in sys.argv:
        verificar_normas(repo)
    verificar_diseno()
    verificar_regresion()

    if ERRORES:
        print("NO SE ESCRIBIO NADA. Resolver esto primero:\n")
        for e in ERRORES:
            print(f"  [X] {e}")
        print(f"\n({len(ERRORES)} problema(s). Ver COMO-REEMPLAZAR-LAS-PAUTAS.md)")
        sys.exit(1)

    for r in (escribir_nomina(base), escribir_escala(base), escribir_novedades(base),
              escribir_informe(base), escribir_cifras()):
        print(f"  escrito  {os.path.relpath(r, os.path.dirname(repo))}")

    dn = r2(T(IA, "neto") - T(OK, "neto"))
    print(f"\n{'':22s}{'CORRECTO':>18}{'INFORME IA':>18}{'DIFERENCIA':>16}")
    for k, etq in CONCEPTOS + [("rem", "TOTAL REMUNERATIVO"), ("ta", "Total aportes"),
                               ("neto", "NETO A PAGAR")]:
        a, b = T(OK, k), T(IA, k)
        d = r2(b - a)
        print(f"  {etq:20s}{pes(a):>18}{pes(b):>18}{(pes(d) if abs(d) > 0.005 else ''):>16}")
    print(f"\nLa diferencia en el neto es de ${pes(dn)}: "
          f"{abs(dn) / T(OK, 'neto') * 100:.3f} % del total. Los errores se compensan.")
    print(f"Empleados mal liquidados: {len(AFECTADOS)} de {len(P['nomina'])} "
          f"({sum(1 for o, i in AFECTADOS if i['neto'] > o['neto'])} de mas, "
          f"{sum(1 for o, i in AFECTADOS if i['neto'] < o['neto'])} de menos)")
    print("\nTodo verificado. Las cifras para la clave estan en cifras-generadas.md")


if __name__ == "__main__":
    main()
