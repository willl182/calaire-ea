# Solución M3+ — Ejemplos Thermo Scientific 49i y HORIBA APOA-370

## 1. Enunciado resumido

Convierta en incertidumbres estándar las especificaciones documentales del Thermo Scientific Model 49i y del HORIBA APOA-370. Para cada entrada, identifique Tipo A/B, interpretación o PDF, divisor, unidad, periodo y posible solapamiento. Use, con propósito didáctico, un rango asignado de (0) a \(0.2\ \text{ppm}=0\) a \(200\ \text{ppb}\), coeficientes de sensibilidad unitarios e independencia entre las filas incluidas.

El Model 49i y el APOA-370 son **analizadores de ozono**, no generadores. Por tanto:

- se calcula un **subtotal documental del analizador** con ruido o sensibilidad, deriva de cero, linealidad y, cuando se incorpora, deriva de span;
- la exactitud del generador de ozono debe proceder del certificado o de la especificación de una fuente externa;
- no se asigna \(u_{\mathrm{gen}}=0\) por ausencia de información;
- el punto seleccionado solo se usa para una especificación proporcional al punto. No interviene en límites expresados respecto de la escala completa.

## 2. Fuentes y control documental

### 2.1 Thermo Scientific Model 49i

La [página oficial del producto 49i](https://www.thermofisher.com/order/catalog/product/49I) informa ruido de cero de \(0.25\ \text{ppb RMS}\), deriva de cero menor que \(1\ \text{ppb}\), deriva de span menor que \(1\ \%\) de escala completa por mes y linealidad de \(\pm1\ \%\) de escala completa. La [Table 1-1 del manual oficial](https://assets.thermofisher.com/TFS-Assets/EPM/manuals/EPM-manual-Model%2049i.pdf) completa las condiciones omitidas en la ficha web:

- ruido de cero: \(0.25\ \text{ppb RMS}\), con promedio de \(60\ \text{s}\);
- deriva de cero: \(<1\ \text{ppb}/24\ \text{h}\) y \(<2\ \text{ppb}/7\ \text{días}\);
- deriva de span: \(<1\ \%\) por mes, incluidos los transductores;
- linealidad: \(\pm1\ \%\) de escala completa.

La ficha web también muestra “precision: \(1\ \text{ppb}\)”. Esa cifra no se suma en este ejercicio porque la ficha no define allí con suficiente detalle su estadístico, condiciones ni cobertura, y podría solaparse con el ruido u otra medida de dispersión.

### 2.2 HORIBA APOA-370

Se adopta como fuente la [sección 10.2 del manual oficial del APOA-370](https://www.horiba.com/fileadmin/uploads/Process-Environmental/Documents/Manuals_US/Ambient/APOA-370_Operation_manual_e.pdf), que coincide con los datos suministrados para esta actividad:

- rangos estándar: (0) a \(0.1/0.2/0.5/1.0\ \text{ppm}\);
- sensibilidad mínima de detección para rangos de \(0.2\ \text{ppm}\) o menores: \(0.5\ \text{ppb}\ (2\sigma)\);
- reproducibilidad: \(\pm1.0\ \%\) de escala completa;
- linealidad: \(\pm1.0\ \%\) de escala completa;
- deriva de cero: \(\pm1.0\ \%\) de escala completa por día y \(\pm2.0\ \%\) por semana, con cambio de temperatura ambiente dentro de \(5\ ^\circ\text{C}\);
- deriva de span: los mismos límites diarios y semanales.

La tolerancia de ajuste de cero de \(\pm3500\) conteos no se convierte directamente a ppb: es un criterio interno de alarma y falta una función que relacione conteos con concentración. El parámetro `SPAN CONC.` tampoco es exactitud del generador; solo registra en el analizador la concentración nominal del gas aplicado.

> **Nota de versión:** algunas páginas regionales actuales de HORIBA muestran especificaciones diferentes —por ejemplo, límite de detección expresado como \(3\sigma\)—. No deben mezclarse versiones. Los cálculos siguientes corresponden exclusivamente al manual cuya sección 10.2 declara \(0.5\ \text{ppb}\ (2\sigma)\) y las derivas porcentuales indicadas arriba. Antes de usar el resultado para un equipo real debe confirmarse el manual aplicable a su modelo, número de serie y configuración.

## 3. Reglas de conversión

En los dos casos, las especificaciones de fabricante se tratan como evaluaciones **Tipo B**: la clasificación depende del método de evaluación —información documental— y no de que el efecto sea aleatorio o sistemático.

Las conversiones usadas son:

1. Valor RMS compatible con desviación estándar:

   \[
   u=x_{\mathrm{RMS}}.
   \]

2. Valor declarado como \(2\sigma\), bajo interpretación normal y centrada:

   \[
   u=\frac{x_{2\sigma}}{2}.
   \]

3. Límite bilateral \(\pm a\), modelado mediante PDF rectangular:

   \[
   u=\frac{a}{\sqrt3}.
   \]

4. Combinación didáctica bajo independencia y \(c_i=1\):

   \[
   u_c=\sqrt{\sum_i u_i^2}.
   \]

La normalidad de las dos primeras entradas y la independencia de todas las filas son supuestos didácticos que deben comprobarse o reemplazarse con evidencia del sistema real.

### 3.1 Ruido RMS frente a límite o sensibilidad mínima de detección

El ruido y el límite de detección no son dos componentes que deban sumarse automáticamente:

- el **ruido RMS** o una desviación estándar caracteriza la dispersión de las indicaciones bajo condiciones definidas;
- el **límite de detección** es un umbral de desempeño: indica aproximadamente qué concentración puede distinguirse, pero no constituye por sí mismo un intervalo de error;
- por tanto, un límite de detección no se modela automáticamente como rectangular ni se divide por $\sqrt3$;
- si el fabricante define explícitamente el límite como $L=k\sigma$, puede recuperarse una estimación provisional de la dispersión mediante $u\approx\sigma=L/k$;
- esa estimación **sustituye temporalmente** la fila de ruido cuando no hay otra evidencia: nunca se suma además de un RMS que describa la misma dispersión.

La decisión documental puede resumirse así:

```text
¿Existe ruido RMS o una desviación estándar pertinente?
├─ Sí → usarlo directamente como u_ruido.
│       No sumar además el límite de detección.
└─ No
   ├─ ¿El límite está definido explícitamente como kσ?
   │  └─ Sí → puede usarse L/k como aproximación Tipo B provisional.
   └─ No → no convertirlo en incertidumbre; medir el ruido como Tipo A.
```

Aplicación a los equipos discutidos:

| Equipo | Información documental | Decisión para la incertidumbre |
|---|---|---|
| Thermo 49C | Ruido de cero $0.5\ \text{ppb RMS}$ y límite detectable $1.0\ \text{ppb}$ | Usar $u_{\mathrm{ruido}}=0.5\ \text{ppb}$; el límite detectable no se agrega como otra fila |
| Thermo 49i | Ruido de cero $0.25\ \text{ppb RMS}$ y límite detectable $0.5\ \text{ppb}$ | Usar $u_{\mathrm{ruido}}=0.25\ \text{ppb}$; el límite detectable no se agrega como otra fila |
| HORIBA APOA-370, versión documental de este caso | No declara explícitamente ruido RMS; declara $0.5\ \text{ppb}\ (2\sigma)$ | En el ejercicio puede usarse $0.5/2=0.25\ \text{ppb}$ como aproximación Tipo B; en un presupuesto real se recomienda sustituirla por ruido medido |

Los valores del 49C proceden de la tabla de especificaciones del [*Model 49C Instruction Manual*, P/N 9999, 26 de abril de 2004](https://paperzz.com/doc/6777166/model-49c). El límite detectable coincide numéricamente con dos veces el RMS, pero el manual no lo etiqueta expresamente como $2\sigma$; por ello, el presupuesto usa el RMS y no infiere ni agrega una segunda componente.

Para obtener experimentalmente el dato faltante del APOA-370 se alimenta aire cero estable, se registran indicaciones con el mismo tiempo de promedio del mensurando y se calcula:

\[
s=\sqrt{\frac{\sum_{i=1}^{n}(x_i-\bar{x})^2}{n-1}}.
\]

Para una indicación individual con ese tiempo de promedio:

\[
u_{\mathrm{ruido}}=s.
\]

Si el resultado es la media de toda la serie y existe autocorrelación, se usa $u(\bar{x})=s/\sqrt{n_{\mathrm{ef}}}$, no necesariamente $s/\sqrt n$. La media de cero $\bar{x}$ y la dispersión $s$ deben mantenerse conceptualmente separadas: calcular la raíz de la media de $x_i^2$ respecto de cero incluiría simultáneamente desplazamiento y ruido.

En consecuencia, linealidad y deriva sí pueden incorporarse como límites de posibles errores —con la PDF justificada—, mientras que el límite de detección se conserva normalmente como característica de desempeño. Solo aporta una estimación de $u$ cuando existe una relación documental explícita con $\sigma$ y no hay una estimación de ruido más pertinente.

## 4. Ejemplo A — Thermo Scientific Model 49i

### 4.1 Datos del caso

- rango asignado: 0 a 0.2 ppm, equivalente a 0 a 200 ppb;
- punto de verificación propuesto: \(120\ \text{ppb}\);
- ruido de cero: \(0.25\ \text{ppb RMS}\), promedio de \(60\ \text{s}\);
- deriva de cero: \(<1\ \text{ppb}/24\ \text{h}\);
- linealidad: \(\pm1\ \%\) de escala completa;
- deriva de span: \(<1\ \%\) de escala completa por mes, incluidos los transductores;
- exactitud del generador externo: no suministrada.

El punto de \(120\ \text{ppb}\) describe el nivel de trabajo, pero no aparece en las cuatro conversiones siguientes porque las dos entradas porcentuales se refieren a escala completa.

### 4.2 Ruido de cero

Como supuesto didáctico, el valor RMS se interpreta como desviación estándar de una indicación promediada durante \(60\ \text{s}\):

\[
u_{\mathrm{ruido},49i}=0.25\ \text{ppb}.
\]

No se divide por \(\sqrt3\), porque no es un límite rectangular. Tampoco se divide por \(\sqrt n\), porque la ficha ya caracteriza la salida con su promedio declarado de \(60\ \text{s}\).

### 4.3 Deriva de cero en 24 h

El límite se representa mediante un intervalo simétrico de semiancho \(1\ \text{ppb}\) y PDF rectangular:

\[
u_{\mathrm{cero},49i}
=\frac{1\ \text{ppb}}{\sqrt3}
=0.57735\ \text{ppb}
\approx0.577\ \text{ppb}.
\]

La componente conserva la condición temporal de \(24\ \text{h}\); no representa automáticamente una semana ni un mes.

### 4.4 Linealidad

Con \(FS=200\ \text{ppb}\):

\[
a_{\mathrm{lin},49i}=0.01(200\ \text{ppb})=2.0\ \text{ppb},
\]

\[
u_{\mathrm{lin},49i}
=\frac{2.0\ \text{ppb}}{\sqrt3}
=1.15470\ \text{ppb}
\approx1.155\ \text{ppb}.
\]

No se usa \(0.01(120\ \text{ppb})\), porque la especificación es porcentaje de escala completa y no porcentaje de la lectura.

### 4.5 Deriva de span por mes

Para el mismo rango asignado y conservando el periodo documental de un mes:

\[
a_{\mathrm{span},49i}=0.01(200\ \text{ppb})=2.0\ \text{ppb},
\]

\[
u_{\mathrm{span},49i}
=\frac{2.0\ \text{ppb}}{\sqrt3}
=1.15470\ \text{ppb}
\approx1.155\ \text{ppb}.
\]

El límite mensual no se transforma en un límite diario mediante una simple división entre 30: hace falta un modelo temporal o datos de verificaciones.

### 4.6 Subtotal documental del analizador

Bajo el supuesto didáctico de independencia entre las cuatro filas:

\[
\begin{aligned}
u_{\mathrm{analizador},49i}
&=\sqrt{0.25^2+0.57735^2+1.15470^2+1.15470^2}\\
&=\sqrt{3.0625\ \text{ppb}^2}\\
&=1.750\ \text{ppb}.
\end{aligned}
\]

Este valor es un subtotal didáctico, no una incertidumbre completa de medición: no incluye generador o patrón, certificado de calibración, aire cero, línea, ambiente ni cobertura demostrada por datos propios.

### 4.7 Tabla resuelta — Model 49i

| Componente | Información original | Tipo | PDF o interpretación | Conversión | \(u_i\) (ppb) | Condición o advertencia |
|---|---|---|---|---|---:|---|
| Ruido de cero | \(0.25\ \text{ppb RMS}\) | B | Normal, supuesto compatible | divisor (1) | 0.250 | Promedio de 60 s |
| Deriva de cero | \(<1\ \text{ppb}/24\ \text{h}\) | B | Rectangular | \(1/\sqrt3\) | 0.577 | Válida para 24 h |
| Linealidad | \(\pm1\ \%\ FS\) | B | Rectangular | \(0.01(200)/\sqrt3\) | 1.155 | Se aplica a FS, no a 120 ppb |
| Deriva de span | \(<1\ \%\ FS/mes\) | B | Rectangular | \(0.01(200)/\sqrt3\) | 1.155 | Incluye transductores; periodo mensual |
| Generador externo | No suministrada | — | No evaluable | Requiere certificado o especificación | — | No pertenece al 49i analizador |

## 5. Ejemplo B — HORIBA APOA-370

### 5.1 Datos del caso

- rango asignado: 0 a 0.2 ppm, equivalente a 0 a 200 ppb;
- concentración de span registrada como ejemplo: \(0.0900\ \text{ppm}=90.0\ \text{ppb}\);
- sensibilidad mínima de detección: \(0.5\ \text{ppb}\ (2\sigma)\);
- deriva de cero: \(\pm1\ \%\ FS/\text{día}\);
- linealidad: \(\pm1\ \%\ FS\);
- deriva de span: \(\pm1\ \%\ FS/\text{día}\);
- exactitud del generador externo: no suministrada.

El valor `SPAN CONC. = 0.0900 ppm` es una entrada nominal del menú. No demuestra que el ozonizador externo produzca \(90.0\ \text{ppb}\) con una exactitud particular.

### 5.2 Sensibilidad mínima de detección

“Sensibilidad mínima de detección” no es sinónimo estricto de “ruido de cero”. Solo para practicar la conversión y bajo interpretación normal:

\[
u_{\mathrm{sens},APOA}
=\frac{0.5\ \text{ppb}}{2}
=0.250\ \text{ppb}.
\]

Esta es la **alternativa provisional Tipo B** elegida para el ejercicio; no demuestra que el APOA-370 tenga un ruido RMS documental de $0.25\ \text{ppb}$. En un presupuesto real debe aclararse cómo se obtuvo $2\sigma$, el tiempo de promedio, la condición de cero y si la cifra ya está representada por repetibilidad o precisión intermedia. La alternativa estricta es omitir esta fila, declarar el vacío documental y sustituirla por la desviación estándar de una serie de aire cero.

### 5.3 Deriva de cero diaria

Con \(FS=200\ \text{ppb}\), el semiancho absoluto es:

\[
a_{\mathrm{cero},APOA}=0.01(200\ \text{ppb})=2.0\ \text{ppb}.
\]

Usando una PDF rectangular:

\[
u_{\mathrm{cero},APOA}
=\frac{2.0\ \text{ppb}}{\sqrt3}
=1.15470\ \text{ppb}
\approx1.155\ \text{ppb}.
\]

Este valor corresponde a un día y a un cambio de temperatura ambiente dentro de \(5\ ^\circ\text{C}\). El límite semanal es distinto y no se combina simultáneamente con el diario para el mismo intervalo de uso.

### 5.4 Linealidad

\[
a_{\mathrm{lin},APOA}=0.01(200\ \text{ppb})=2.0\ \text{ppb},
\]

\[
u_{\mathrm{lin},APOA}
=\frac{2.0\ \text{ppb}}{\sqrt3}
=1.15470\ \text{ppb}
\approx1.155\ \text{ppb}.
\]

La operación usa \(200\ \text{ppb}\), no el punto registrado de \(90\ \text{ppb}\), porque la especificación es porcentaje de escala completa.

### 5.5 Deriva de span diaria

El manual declara para span el mismo límite porcentual diario:

\[
a_{\mathrm{span},APOA}=0.01(200\ \text{ppb})=2.0\ \text{ppb},
\]

\[
u_{\mathrm{span},APOA}
=\frac{2.0\ \text{ppb}}{\sqrt3}
=1.15470\ \text{ppb}
\approx1.155\ \text{ppb}.
\]

Esta fila describe estabilidad del analizador frente a una entrada span; no es exactitud del generador aplicado.

### 5.6 Subtotales documentales

Si se usan **solo los tres datos originalmente listados** —sensibilidad, deriva de cero y linealidad—:

\[
\begin{aligned}
u_{\mathrm{subtotal},APOA,3}
&=\sqrt{0.25^2+1.15470^2+1.15470^2}\\
&=\sqrt{2.72917\ \text{ppb}^2}\\
&=1.652\ \text{ppb}.
\end{aligned}
\]

Para formar un paralelo de cuatro filas con el 49i se incorpora la **deriva de span diaria**, también declarada en la misma sección del manual:

\[
\begin{aligned}
u_{\mathrm{analizador},APOA,4}
&=\sqrt{0.25^2+1.15470^2+1.15470^2+1.15470^2}\\
&=\sqrt{4.0625\ \text{ppb}^2}\\
&=2.016\ \text{ppb}.
\end{aligned}
\]

Los dos resultados son subtotales didácticos. El de cuatro filas no se acepta automáticamente en un presupuesto real sin estudiar correlación y solapamiento entre sensibilidad, reproducibilidad, linealidad y derivas.

Si se adopta el enfoque documental estricto y se omite la aproximación obtenida de la sensibilidad mínima, el subtotal de deriva de cero, linealidad y deriva de span es:

\[
u_{\mathrm{analizador},APOA,\mathrm{sin\ aproximacion}}
=\sqrt{1.15470^2+1.15470^2+1.15470^2}
=2.000\ \text{ppb}.
\]

La diferencia entre $2.000\ \text{ppb}$ y $2.016\ \text{ppb}$ no resuelve cuál enfoque es metrológicamente correcto: la decisión depende de la definición y pertinencia de la evidencia, no de cuánto cambie el total.

### 5.7 Tabla resuelta — APOA-370

| Componente | Información original | Tipo | PDF o interpretación | Conversión | \(u_i\) (ppb) | Condición o advertencia |
|---|---|---|---|---|---:|---|
| Sensibilidad mínima | \(0.5\ \text{ppb}\ (2\sigma)\) | B provisional | Normal, supuesto compatible | (0.5/2) | 0.250 | Sustituto didáctico; no equivale automáticamente a ruido de cero |
| Deriva de cero | \(\pm1\ \%\ FS/\text{día}\) | B | Rectangular | \(0.01(200)/\sqrt3\) | 1.155 | Cambio de ambiente dentro de 5 °C |
| Linealidad | \(\pm1\ \%\ FS\) | B | Rectangular | \(0.01(200)/\sqrt3\) | 1.155 | Se aplica a FS, no a 90 ppb |
| Deriva de span | \(\pm1\ \%\ FS/\text{día}\) | B | Rectangular | \(0.01(200)/\sqrt3\) | 1.155 | No es exactitud del generador |
| Generador externo | No suministrada | — | No evaluable | Requiere certificado o especificación | — | No pertenece al APOA-370 |

## 6. Cómo incorporar el generador cuando exista evidencia

Para cualquiera de los dos analizadores, si un certificado o manual de la fuente externa declara un límite bilateral de \(\pm g\ \%\) del punto seleccionado \(C_{\mathrm{set}}\), y una PDF rectangular es justificable:

\[
u_{\mathrm{gen}}
=\frac{(g/100)C_{\mathrm{set}}}{\sqrt3}.
\]

Entonces, únicamente si se ha revisado independencia y cobertura:

\[
u_{\mathrm{sistema},49i}
=\sqrt{(1.750\ \text{ppb})^2+u_{\mathrm{gen}}^2+u_{\mathrm{otras}}^2},
\]

\[
u_{\mathrm{sistema},APOA}
=\sqrt{(2.016\ \text{ppb})^2+u_{\mathrm{gen}}^2+u_{\mathrm{otras}}^2}.
\]

Los puntos de \(120\ \text{ppb}\) y \(90\ \text{ppb}\) solo entrarían mediante esta fórmula si la especificación real del generador estuviera expresada respecto del setpoint. El intervalo configurable de `SPAN CONC.` no sustituye esa evidencia.

## 7. Comparación y cobertura

| Aspecto | Thermo 49i | HORIBA APOA-370 | Decisión metrológica |
|---|---|---|---|
| Primera cifra | Ruido de cero \(0.25\ \text{ppb RMS}\), 60 s | Sensibilidad mínima \(0.5\ \text{ppb}\ (2\sigma)\) | Ambas dan \(0.25\ \text{ppb}\) bajo los supuestos, pero no son magnitudes automáticamente equivalentes |
| Deriva de cero usada | \(<1\ \text{ppb}/24\ \text{h}\) | \(\pm1\ \%\ FS/\text{día}=\pm2\ \text{ppb}/\text{día}\) | Comparables solo tras conservar condiciones y significado del límite |
| Linealidad a 200 ppb FS | \(\pm2\ \text{ppb}\) | \(\pm2\ \text{ppb}\) | Coincidencia numérica, no prueba de comportamiento idéntico |
| Deriva de span usada | \(<1\ \%\ FS/\text{mes}\) | \(\pm1\ \%\ FS/\text{día}\) | Los periodos son diferentes; no comparar como si fueran homólogos |
| Generador integrado | No | No | Usar fuente y certificado externos |
| Subtotal de cuatro filas | \(1.750\ \text{ppb}\) | \(2.016\ \text{ppb}\) | Valores didácticos; no son incertidumbres completas ni base suficiente para escoger equipo |

Si se dispone de precisión intermedia obtenida con verificaciones que incluyan el mismo promedio, derivas y condiciones:

- la fila de ruido o sensibilidad no se mantiene automáticamente;
- las derivas de cero y span no se mantienen automáticamente si el periodo y los cambios pertinentes ya están cubiertos;
- la linealidad se conserva solo si la precisión intermedia no incorpora respuesta multipunto en el intervalo;
- la contribución del patrón o generador externo se mantiene si no está cubierta por la evidencia experimental;
- no se suma además la reproducibilidad declarada del APOA-370 sin definir primero qué efectos representa.

Un presupuesto híbrido puede expresarse como:

\[
u_c^2=u_{PI}^2+u_{\mathrm{patrón/generador}}^2+u_{\mathrm{externas\ no\ cubiertas}}^2.
\]

## 8. Resultado final destacado

> **Thermo 49i, FS = 200 ppb:** \(u_{\mathrm{ruido}}=0.250\ \text{ppb}\), \(u_{\mathrm{cero,24h}}=0.577\ \text{ppb}\), \(u_{\mathrm{linealidad}}=1.155\ \text{ppb}\) y \(u_{\mathrm{span,mes}}=1.155\ \text{ppb}\); subtotal didáctico \(u_{\mathrm{analizador}}=1.750\ \text{ppb}\).
>
> **HORIBA APOA-370, FS = 200 ppb:** \(u_{\mathrm{sensibilidad}}=0.250\ \text{ppb}\), \(u_{\mathrm{cero,día}}=1.155\ \text{ppb}\), \(u_{\mathrm{linealidad}}=1.155\ \text{ppb}\) y \(u_{\mathrm{span,día}}=1.155\ \text{ppb}\); subtotal de las tres filas suministradas \(=1.652\ \text{ppb}\) y subtotal paralelo de cuatro filas \(=2.016\ \text{ppb}\).
>
> Ninguno incluye exactitud del generador. Esa fila queda pendiente hasta disponer de evidencia de la fuente externa; ausencia de dato no significa incertidumbre cero.

### 8.1 Tabla comparativa final — subtotal documental del analizador

| Entrada | Thermo 49i: \(u_i\) (ppb) | HORIBA APOA-370: \(u_i\) (ppb) |
|---|---:|---:|
| Ruido o sensibilidad | 0.250 — RMS, promedio de 60 s | 0.250 — obtenido de \(0.5\ \text{ppb}\ (2\sigma)\); provisional |
| Deriva de cero | 0.577 — límite de 1 ppb en 24 h | 1.155 — 1 % FS por día |
| Linealidad | 1.155 — 1 % FS | 1.155 — 1 % FS |
| Deriva de span | 1.155 — 1 % FS por mes | 1.155 — 1 % FS por día |
| **Subtotal de cuatro filas** | **1.750** | **2.016** |

> **Alcance:** estos valores son subtotales documentales didácticos del analizador. No incluyen incertidumbre del generador o patrón externo, certificado, línea de muestreo, aire cero, ambiente ni otras fuentes del sistema. Tampoco demuestran que las filas sean independientes o estén libres de doble conteo. Las diferencias de periodo y significado impiden usar la tabla, por sí sola, para concluir que un analizador es metrológicamente superior al otro.

## 9. Criterios de valoración

### Completa

- clasifica como Tipo B las conversiones basadas en fichas o manuales;
- distingue RMS, \(2\sigma\) y límite rectangular y aplica divisores (1), (2) y \(\sqrt3\), respectivamente;
- usa \(FS=200\ \text{ppb}\) para porcentajes de escala completa;
- conserva \(24\ \text{h}\), día, semana y mes como condiciones diferentes;
- no aplica los porcentajes FS a \(120\ \text{ppb}\) o \(90\ \text{ppb}\);
- identifica que el 49i y el APOA-370 no son generadores;
- no convierte \(\pm3500\) conteos ni el campo `SPAN CONC.` en incertidumbre de concentración;
- no suma el límite de detección como una fila adicional cuando ya se usa el ruido RMS o una estimación derivada de $k\sigma$;
- presenta los subtotales como ejercicios didácticos y advierte sobre cobertura, correlación y doble conteo.

### Parcial

- realiza correctamente la mayoría de conversiones, pero omite una condición temporal, unidad o supuesto;
- obtiene valores cercanos por redondeo, pero no distingue con claridad sensibilidad mínima de ruido RMS;
- reconoce que falta el generador, pero no muestra cómo incorporarlo cuando exista evidencia.

### Incorrecta

- divide el RMS por \(\sqrt3\) o trata \(0.5\ \text{ppb}\ (2\sigma)\) como \(u=0.5\ \text{ppb}\);
- calcula linealidad con el punto seleccionado en vez de la escala completa;
- convierte una deriva mensual en diaria por división automática;
- atribuye exactitud de generación al 49i o al APOA-370;
- usa `SPAN CONC. = 0.0900 ppm` como prueba de exactitud del gas;
- trata el límite de detección como un intervalo rectangular o lo suma además del ruido RMS;
- mezcla especificaciones de distintas versiones del APOA-370;
- suma ruido, sensibilidad, reproducibilidad y precisión intermedia sin auditar su cobertura.

## 10. Notas para el instructor

- La igualdad numérica \(0.5/2=0.25\ \text{ppb}\) no vuelve equivalentes la sensibilidad mínima del APOA-370 y el ruido RMS de \(60\ \text{s}\) del 49i.
- El ejemplo muestra por qué una lista de ficha técnica no es todavía un presupuesto: faltan definición del mensurando, evidencia del patrón, condiciones reales y mapa de cobertura.
- Puede pedirse al grupo que repita el cálculo con \(FS=100\ \text{ppb}\). Las filas porcentuales se reducen a la mitad; las filas absolutas no.
- La reproducibilidad de \(\pm1\ \%\ FS\) del APOA-370 se deja fuera del subtotal para evitar sumarla mecánicamente con la sensibilidad y las derivas. Su inclusión exigiría definir el resultado y demostrar que aporta una componente no cubierta.
- Los subtotales sirven para practicar conversiones. No deben usarse para afirmar que un equipo es metrológicamente superior al otro.
