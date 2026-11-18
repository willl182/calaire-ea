# Solución M4 — Presupuesto Tipo B del analizador a 120 nmol/mol

## 1. Enunciado resumido

Construya el presupuesto Tipo B del analizador 49i para una indicación de 120 nmol/mol, usando numéricamente 120 ppb, escala completa de 200 ppb, coeficientes de sensibilidad unitarios e independencia entre componentes. Calcule el total, ordene las contribuciones, audite las filas marcadas como **SUPUESTO**, construya diagrama causal, clasifique cobertura/calidad de evidencia, proponga reemplazo de tres filas, describa presupuesto híbrido y evalúe cualitativamente dependencia con nivel. Realice comparación con APOA-370 sin formar total para este último.

## 2. Solución paso a paso

### 1. Modelo y conversiones

Para cada componente expresado directamente en ppb equivalentes:

\[
u_i(y)=|c_i|u(x_i), \qquad c_i=1.
\]

Las conversiones aplicables son:

- cifra RMS tratada como incertidumbre estándar: \(u=x\);
- límite bilateral \(\pm a\), con PDF rectangular: \(u=a/\sqrt{3}\);
- incertidumbre expandida de certificado: \(u=U/k\).

La combinación de componentes independientes y la participación en la varianza son:

\[
u_c(y)=\sqrt{\sum_i u_i^2(y)},
\qquad
p_i=100\frac{u_i^2(y)}{u_c^2(y)}.
\]

### 2. Conversión de cada entrada

La transformación no se hace directamente desde la especificación hasta el
resultado final. Para cada fila se conserva esta cadena:

\[
\boxed{\text{dato original}\rightarrow a_i\rightarrow u(x_i)
\rightarrow u_i(y)=|c_i|u(x_i)\rightarrow u_i^2(y)\rightarrow p_i}
\]

donde $a_i$ es el semiancho del intervalo cuando aplica, $u(x_i)$ es la
incertidumbre estándar de la entrada, $u_i(y)$ es su contribución estándar al
mensurando, $u_i^2(y)$ es su aporte a la varianza y

\[
p_i=100\frac{u_i^2(y)}{\sum_j u_j^2(y)}.
\]

En este ejercicio todas las entradas ya están expresadas en ppb equivalentes y
$c_i=1$. Por ello $u_i(y)$ tiene el mismo valor numérico que $u(x_i)$,
pero se muestran ambos pasos para no ocultar la propagación. Los porcentajes se
calculan al final con \(\sum_j u_j^2(y)=3.0632\ \text{ppb}^2\).

1. **Ruido RMS**

   La cifra RMS ya representa una desviación estándar bajo las condiciones
   declaradas; por tanto, su divisor es 1:

   \[
   0.25\ \text{ppb RMS}
   \rightarrow u(x_1)=\frac{0.25}{1}=0.2500\ \text{ppb},
   \]

   \[
   u_1(y)=|1|(0.2500)=0.2500\ \text{ppb},
   \qquad
   u_1^2(y)=(0.2500)^2=0.0625\ \text{ppb}^2,
   \]

   \[
   p_1=100\frac{0.0625}{3.0632}=2.04\%.
   \]

2. **Deriva de cero en 24 h**, límite de 1.0 ppb, rectangular

   El valor informado es el semiancho \(a_2=1.0\ \text{ppb}\) del intervalo
   \([-1.0,+1.0]\ \text{ppb}\):

   \[
   \pm1.0\ \text{ppb}
   \rightarrow u(x_2)=\frac{a_2}{\sqrt3}
   =\frac{1.0}{\sqrt3}=0.5774\ \text{ppb},
   \]

   \[
   u_2(y)=|1|(0.5774)=0.5774\ \text{ppb},
   \qquad
   u_2^2(y)=\left(\frac{1.0}{\sqrt3}\right)^2
   =\frac{1.0^2}{3}=0.3333\ \text{ppb}^2,
   \]

   \[
   p_2=100\frac{0.3333}{3.0632}=10.88\%.
   \]

3. **Deriva de span en 24 h**, entrada precargada como 1 % de la lectura de 120 ppb, rectangular

   Primero se transforma el porcentaje en un límite absoluto. Ese límite es el
   semiancho de un intervalo rectangular:

   \[
   1\%\ \text{de la lectura}
   \rightarrow a_3=\frac{1}{100}(120)=1.2\ \text{ppb},
   \]

   \[
   u(x_3)=\frac{a_3}{\sqrt3}
   =\frac{1.2}{\sqrt3}=0.6928\ \text{ppb},
   \]

   \[
   u_3(y)=|1|(0.6928)=0.6928\ \text{ppb},
   \qquad
   u_3^2(y)=\frac{1.2^2}{3}=0.4800\ \text{ppb}^2,
   \]

   \[
   p_3=100\frac{0.4800}{3.0632}=15.67\%.
   \]

4. **Linealidad**, 1 % de la escala completa de 200 ppb, rectangular

   Aquí el porcentaje se aplica a la escala completa, no a la lectura de
   120 ppb:

   \[
   1\%\ \text{FS}
   \rightarrow a_4=\frac{1}{100}(200)=2.0\ \text{ppb},
   \]

   \[
   u(x_4)=\frac{a_4}{\sqrt3}
   =\frac{2.0}{\sqrt3}=1.1547\ \text{ppb},
   \]

   \[
   u_4(y)=|1|(1.1547)=1.1547\ \text{ppb},
   \qquad
   u_4^2(y)=\frac{2.0^2}{3}=1.3333\ \text{ppb}^2,
   \]

   \[
   p_4=100\frac{1.3333}{3.0632}=43.53\%.
   \]

5. **Efecto de presión**, límite equivalente de 0.36 ppb, rectangular

   La conversión física de presión a ppb ya viene incorporada en el dato del
   ejercicio. Solo queda estandarizar el límite bilateral:

   \[
   \pm0.36\ \text{ppb}
   \rightarrow a_5=0.36\ \text{ppb}
   \rightarrow u(x_5)=\frac{0.36}{\sqrt3}=0.2078\ \text{ppb},
   \]

   \[
   u_5(y)=|1|(0.2078)=0.2078\ \text{ppb},
   \qquad
   u_5^2(y)=\frac{0.36^2}{3}=0.0432\ \text{ppb}^2,
   \]

   \[
   p_5=100\frac{0.0432}{3.0632}=1.41\%.
   \]

6. **Resolución**, incremento de 0.1 ppb tratado como intervalo de redondeo, con semiancho de 0.05 ppb y PDF rectangular

   En esta fila hay dos divisiones distintas: primero se obtiene el semiancho
   del intervalo de redondeo y después se estandariza la PDF rectangular:

   \[
   \Delta=0.1\ \text{ppb}
   \rightarrow a_6=\frac{\Delta}{2}=\frac{0.1}{2}=0.05\ \text{ppb},
   \]

   \[
   u(x_6)=\frac{a_6}{\sqrt3}
   =\frac{0.05}{\sqrt3}
   =\frac{0.1}{2\sqrt3}=0.0289\ \text{ppb},
   \]

   \[
   u_6(y)=|1|(0.0289)=0.0289\ \text{ppb},
   \qquad
   u_6^2(y)=\frac{0.05^2}{3}=0.000833\ \text{ppb}^2,
   \]

   \[
   p_6=100\frac{0.000833}{3.0632}=0.027\%.
   \]

7. **Certificado de calibración**, \(U=1.8\) ppb y \(k=2\)

   El certificado ya declara una incertidumbre expandida. No se asigna otra
   PDF: se recupera la incertidumbre estándar usando su factor de cobertura:

   \[
   U=1.8\ \text{ppb},\ k=2
   \rightarrow u(x_7)=\frac{U}{k}=\frac{1.8}{2}=0.9000\ \text{ppb},
   \]

   \[
   u_7(y)=|1|(0.9000)=0.9000\ \text{ppb},
   \qquad
   u_7^2(y)=(0.9000)^2=0.8100\ \text{ppb}^2,
   \]

   \[
   p_7=100\frac{0.8100}{3.0632}=26.44\%.
   \]

Como control aritmético, la suma de los porcentajes sin redondear es 100 %.

### 3. Presupuesto, contribuciones y ranking

| Ranking | Componente | Dato de entrada | PDF y divisor | \(u_i(y)\) (ppb) | \(u_i^2\) (ppb²) | Varianza (%) |
|---:|---|---:|---|---:|---:|---:|
| 1 | Linealidad | 2.0 ppb | rectangular, \(\sqrt3\) | 1.1547 | 1.3333 | **43.5** |
| 2 | Certificado de calibración | \(U=1.8\) ppb, \(k=2\) | incertidumbre expandida, divisor \(k=2\) | 0.9000 | 0.8100 | **26.4** |
| 3 | Deriva de span 24 h | 1.2 ppb | rectangular, \(\sqrt3\) | 0.6928 | 0.4800 | **15.7** |
| 4 | Deriva de cero 24 h | 1.0 ppb | rectangular, \(\sqrt3\) | 0.5774 | 0.3333 | 10.9 |
| 5 | Ruido RMS | 0.25 ppb | normal, 1 | 0.2500 | 0.0625 | 2.0 |
| 6 | Efecto de presión | 0.36 ppb | rectangular, \(\sqrt3\) | 0.2078 | 0.0432 | 1.4 |
| 7 | Resolución | semiancho 0.05 ppb | rectangular, \(\sqrt3\) | 0.0289 | 0.0008 | 0.03 |
|  | **Suma** |  |  |  | **3.0632** | **100.0** |

El ranking es matemático: ordena las contribuciones incluidas, pero no demuestra que una entrada sea válida, pertinente o independiente.

### 4. Incertidumbre estándar combinada, expandida y relativa

Antes de extraer la raíz, se suman las siete **varianzas**, no las siete
incertidumbres estándar:

\[
\begin{aligned}
\sum_i u_i^2(y)
&=0.0625+0.3333+0.4800+1.3333\\
&\quad+0.0432+0.000833+0.8100\\
&=3.0632\ \text{ppb}^2.
\end{aligned}
\]

Sustituyendo los valores no redondeados en la combinación cuadrática:

\[
\begin{aligned}
u_c
&=\sqrt{0.25^2+
\left(\frac{1.0}{\sqrt3}\right)^2+
\left(\frac{1.2}{\sqrt3}\right)^2+
\left(\frac{2.0}{\sqrt3}\right)^2+
\left(\frac{0.36}{\sqrt3}\right)^2+
\left(\frac{0.05}{\sqrt3}\right)^2+
\left(\frac{1.8}{2}\right)^2}\\
&=\sqrt{3.0632\ \text{ppb}^2}\\
&=1.7502\ \text{ppb}\approx1.75\ \text{ppb}.
\end{aligned}
\]

Con grados de libertad infinitos, el factor de cobertura al nivel previsto es aproximadamente \(k=2\):

\[
U=ku_c=2(1.7502\ \text{ppb})=3.5004\ \text{ppb}\approx3.5\ \text{ppb}.
\]

La incertidumbre expandida relativa respecto de 120 ppb es:

\[
W=100\frac{U}{y}
=100\frac{3.5004\ \text{ppb}}{120\ \text{ppb}}
=2.917\%\approx2.9\%.
\]

### 5. Auditoría de las filas **SUPUESTO**

| Fila | Auditoría | Decisión para el ejercicio | Acción necesaria para un presupuesto defendible |
|---|---|---|---|
| Deriva de span 24 h | **Interpretación no respaldada.** La entrada usa 1 % de 120 ppb en 24 h, pero la especificación real del 49i es menor que 1 % **por mes**, incluyendo la deriva de transductores. También debe declararse con claridad si el porcentaje se aplica a la lectura o a la escala completa. | Se conserva sin modificar para reproducir el caso 1 y se marca como supuesto didáctico. | Sustituirla por el periodo correcto mediante un modelo temporal justificado o, preferiblemente, por datos de verificaciones de span del sistema real. No convertir “por mes” en “por 24 h” solo cambiando la etiqueta. |
| Efecto de presión | **Fuente adicional requerida.** El equivalente de 0.36 ppb no procede de la Table 1-1 citada. Falta documentar el cambio de presión considerado y el coeficiente que lo convierte a ppb. | Se mantiene como límite rectangular de 0.36 ppb únicamente para ejecutar el caso. | Aportar manual, estudio o ensayo que documente el intervalo de presión, la función de influencia, las condiciones y la posible inclusión del efecto en la calibración. |
| Resolución | **Fuente adicional requerida.** La cifra de 0.1 ppb no procede de la Table 1-1 citada. Además, debe confirmarse que representa el incremento digital; solo entonces es coherente usar un error de redondeo entre \(-0.05\) y \(+0.05\) ppb. | Se usa semiancho de 0.05 ppb y PDF rectangular. | Verificar la resolución en la documentación aplicable y evitar confundir resolución, ruido, sensibilidad mínima y límite de detección. Revisar solapamiento con otros componentes. |
| Certificado de calibración | **Fuente adicional requerida.** \(U=1.8\) ppb con \(k=2\) es una entrada supuesta y no una especificación de la Table 1-1. | Se convierte correctamente a \(u=0.9\) ppb. | Consultar el certificado real: mensurando, nivel, vigencia, trazabilidad, factor de cobertura y alcance. Confirmar si ya incorpora repetibilidad, presión, temperatura u otros efectos para impedir doble conteo. |

La deriva de cero, la linealidad y el ruido sí encuentran correspondencia en la Table 1-1, siempre que se conserven sus condiciones: deriva de cero en 24 h; linealidad de ±1 % de escala completa; y ruido de 0.25 ppb RMS para promedio de 60 s y condiciones compatibles.

### 6. Diagrama causal, cobertura y plan de reemplazo

Diagrama mínimo defendible:

```text
Mensurando: fracción molar de O3 en aire seco a la salida del sistema de acondicionamiento y dentro de la celda del analizador, expresada en nmol/mol, promediada durante 60 s y atribuida mediante calibración vigente; línea externa y representatividad espacial/temporal quedan excluidas
├─ Respuesta instrumental: ruido, resolución, linealidad
├─ Estabilidad: deriva de cero, deriva de span
├─ Condiciones: presión
└─ Referencia/calibración: certificado
```

**Representatividad (pregunta M4-05):** no. El presupuesto cubre la concentración en celda, en aire seco y promediada durante 60 s; no demuestra por sí solo la incertidumbre en el lugar y periodo ambiental de interés. La línea externa puede perder O₃ o modificar la muestra; la ubicación y los intervalos observados pueden no representar ese lugar/periodo. Se requiere evidencia de transmisión, selección del punto y cobertura temporal, ampliando modelo y presupuesto cuando corresponda. Más repeticiones solo reducen el componente aleatorio compatible e independiente: no corrigen pérdidas ni selección inadecuada del muestreo. La representatividad ambiental completa queda fuera del alcance instrumental de este caso.

Cada fila se enlaza a una rama; los vacíos se marcan. Clasificación de calidad:

| Fila | Calidad actual | Cobertura principal | Reemplazo recomendado |
|---|---|---|---|
| Ruido RMS | Verificada para 60 s | Dispersión a promedio declarado | Precisión intermedia de QC bajo promedio real |
| Deriva de cero | Verificada para 24 h | Cambio aditivo corto | QC de ceros entre días/ciclos |
| Deriva de span | Supuesto/extrapolada | No demostrada a 24 h | Historia de verificaciones de span |
| Linealidad | Verificada como límite FS | Falta de ajuste limitada documentalmente | Verificación multipunto y residual |
| Presión | Faltante | No demostrada | Calibración sensor + diferencia sensor–celda |
| Resolución | Faltante | Incremento digital supuesto | Documento/ensayo y revisión contra repetibilidad |
| Certificado | Faltante | Valor de referencia supuesto | Certificado real y declaración de cobertura |

Plan válido selecciona tres reemplazos y explica qué filas se retiran para evitar doble conteo. Presupuesto híbrido futuro puede escribirse conceptualmente como

\[
u_c^2=u_{PI}^2+u_{patron}^2+u_{\text{externas no cubiertas}}^2,
\]

sin sumar nuevamente ruido, deriva, operador o ambiente si ya están incluidos en \(u_{PI}\).

### 7. Dependencia con nivel

Para

\[
u(c)=\sqrt{u_0^2+(u_r c)^2},
\]

respuesta cualitativa esperada:

- 10 nmol mol⁻¹: término constante \(u_0\) probablemente domina;
- 120 nmol mol⁻¹: ambos pueden ser relevantes, según valores;
- 180 nmol mol⁻¹: término proporcional \(u_r c\) gana peso y puede dominar.

Sin valores de \(u_0\) y \(u_r\), no se afirma cruce numérico. Cerca de cero no se usa incertidumbre relativa como resumen único y se revisan límites físicos.

### 8. Comparación prudente con el APOA-370

A una escala completa de 200 ppb, la linealidad del 49i y la del APOA-370 se expresan como ±1 % de escala completa; en ambos casos el límite numérico es:

\[
0.01(200\ \text{ppb})=2\ \text{ppb}.
\]

El APOA-370 también declara reproducibilidad de ±1 % de escala completa, equivalente a un límite de ±2 ppb en esa escala. Esta magnitud no debe sumarse automáticamente con linealidad o sensibilidad mínima porque podría existir solapamiento entre los efectos descritos.

Para deriva diaria, el APOA-370 declara ±1 % de escala completa por día tanto para cero como para span, es decir, ±2 ppb/día a 200 ppb de escala completa. Por su parte, el 49i declara deriva de cero menor que 1 ppb en 24 h y deriva de span menor que 1 % por mes. Por ello, la fila didáctica “deriva de span 24 h” no es homóloga a la especificación real del 49i ni debe presentarse como comparación diaria válida.

La sensibilidad mínima del APOA-370 es 0.5 ppb expresada como \(2\sigma\) para intervalos de 0.2 ppm o menores. Bajo una interpretación normal:

\[
1\sigma=\frac{0.5\ \text{ppb}}{2}=0.25\ \text{ppb}.
\]

La coincidencia con el ruido del 49i no demuestra equivalencia: este declara un promedio de 60 s. No se calcula total del APOA-370 sin resolver condiciones, pertinencia y solapamientos.

**Contraste laboratorio/campo y periodo de promedio (M4-05).** Los anexos F/G de EN 14625:2012 son informativos. F.2 conserva el enfoque de laboratorio de E.5, pero usa influencias reales del sitio cuando es posible; el presupuesto Tipo B de este ejercicio no sustituye esa evaluación de campo.

| Qué cambia | F: horario, 120 nmol/mol | G: promedio de 8 h, 60 nmol/mol |
|---|---|---|
| Repetibilidad y reproducibilidad | Se selecciona la mayor entre repetibilidad al nivel y reproducibilidad de campo, sin sumarlas | Se reducen según G.3 y las horas válidas; G.4 usa **6 valores horarios válidos**, con los supuestos de independencia correspondientes |
| Nivel y respuesta | Promediación instrumental, falta de ajuste, influencias, gas de calibración y puertos se evalúan al nivel horario | Se recalculan al nuevo nivel; la promediación instrumental sigue su modelo, no equivale a dividir ruido por √6 |
| Efectos persistentes | Deriva de cero: **u=0.32 nmol/mol**; gas cero: **u=0.60 nmol/mol** | Ambos valores permanecen; la deriva de span depende del nivel y no desaparece al promediar |

**Demostrar desempeño no equivale a evaluar la incertidumbre de cada promedio real.** G.1 distingue ambos propósitos: el promedio real exige registros de datos válidos, dependencias, condiciones y calibración propios. No se divide todo el presupuesto por √6 ni se convierte el objetivo europeo en obligación local. Para O₃, G trata 8 h; el contraste horario/anual corresponde al caso NO₂ de M6.

Fuentes verificadas: `BS EN 14625_2012.pdf`, F.1–F.2, p. física 77; F.4, p. 84; G.1, p. 85; G.3, ecuaciones G.4–G.5, pp. 86–87, y G.17–G.22, pp. 92–93; G.4, p. 94. Lectura de apoyo dentro del bloque existente, sin actividad ni tiempo adicionales.

## 3. Resultado final destacado

> **Caso 1 a 120 nmol/mol:** \(u_c=1.75\ \text{ppb}\); \(U(k=2)=3.5\ \text{ppb}\); \(W=2.9\%\). El ranking comienza con **linealidad, 43.5 % de la varianza**; **certificado, 26.4 %**; y **deriva de span, 15.7 %**. La deriva de span de 24 h es un supuesto incompatible con el periodo real de **1 % por mes**; presión, resolución y certificado requieren fuente adicional.

## 4. Criterios de valoración

### Respuesta completa

- muestra las fórmulas de conversión, combinación, expansión y porcentaje relativo;
- sustituye los siete componentes con valores y unidades correctos;
- obtiene \(u_c\approx1.75\) ppb, \(U(k=2)\approx3.5\) ppb y \(W\approx2.9\%\);
- presenta el ranking completo e identifica 43.5 %, 26.4 % y 15.7 % para los tres componentes dominantes;
- audita explícitamente las cuatro filas **SUPUESTO**, incluida la diferencia entre 24 h y 1 % por mes;
- compara linealidad, reproducibilidad, derivas diarias y sensibilidad mínima del APOA-370 sin calcular un total ni equiparar condiciones distintas;
- entrega diagrama causal, cobertura/calidad de evidencia, reemplazo de tres filas, estructura híbrida y dominancia cualitativa a 10, 120 y 180 nmol mol⁻¹.

### Respuesta parcial

- aplica correctamente la combinación, pero omite sustituciones, unidades, ranking completo o alguna fila de auditoría;
- obtiene valores cercanos por redondeo, pero no justifica la PDF o el divisor de una o más entradas;
- compara ambos analizadores, pero no conserva claramente escala, periodo, condición o significado de \(2\sigma\);
- reconoce que existen supuestos, pero no indica qué evidencia hace falta para reemplazarlos.

### Respuesta incorrecta

- suma linealmente las incertidumbres estándar o trata todos los límites como incertidumbres estándar;
- usa 1 % de 120 ppb para la linealidad que está especificada respecto de la escala completa de 200 ppb;
- presenta la deriva de span del 49i como 1 % por 24 h sin advertir que la especificación real es por mes;
- atribuye presión, resolución o certificado a la Table 1-1;
- suma las especificaciones del APOA-370 para producir un total o declara equivalencia solo por coincidencia numérica;
- omite unidades o confunde incertidumbre estándar \(u_c\) con incertidumbre expandida \(U\).

## 5. Errores esperables del participante y notas para el instructor

- La plantilla del caso 1 se resuelve **sin corregir sus entradas** para que el cálculo reproducible y la auditoría documental sean actividades separadas.
- Antes de aceptar el ranking, pedir al participante que identifique procedencia, periodo, escala, PDF y posible doble conteo de cada fila.
- Destacar que “mayor contribución” no significa “entrada mejor sustentada”: la deriva de span ocupa el tercer lugar y, al mismo tiempo, es la fila con el problema documental más evidente.
- Aceptar pequeñas diferencias por redondeo, siempre que la suma de varianzas sea aproximadamente 3.0632 ppb² y los resultados redondeados coincidan.
- Para la comparación, exigir lenguaje prudente: una cifra de \(2\sigma\), una cifra RMS, reproducibilidad, linealidad y detección no son intercambiables sin revisar definiciones y condiciones.
