# M7 — Página 06 — Bloque 6 — Revisión cruzada y cierre — 72–85 min (acumulado: 85 min)

- **Sesión:** M7
- **Fuente:** [`modulos/M7_taller.md`](../modulos/M7_taller.md)
- **Tipo:** página/diapositiva del libreto

## Libreto

### Bloque 6 — Revisión cruzada y cierre — 72–85 min (acumulado: 85 min)

**Apoyo en el handout:** ver `handout_teorico_gum_o3.md`, §7.1 — Contenido mínimo, §7.2 — Forma de expresar resultado, §7.3 — Redondeo y §7.4 — Lista de comprobación, como pauta de la revisión cruzada del informe GUM §7.

**Distribución de los 13 min:** revisión cruzada (6), contraste de la tarjeta EPA (3), ficha de seguimiento (3) y cierre (1). Sustituye parte de la lectura de la lista; no añade actividad instrumental.

Cada equipo intercambia presupuesto e informe. Lista combinada GUM §7 + QUAM cap. 9, agrupada para la revisión:

1. mensurando inequívoco, resultado y unidad;
2. modelo, fuentes, correcciones, método y referencias;
3. \(u_c\) y \(U\) distinguidas, \(k\) y cobertura aproximada;
4. condiciones, alcance y asimetría, si aplica;
5. redondeo coherente y regla de decisión, si se declara conformidad;
6. dependencias, covarianzas con signo y ausencia de doble conteo.

No usar “95 % de confianza” sin marco. Redondear `U` a una o dos cifras significativas y resultado a misma posición. Separar resultado metrológico de decisión de conformidad. En la tarjeta EPA, contrastar **evidencia, acción y periodo afectado**, sin confundir remisión al CFR, recomendación de guía e incertidumbre del resultado; consultar SOL_M7, §6.

### Ficha breve — Del control a la revisión del presupuesto

Respaldo: `BS EN ISO_IEC 17025_2017.pdf`, §7.6 (contribuciones significativas; §7.6.3, nota 2, factores críticos bajo control) y §7.7.1 (registro que permita detectar tendencias), p. física 21; continuación de §7.7.1 y acciones de §7.7.3, p. física 22. Para laboratorios dentro de su alcance, la norma exige seguimiento planificado y revisado; no fija aquí frecuencias ni límites universales. **Frecuencia, criterio y regla de decisión: procedimiento aplicable**, identificado por versión en la ficha.

| Control | Criterio | Registro | Tendencia | Acción | Motivo para revisar modelo o incertidumbre |
|---|---|---|---|---|---|
| Cero/span, ejemplo ilustrativo E08 | Procedimiento aplicable, para el periodo y política de corrección | Ceros día 0/24 h/7 d: 0.20/0.75/1.65 nmol/mol; span corregido: 150.20/149.85/148.90 nmol/mol | Cero aumenta; respuesta de span disminuye | Investigar aun si cumple límites; conservar estado encontrado y evaluar periodo desde último control pertinente hasta restablecimiento comprobado | Revisar intervalo de corrección, término absoluto de cero y relativo de span; no duplicar efectos incluidos en precisión intermedia |
| Verificación E02 con `dataset_verificacion_multipunto.csv` **sintético** | Procedimiento aplicable: diferencias, residuos y estabilidad entre ciclos | A nominal 100, ciclos 1–3: `d=UUT−X≈−0.210/−0.569/+0.629 nmol/mol`; `X=(lectura_ref+0.4)/1.003` | Estas tres diferencias no muestran deriva monótona; revisar también todos los niveles y residuos | Conservar datos y corrección del certificado; continuar seguimiento; investigar estructura residual si aparece | Curvatura o cambio persistente exigirían revisar rango/modelo y pendiente; tres ciclos conformes no validan estabilidad anual |

Las cifras E08 son ilustrativas; las del dataset son sintéticas (ppb en el CSV, numéricamente equivalentes a nmol/mol). No son datos del caso KRISS ni validación independiente si se reutilizan para estimar componentes. Registrar también fecha, equipo, procedimiento/versión, responsable, periodo de datos evaluado y decisión. Un control fuera de criterio exige actuar para evitar informar resultados incorrectos; una tendencia dentro de límites justifica investigar, no invalidar automáticamente ni aumentar `U` para aceptar datos.

**Párrafo dictable:** “El presupuesto cuantifica incertidumbre; el control aporta evidencia de validez. Si cambian las condiciones o aparece una tendencia, investigamos su causa y el periodo afectado antes de mantener o revisar el modelo y sus componentes.”
