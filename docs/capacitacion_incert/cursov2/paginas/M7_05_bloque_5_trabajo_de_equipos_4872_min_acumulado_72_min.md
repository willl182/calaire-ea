# M7 — Página 05 — Bloque 5 — Trabajo de equipos — 48–72 min (acumulado: 72 min)

- **Sesión:** M7
- **Fuente:** [`modulos/M7_taller.md`](../modulos/M7_taller.md)
- **Tipo:** página/diapositiva del libreto

## Libreto

### Bloque 5 — Trabajo de equipos — 48–72 min (acumulado: 72 min)

Los equipos desarrollan la actividad de la sección 4 durante 24 min: lectura hasta el minuto 2; presupuesto hasta el 11; interpretación e informe hasta el 14; validación externa y alcance hasta el 16; transferencia a NOx hasta el 18; una fila EPA hasta el 22; revisión interna hasta el 24. El docente comprueba modelo, unidades, signo de covarianza, \(u_c\), \(U\) y redondeo. Se compactan lectura y discusión para incluir la tarjeta; no se reconstruye la regresión ni se realizan mediciones.

### Tarjeta breve — Validar datos no es calcular incertidumbre

Fuente: `USEPA - Appendix D Air Quality Handbook.pdf`, revisión 1, marzo de 2017, plantillas Ozone (p. física 5) y NO₂/NOx/NO (p. física 11), **Critical Criteria**. Selección de tres filas; las unidades ppb se conservan al leer la guía.

| Control | Frecuencia de la plantilla | Criterio de la plantilla | Procedencia indicada en la fila |
|---|---|---|---|
| O₃, QC de un punto | Cada 14 días | Magnitud de diferencia <7.1 % o <1.5 ppb, el límite mayor | Control/frecuencia: remisión a 40 CFR Part 58, App. A, §3.1; criterio: recomendación basada en DQO (§2.3.1.2) |
| NO₂/NOx/NO, QC de un punto | Cada 14 días | Magnitud de diferencia <15.1 % o <1.5 ppb, el límite mayor | Control/frecuencia: remisión a 40 CFR Part 58, App. A, §3.1.1; criterio: recomendación basada en DQO (§2.3.1.5) |
| NO₂, eficiencia del convertidor | Durante calibraciones multipunto, span y auditoría; cada 14 días | >96 %; la banda 96–104.1 % es recomendación | Control y >96 %: remisión a 40 CFR Part 50, App. F, §§1.5.10 y 2.4.10; frecuencia y banda: recomendación |

**Consigna, una fila por equipo (4 min):** identifique control, frecuencia y criterio; complete **evidencia / acción / periodo de datos potencialmente afectado** y señale qué parte remite al CFR y cuál es recomendación. Supuestos didácticos, no mediciones: falla el QC de O₃; falta el QC de NO₂ en plazo; la eficiencia supera 96 %, pero rebasa 104.1 %. Use `t₀` = último control satisfactorio pertinente, `t₁` = hallazgo y `t₂` = restablecimiento comprobado; indique qué evidencia permitiría acotar el intervalo.

**Tratamiento según la guía:** las tres filas son criterios críticos; los datos afectados se invalidan salvo justificación convincente y documentada (introducción, p. física 2). `t₀–t₂` es una ventana inicial de investigación, no una regla automática de invalidación; acótela con evidencia y considere el vencimiento si falta un control. La omisión de un chequeo exigido por CFR puede justificar invalidar datos asociados aun si se clasifica como operacional o sistemático (p. física 3).

Son referencias estadounidenses de 2017, sin comprobación de vigencia actual ni obligación local. En operación real, frecuencia, criterio, regla de decisión y tratamiento del periodo proceden del procedimiento aplicable. Un límite de QC no es \(u_c\) ni \(U\); una falla exige investigar validez, no aumentar \(U\) para aceptar datos.
