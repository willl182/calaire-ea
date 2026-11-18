# M6 — Incertidumbre en analizadores de NO, NO₂ y NOₓ por quimioluminiscencia — material integrado

> Documento autocontenido: ficha y objetivos, páginas en orden, material técnico pertinente del handout, actividad y solucionario.

## 1. Ficha y objetivos

### 1 Ficha

**Duración:** 1 h 30 min (90 min).

**Carácter:** obligatorio. Sexto módulo, después de M5 — Patrones de transferencia y antes de M7 — Taller integrador.

**Propósito:** transferir conceptos GUM y disciplina documental del caso O₃ a una segunda familia instrumental: medición de NO, NO₂ y NOₓ por quimioluminiscencia, con énfasis en medición indirecta de NO₂, convertidor, GPT, línea de muestra y covarianza.

**Prerrequisitos:** M1, M3, M4 y M5; M2 sirve como contraste entre modelo físico Beer–Lambert y modelo diferencial del NO₂.

**Materiales:**

1. `datasets/dataset_nox_gpt_convertidor.csv` y `dataset_nox_linea_muestreo.csv`;
2. `datasets/dataset_nox_metadata.md` y `datasets/generar_dataset_nox.R`;
3. `plantillas/plantilla_presupuesto_nox.csv` y `.R` (+ `plantillas/plantilla_presupuesto.R` casos 5-7);
4. `handout/handout_no_nox.md`;
5. BS EN 14211:2012, anexos informativos F/G: F.1–F.2, p. física 83; F.4, p. 90; G.1–G.3, pp. 91–93 y 98–100; G.4, p. 100 del PDF `BS EN 14211_2012.pdf`;
6. **Fichas reales:** HORIBA APNA-370 Operation Manual `APNA-370_Operaton_Manual_GZ9100497232L.pdf`, p. física 104 + Thermo 42i Manual `EPM-manual-Model 42i.pdf` Table 1-1 + Teledyne T200 `SAL000046J` / Manual Table 2-1;
7. [`../modulos/soluciones/SOL_M6_TipoB_NOx.md`](../modulos/soluciones/SOL_M6_TipoB_NOx.md) (espejo M4 con 3 fichas + sintético);
8. calculadora o R.

**Fuentes principales:** BS EN 14211:2012, principio de quimioluminiscencia y anexos F/G informativos (páginas físicas indicadas en Materiales 5); JCGM 100:2008 para propagación con covarianzas; **fichas APNA-370 / Thermo 42i / Teledyne T200** (ver Materiales 6); Doval Miñarro et al. (2011) para el mecanismo y dependencias de formación de NO₂ en líneas, sin usar sus magnitudes como base del dataset; Gluck et al. (2003) para convertidor y matriz en contexto de emisiones; Pernigotti et al. (2013) para incertidumbre, correlación e interferencias.

**Distribución del tiempo:** principio y arquitectura, 12 min; modelo y convertidor, 15 min; fuentes, 18 min; lectura crítica fichas NOx, 10 min; presupuesto EN 14211 (horario/anual), 12 min; caso práctico guiado (GPT/línea/covarianza + Tipo B 3 fichas), 15 min (4+2+3+6); errores y cierre, 8 min. Total: **90 min**. Se sustituyen recálculos repetidos por auditoría de salidas de las plantillas y del solucionario, sin añadir actividades.

> **Control documental:** APOA-370 es analizador de O₃ por absorción UV. No usar su manual como fuente instrumental NOx. El manual local `APNA-370_Operaton_Manual_GZ9100497232L.pdf` corresponde a un HORIBA Ambient NOx Monitor (2021) y está disponible. Verificar si APNA-370 es el equipo realmente instalado queda a cargo del operador antes de atribuir especificaciones comerciales.


### 2 Objetivos específicos

Al finalizar, participante podrá:

1. explicar reacción quimioluminiscente y ruta de señal;
2. distinguir canal NO, canal NOₓ y NO₂ calculado;
3. formular modelo diferencial y corrección por eficiencia sin duplicarla;
4. separar eficiencia, selectividad y estabilidad del convertidor;
5. identificar fuentes en detector, GPT, matriz, muestreo y operación;
6. convertir evidencia en contribuciones estándar sin confundir tolerancia con incertidumbre;
7. reconstruir presupuesto informativo EN 14211 a 104 nmol/mol;
8. propagar covarianza entre canales NO y NOₓ;
9. diagnosticar eficiencia GPT y formación NO₂ en línea;
10. proponer controles operativos defendibles.


## 2. Páginas del módulo

## M6 — Página 01 — 3.1 Qué mide analizador NOx — 0:00 a 0:12; acumulado 0:12 (12 min)

- **Sesión:** M6
- **Fuente:** [`modulos/M6_no_nox_quimioluminiscencia.md`](../modulos/M6_no_nox_quimioluminiscencia.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.1 Qué mide analizador NOx — 0:00 a 0:12; acumulado 0:12 (12 min)

**Idea fuerza:** detector responde a NO; NO₂ depende de conversión y diferencia.

Reacciones:

\[
\mathrm{NO+O_3\rightarrow NO_2^*+O_2},\qquad
\mathrm{NO_2^*\rightarrow NO_2+h\nu}.
\]

Emisión ocupa región amplia del infrarrojo cercano, con máximo aproximado cercano a 1200 nm. Ruta incluye cámara con exceso de O₃, filtro óptico, detector, bomba, orificios y control de presión/flujo.

Canal NO mide muestra sin convertir. Canal NOₓ conduce muestra por convertidor NO₂→NO y mide NO original más fracción convertida. Equipos pueden conmutar rutas o usar canales paralelos. No describir NO₂ como lectura directa.

**Pregunta de control:** si canal NOₓ marca 205 y canal NO marca 200 nmol/mol, ¿qué señal pequeña determina NO₂? Diferencia de 5 nmol/mol; incertidumbres absolutas de ambos canales importan.


## M6 — Página 02 — 3.2 Modelo, convertidor y covarianza — 0:12 a 0:27; acumulado 0:27 (15 min)

- **Sesión:** M6
- **Fuente:** [`modulos/M6_no_nox_quimioluminiscencia.md`](../modulos/M6_no_nox_quimioluminiscencia.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.2 Modelo, convertidor y covarianza — 0:12 a 0:27; acumulado 0:27 (15 min)

Modelo mínimo:

\[
c_{NO_2}=c_{NO_x}-c_{NO}.
\]

Modelo didáctico corregido:

\[
c_{NO_2}=\frac{c_{NO_x}-c_{NO}}{\eta_c}.
\]

Antes de aplicarlo, verificar arquitectura y software: si instrumento ya corrige eficiencia, dividir otra vez genera doble corrección.

Coeficientes de sensibilidad:

\[
\frac{\partial c_{NO_2}}{\partial c_{NO_x}}=1/\eta_c,\quad
\frac{\partial c_{NO_2}}{\partial c_{NO}}=-1/\eta_c,\quad
\frac{\partial c_{NO_2}}{\partial\eta_c}=-\frac{c_{NO_x}-c_{NO}}{\eta_c^2}.
\]

Propagación, suponiendo eficiencia independiente de los canales (si no, añadir sus términos cruzados):

\[
u^2(c_{NO_2})=\frac{u^2(c_{NO_x})+u^2(c_{NO})-2\operatorname{cov}(c_{NO_x},c_{NO})}{\eta_c^2}
+\left(\frac{c_{NO_x}-c_{NO}}{\eta_c^2}\right)^2u^2(\eta_c).
\]

Covarianza positiva reduce varianza de diferencia por los signos opuestos. No asumir independencia ni correlación sin evidencia. EN 14211, E.3, incluye \(2u_{r,z}^2+2u_{r,lh}^2\) por ambas mediciones NO/NOₓ y \(u_{EC}^2\) por convertidor (PDF pp. físicas 66–68). Es otra formulación: no añadir de nuevo esas precisiones ni \(u_{EC}\) si ya se propagaron los mismos efectos mediante canales/covarianza y \(u(\eta_c)\). Lista completa de componentes: [handout NOx, «Qué estimar en un analizador NOx»](../handout/handout_no_nox.md).

- **Eficiencia:** fracción de NO₂ convertida.
- **Selectividad:** capacidad de evitar respuesta por HNO₃, HONO, PAN, NH₃ y otros NOy.
- **Estabilidad:** cambio con temperatura, edad, contaminación y matriz.

EN 14211:2012 distingue capacidad mínima de convertidor, criterio de aprobación y corrección en intervalo intermedio; verificar cláusula y edición aplicables antes de convertir esos valores en regla local. Método EPA de 2002 usa criterio histórico distinto; no mezclar contextos.

## M6 — Página 03 — 3.3 Fuentes específicas — 0:27 a 0:45; acumulado 0:45 (18 min)

- **Sesión:** M6
- **Fuente:** [`modulos/M6_no_nox_quimioluminiscencia.md`](../modulos/M6_no_nox_quimioluminiscencia.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.3 Fuentes específicas — 0:27 a 0:45; acumulado 0:45 (18 min)

Construya diagrama causa–efecto con seis ramas:

1. **Detector y canales:** repetibilidad, resolución, sincronización, respuesta, falta de ajuste, rutas, reproducibilidad.
2. **Convertidor:** eficiencia, incertidumbre, concentración, temperatura, selectividad, envejecimiento, corrección automática.
3. **Calibración y GPT:** certificado y estabilidad de NO, impureza NO₂, caudales, presión/temperatura, O₃, aire cero, residencia, regresión.
4. **Interferencias y matriz:** NOy convertibles, quenching por H₂O/CO₂, condensación, memoria y ensayos de tipo.
5. **Muestreo:** pérdidas en línea/filtro, reacción NO–O₃ previa, material, volumen, caudal, residencia, suciedad y caída de presión.
6. **Ambiente y operación:** presión, temperatura, tensión, caudales, vacío, bomba, deriva y disponibilidad.

EN 14211 reconoce pérdidas y formación NO₂ en muestreo, pero ejemplo informativo no cuantifica toda fuente física. “Reconocida” no significa “incluida”. Doval Miñarro et al. (2011) muestra dependencia del artefacto con NO, O₃, temperatura y residencia; usar mecanismo para diseñar controles, no copiar umbral como criterio universal.


## M6 — Página 04 — 3.4 Lectura crítica de fichas NOx — 0:45 a 0:55; acumulado 0:55 (10 min)

- **Sesión:** M6
- **Fuente:** [`modulos/M6_no_nox_quimioluminiscencia.md`](../modulos/M6_no_nox_quimioluminiscencia.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.4 Lectura crítica de fichas NOx — 0:45 a 0:55; acumulado 0:55 (10 min)

**Idea fuerza:** una especificación NOx no es una incertidumbre estándar hasta precisar base, periodo y condiciones; sin esa lectura no hay fila defendible.

**Guion dictable:**

“En M4 auditamos la Table 1-1 del Thermo 49i. Para NOx haremos lo mismo con tres fichas reales: HORIBA APNA-370 Operation Manual `APNA-370_Operaton_Manual_GZ9100497232L.pdf`, Thermo 42i `EPM-manual-Model 42i.pdf` Table 1-1 y Teledyne T200 `SAL000046J` / Manual Table 2-1. Elegimos escala completa 200 ppb y nivel 100 ppb para comparar con idéntica base.”

“El manual APNA-370 declara reproducibilidad (repeating accuracy) ±1.0% FS y linealidad (readout error) ±1.0% FS. Con FS 200 ppb, cada límite equivale a 2.0 ppb; con distribución rectangular, cada \(u=2.0/\sqrt3=1.155\) ppb. La sensibilidad mínima de detección es 0.5 ppb (2σ) para rangos ≤0.2 ppm, o 0.5% FS (2σ) para rangos >0.2 ppm; en FS=0.2 ppm, el primer límite corresponde a \(u=0.5/2=0.25\) ppb si se interpreta como 2σ. No se suma como fila independiente al presupuesto de reproducibilidad. Rangos estándar: 0–0.1/0.2/0.5/1.0 ppm, con cambio automático; opcional: máximo cinco rangos entre 0 y 0.1/10 ppm, relación máxima 10. La tabla de especificaciones no da un límite numérico de ruido.”

“El manual local APNA-370 especifica para deriva cero y span: ‘±1.0% of the full scale/day’ y ‘±2.0% of the full scale/week (ambient temperature change: within 5°C)’. No usa una regla ‘el mayor’ ni especifica deriva cero como ±1.0 ppb/día. Con FS 200 ppb, cada límite diario es ±2.0 ppb y cada semanal ±4.0 ppb; en este presupuesto diario, cada u rectangular es 1.155 ppb. La ficha comercial `APNA-370-english.pdf` da además deriva cero aditiva ±1.0 ppb/día, que el manual no confirma. Linealidad y reproducibilidad también son ±1.0%FS. Base lectura vs FS importa: 1.5% de lectura 100 ppb es 1.5 ppb, 1% FS 200 es 2.0 ppb.”

“Thermo 42i declara ruido cero 0.20 ppb RMS con promedio 60 s — se conserva como \(u=0.20\) solo para ese promedio. Deriva cero <0.40 ppb/24h → límite 0.40, rectangular \(0.40/\sqrt3=0.231\) ppb. Span ±1%FS → 2.0 ppb →1.155. Linealidad ±1%FS idéntica. Precisión ±0.4 ppb es dispersión, no LDL.”

“Teledyne T200 declara ruido <0.1 ppb RMS →0.10, deriva cero <0.5 ppb/24h →0.289, span <0.5%FS/24h → con FS 200, 1.0 ppb →0.577, linealidad 1%FS →1.155. Aquí T200 es más exigente en span: 0.5% vs 1% de los otros, por eso su presupuesto resulta menor aunque linealidad sea igual.”

“La reproducibilidad ±1.0%FS del APNA no es ruido RMS de 42i/T200 aunque coincidan numéricamente: el manual presenta un límite de desempeño, mientras que los otros especifican RMS bajo promedio declarado. No tratar la sensibilidad mínima de detección como una segunda medida de ruido ni sumarla sin evaluar solapamiento. El certificado de gas \(U=1.8,k=2\) → \(u=0.90\) es SUPUESTO común para aislar analizador; no viene de ninguna Table y debe venir del certificado real vigente con trazabilidad y cobertura.”}

“Cada fila debe contestar como en M4: efecto físico, cifra y unidad, RMS/límite/expandida, PDF y divisor, posible inclusión en otra fila, alcance temporal y de escala. Si falta, la fila no es defendible y queda marcada SUPUESTO.”

**Referencias verificadas:** APNA-370 Operation Manual (GZ9100497232L), p. física 104 (impresa 92): zero/span “±1.0% of the full scale/day” y “±2.0% of the full scale/week (ambient temperature change: within 5°C)”; reproducibility/linearity “±1.0% of the full scale”; detección mínima “0.5 ppb (2σ)” (rangos ≤0.2 ppm) o “0.5% (2σ) of the full scale” (>0.2 ppm); rangos estándar “0 ppm to 0.1/0.2/0.5/1.0 ppm” y opcional “Max. 5 ranges between 0 and 0.1/10 ppm, Maximum range ratio: 10”. La tabla no especifica ruido. Thermo Scientific Model 42i Instruction Manual, Table 1-1, p.1-3; Teledyne API Model T200 Specifications `SAL000046J` 11.04.21 Table + Manual Table 2-1. [`../modulos/soluciones/SOL_M6_TipoB_NOx.md`](../modulos/soluciones/SOL_M6_TipoB_NOx.md) §§1-5 y plantillas casos 5-7.


## M6 — Página 05 — 3.5 Presupuesto informativo EN 14211 — 0:55 a 1:07; acumulado 1:07 (12 min)

- **Sesión:** M6
- **Fuente:** [`modulos/M6_no_nox_quimioluminiscencia.md`](../modulos/M6_no_nox_quimioluminiscencia.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.5 Presupuesto informativo EN 14211 — 0:55 a 1:07; acumulado 1:07 (12 min)

Los anexos F/G de BS EN 14211:2012 son informativos. La combinación de laboratorio E.3 contiene \(2u_{r,z}^2+2u_{r,lh}^2\) y \(u_{EC}^2\). Tras laboratorio/campo, E.5 sustituye el término al nivel por \(u_{r,C}^2\), con \(u_{r,C}=\max(\sqrt2u_{r,lh},u_{r,f})\), y añade derivas; no suma ambas precisiones. F.2 usa influencias reales del sitio y añade gas cero; mantiene \(2u_{r,z}^2\). Presupuesto del **analizador**: gas/patrón es una entrada, no un presupuesto propio del patrón. No superponerlo al modelo diferencial si se cuentan los mismos efectos.

F.4 publica, a \(l_h=104\) nmol/mol y promedio horario: Σu²=30.4 (nmol/mol)², u_c=5.5 nmol/mol y W=10.6 %; U=2u_c=11.0 nmol/mol se calcula aquí. G.4 evalúa \(l_a=21\) nmol/mol, con 7884 horas válidas y cuatro calibraciones anuales: cambia nivel y horizonte, no solo divisor.

| Componente/supuesto del analizador | F: horario | G: anual |
|---|---|---|
| Repetibilidad y reproducibilidad | Datos de laboratorio/campo; selección del mayor al nivel | Reducción de términos aleatorios según G.3 y horas válidas, no de sesgos compartidos ni de toda la incertidumbre |
| Promediación instrumental, gas de calibración y convertidor | u=2.70, 2.08 y 2.08 nmol/mol | u=0.55, 0.42 y 0.42 nmol/mol: se recalculan a 21 nmol/mol, no se dividen por √7884 |
| Deriva, cero e interferencias | Condiciones y calibraciones del periodo | Deriva según G.22–G.23; gas cero sigue en 0.60 y H₂O pasa de 0.249 a 0.50 nmol/mol: no todo disminuye |

G.1 demuestra aptitud para un objetivo de desempeño bajo los supuestos del ejemplo; puede diferir de la incertidumbre de un promedio anual real. Este requiere registros propios de disponibilidad, dependencias, condiciones y calibraciones. No copiar el presupuesto como incertidumbre del equipo local.

Interferentes distintos de H₂O se agrupan por signo y se conserva el grupo de mayor magnitud. H₂O va aparte; en F.4 domina CO₂, no NH₃, dentro del grupo restante.


Las filas mostradas son las u de F.4 redondeadas; su suma no reproduce exactamente el total publicado, por lo que se adopta el valor de la norma. Dominan reproducibilidad, promediación, convertidor y gas de calibración. BS EN 14211:2012, F.4, p. física 90.

La comparación con 15 % pertenece al contexto europeo del ejemplo, no a un criterio colombiano universal; F/G no imponen obligaciones locales.

**Referencias verificadas:** `BS EN 14211_2012.pdf`, Annex A, pp. físicas 55–56; E.3, pp. 66–68 (ecuación E.3 en p. 68); E.5/E.29, pp. 77–79; F.1–F.3, pp. 83–89; F.4, p. 90; G.1–G.3, pp. 91–93 y 98–100; G.4, p. 100. Cifras de los ejemplos, no del analizador propio.

#### 3. Elementos técnicos del handout

### Handout — NO, NO₂ y NOₓ por quimioluminiscencia

#### Propósito y alcance

Este handout apoya el módulo obligatorio M6 y resume el modelo, las fuentes y los controles necesarios para evaluar incertidumbre en NO, NO₂ y NOₓ por quimioluminiscencia. No sustituye el manual del equipo instalado, la edición normativa aplicable ni el procedimiento de la organización; las cifras del ejemplo EN 14211 y los datasets sintéticos se usan con alcance didáctico.

#### 1 Qué mide sistema

Reacción de detección:

\[
\mathrm{NO+O_3\rightarrow NO_2^*+O_2},\qquad
\mathrm{NO_2^*\rightarrow NO_2+h\nu}.
\]

Detector responde a NO. Ruta sin convertidor produce canal NO. Ruta con convertidor produce canal NOₓ: NO original más NO derivado de NO₂ y, según selectividad, otras especies convertibles. NO₂ se calcula por diferencia.

#### 2 Modelo mínimo y corregido

\[
c_{NO_2}=c_{NO_x}-c_{NO},
\qquad
c_{NO_2}=\frac{c_{NO_x}-c_{NO}}{\eta_c}.
\]

Usar segunda expresión solo cuando arquitectura y software no hayan aplicado corrección. Confirmar definición de salidas y ruta de calibración.

Coeficientes:

\[
\frac{\partial c_{NO_2}}{\partial c_{NO_x}}=\frac1\eta,
\quad
\frac{\partial c_{NO_2}}{\partial c_{NO}}=-\frac1\eta,
\quad
\frac{\partial c_{NO_2}}{\partial\eta}=-\frac{c_{NO_x}-c_{NO}}{\eta^2}.
\]

Con covarianza entre canales y eficiencia independiente de ellos (si comparte fuentes, incluir también sus términos cruzados):

\[
u^2(c_{NO_2})=\frac{u^2(NO_x)+u^2(NO)-2\operatorname{cov}(NO_x,NO)}{\eta^2}
+\left(\frac{NO_x-NO}{\eta^2}\right)^2u^2(\eta).
\]

Fuentes comunes pueden generar correlación. En diferencia, correlación positiva puede reducir incertidumbre; debe justificarse.

#### 3 Convertidor: tres preguntas distintas

- **Eficiencia:** ¿qué fracción de NO₂ se convierte?
- **Selectividad:** ¿qué otras especies generan respuesta?
- **Estabilidad:** ¿cómo cambia con temperatura, contaminación, edad y matriz?

Valor de eficiencia no es su incertidumbre. Diferencia respecto de 100 % tampoco equivale a incertidumbre estándar.

#### 4 GPT

Titulación en fase gaseosa genera NO₂ mediante reacción de NO con O₃. Cadena requiere:

- patrón de NO y sus impurezas;
- caudales de NO, dilución y O₃ en base coherente;
- presión y temperatura;
- aire cero y fuente de O₃;
- residencia suficiente para reacción prevista;
- regresión de NO₂ indicado frente a NO₂ generado.

Modelo corto:

\[
NO_{2,ind}=b+\eta NO_{2,GPT}+\varepsilon.
\]

Pendiente representa eficiencia solo bajo supuestos del montaje y rango evaluado.

#### 5 Muestreo y reactividad

Antes de cámara pueden ocurrir:

- pérdida de NO₂ en línea/filtro;
- formación de NO₂ por NO+O₃;
- condensación, memoria y respuesta lenta;
- cambio por material, depósitos y caída de presión.

Medir residencia total:

\[
t_{total}=t_{externo}+t_{interno},\qquad
t_{externo}=V/q
\]

con unidades coherentes. Minimizar volumen y longitud, controlar caudal y temperatura, revisar filtro y mantenimiento. EN 14211 reconoce fuentes de muestreo, pero ejemplo informativo no cuantifica todas.

#### 6 Presupuesto Anexo F, ejemplo informativo

A 104 nmol/mol, BS EN 14211:2012 Anexo F publica suma de varianzas 30.4 (nmol/mol)² e incertidumbre combinada 5.5 nmol/mol. Con factor 2:

\[
U=11.0\ \mathrm{nmol/mol},\qquad W=10.6\%.
\]

Para interferentes distintos de H₂O, la regla de EN 14211/EN ISO 14956 consiste en sumar por separado respuestas positivas y negativas y conservar el grupo de mayor magnitud; H₂O se trata aparte. En el ejemplo, el valor 0.35 nmol/mol queda dominado por la respuesta a CO₂ (−0.347 nmol/mol en F.4); la de NH₃ es despreciable (−0.004 nmol/mol).

Fuentes dominantes: reproducibilidad de campo, promediación, convertidor y gas de calibración. F.4 (p. física 90, impresa 88) es informativo, como G; la comparación con 15 % pertenece al contexto europeo descrito, no es criterio colombiano universal.

Las filas mostradas son las u de F.4 redondeadas; su suma no reproduce exactamente el total publicado, por lo que se adopta el valor de la norma.

#### 7 Lista de auditoría

1. Mensurando y base de fracción molar definidos.
2. NO₂ identificado como cálculo, no lectura directa.
3. Corrección del convertidor aplicada una sola vez.
4. Eficiencia, selectividad y estabilidad separadas.
5. GPT trazable: gas, caudales, O₃, condiciones y regresión.
6. Covarianza evaluada con signos del modelo.
7. Residencia externa e interna medida.
8. Interferencias y condensación evaluadas para matriz real.
9. Límites de aceptación separados de incertidumbre estándar.
10. Fuentes incluidas una sola vez.
11. Manual, modelo, rango y versión documental identificados.
12. Criterio regulatorio vigente verificado para contexto local.

#### 8 Control documental

HORIBA APOA-370 es analizador de O₃ por absorción UV y no contiene convertidor NO₂→NO. El manual local APNA-370 (HORIBA Ambient NOx Monitor, 2021) está disponible; el operador debe confirmar si corresponde al equipo realmente instalado. No usar especificaciones APOA-370 en presupuesto NOx.

#### Qué estimar en un analizador NOₓ

Alcance: solo analizador de NOₓ por quimioluminiscencia, sin presupuesto propio de patrones. El gas/patrón de calibración sí entra como fuente del resultado del analizador. E.3/E.5 corresponden a aprobación de tipo dentro del ámbito de EN; F/G son ejemplos informativos de operación, no obligaciones locales. Sustituya cada ejemplo por evidencia del equipo y sitio.

Para el presupuesto de aprobación de tipo de EN 14211, la forma de combinación es

\[
u_c^2=2u_{r,z}^2+2u_{r,lh}^2+u_{l,lh}^2+u_{gp}^2+u_{gt}^2+u_{st}^2+u_V^2+u_{H_2O}^2+u_{int}^2+u_{av}^2+u_{\Delta sc}^2+u_{EC}^2+u_{cg}^2.
\]

Es la combinación de **laboratorio**, ecuación E.3 (p. física 68; fundamento y lista en pp. 66–67). Los factores 2 en precisión reflejan ambas mediciones NO/NOₓ; los efectos sistemáticos se cuentan una vez según ese modelo. Tras laboratorio/campo, E.29 conserva \(2u_{r,z}^2\), reemplaza \(2u_{r,lh}^2\) por \(u_{r,C}^2\), con \(u_{r,C}=\max(\sqrt2u_{r,lh},u_{r,f})\), y añade derivas de cero/span. F.1 emplea influencias reales y añade gas cero \(u_{zg}^2\).

Si se propaga directamente \(NO_x-NO\) con covarianza, no añadir otra vez esas mismas precisiones EN. Tampoco sumar \(u_{EC}\) si el mismo efecto del convertidor ya está propagado mediante \(u(\eta_c)\). La formulación debe ser coherente con arquitectura, objetivo y fuentes ya incluidas.

| Componente | Evidencia para estimarlo | Laboratorio y campo |
|---|---|---|
| \(u_{r,z}\), \(u_{r,lh}\): precisión/repetibilidad | Ensayos replicados en cero y al nivel horario, promediación y condiciones documentadas; mantener separadas las dos rutas/canales cuando el método lo requiera. | Laboratorio: precisión de ambos canales. Campo: para el nivel, EN usa \(u_{r,C}=\max(\sqrt2u_{r,lh},u_{r,f})\), con reproducibilidad de campo del sitio; no sumar repetibilidad y reproducibilidad como independientes si se solapan. |
| \(u_{l,lh}\): falta de ajuste | Annex A: al menos seis niveles incluido cero y cinco repeticiones por nivel; ajustar todos los puntos, obtener residuos de medias y \(r_{c,rel}=100r_c/c\) para c≠0 (cero en unidades absolutas). E.11: \(u_{l,lh}=(r_{max}/100)l_h/\sqrt3\). | Usar el máximo residual observado, no convertir automáticamente el límite de aceptación en incertidumbre. No sumar además regresión/predicción para el mismo efecto ya cubierto. |
| \(u_{cg}\), \(u_{zg}\): gas de calibración y cero | Certificados, concentración/impurezas, incertidumbre, factor de cobertura y ensayos del cero; comprobar cobertura. | \(u_{cg}\) entra en laboratorio/campo; F añade \(u_{zg}\). Son entradas del analizador, no presupuestos propios de patrones. |
| \(u_{gp},u_{gt},u_{st},u_V\): presión y temperatura de muestra, temperatura ambiente y tensión | Ensayos de sensibilidad en el rango de operación, junto con registros del equipo y documentación técnica pertinente. | Condiciones controladas en laboratorio; condiciones e historial real en campo. |
| \(u_{H_2O},u_{int}\): agua e interferentes | Ensayos con matriz representativa y evidencia de respuesta; en el ejemplo EN, H₂O se trata aparte de otros interferentes agrupados por signo. | Verificar pertinencia local, no trasladar automáticamente los valores de F.4. |
| \(u_{av}\): promediación | Ensayos de series temporales, filtros, sincronía y autocorrelación para el periodo declarado. | Debe representar el promedio horario o anual; no dividir por \(\sqrt N\) sin independencia demostrada. |
| \(u_{\Delta sc}\): diferencia de puertos | Comparaciones muestra/calibración en el montaje instalado; condiciones, caudales y puertos documentados. | No equivale automáticamente a tiempo de residencia ni cuantifica NO₂ formado en línea. |
| \(u_{EC}\): convertidor, contribución al resultado en nmol/mol | En laboratorio E.28 prescribe \(u_{EC}=(1-E_c/100)l_h\), con \(E_c\) en %. En campo F.15 adopta por defecto \(u_{EC}=0.02l_h\): 2.08 nmol/mol a 104 nmol/mol. | No es \(u(\eta_c)\) adimensional. Para un modelo propio, estimar esta última con GPT/regresión y propagarla; revisar selectividad y corrección del firmware sin duplicarlas. |
| Reproducibilidad y deriva de campo | Historial del analizador, verificaciones y calibraciones del periodo, cambios de operador/condiciones y derivas de cero/span. | F.2–F.3 usan evidencia del sitio; seleccionar términos con el modelo, evitando solapamiento con precisión ya incluida. |

La ecuación EN no incluye automáticamente pérdidas ni formación de NO₂ en toda la línea. La residencia externa/interna y la formación de NO₂ fuera del presupuesto de EN deben modelarse y estimarse explícitamente si el mensurando y la frontera del sistema las incluyen; no agregarlas como fila EN sin un modelo y evidencia propios.

Los ejemplos informativos emplean \(l_h=104\) nmol/mol para la evaluación horaria y \(l_a=21\) nmol/mol para el promedio anual; no son características asignadas al analizador local. (BS EN 14211:2012: Annex A, pp. físicas 55–56; E.3/E.3.2, pp. 66–70, E.11 en p. 70; E.28, p. 75; E.5/E.29, pp. 77–79; F.1, p. 83; F.15/F.4, p. 90; G, pp. 91–100.)

#### 9 Referencias

- BS EN 14211:2012, quimioluminiscencia y Anexo F informativo.
- JCGM 100:2008, propagación con covarianzas.
- Doval Miñarro et al. (2011), formación NO₂ en línea.
- Gluck et al. (2003), convertidor y matriz en emisiones; transferencia no automática a aire ambiente.
- Pernigotti et al. (2013), calidad e incertidumbre NO₂.

## 4. Ejercicio / actividad

### 4 Ejercicio/actividad — 1:07 a 1:22; acumulado 1:22 (15 min)

**Nombre:** Diagnóstico GPT/convertidor/línea + Presupuesto Tipo B comparativo 3 fichas (espejo M4).

**Organización:** parejas. Una persona consulta salidas precalculadas de las plantillas y del solucionario; otra audita unidades, fuentes, correcciones y decisiones. Cambiar roles después de la Parte A. Se verifica una conversión y se interpretan las salidas; los recálculos completos quedan para consulta, sin nueva actividad obligatoria.

> **Advertencia sobre el dataset de GPT (defecto D4):** el diseño original de titulación dejaba NO residual ≈10 nmol/mol en el nivel más alto (≈6 % del NO inicial), margen demasiado estrecho. La escalera rediseñada y validada en `practica/E04_gpt_eficiencia_convertidor.md` usa NO base 450 nmol/mol y niveles GPT 0–160 nmol/mol, dejando NO residual mínimo de 290 nmol/mol (64.4 % del NO inicial). Use los valores recalculados de ese protocolo, no los del dataset original, al interpretar eficiencia.

> **Advertencia sobre el dataset de línea NOx (defecto D6):** los valores de NO₂ formado en línea del dataset original (0.18–0.62 nmol/mol) subestiman la cinética NO+O₃ en 70–100×; el cálculo corregido con `k=1.8×10⁻¹⁴ cm³ molécula⁻¹ s⁻¹` da 18.45–45.13 nmol/mol para las mismas configuraciones. Ver protocolo real `practica/E07_formacion_no2_linea.md` y la sección "Cálculos correctivos" de su diseño. La Parte B del ejercicio siguiente conserva su dataset y su propósito didáctico (practicar la decisión operativa); úsese esta advertencia para explicar en clase que el nivel absoluto es ilustrativo y no predice el resultado de laboratorio, que se obtiene por separado en E07.

**Enlace con la práctica:** la práctica de laboratorio —contenido aparte del curso— trata con instrumento real los mismos temas de este módulo, como bloque independiente y sin reemplazar los ejercicios de esta sección: `practica/E03_covarianza_no_nox.md` mide la covarianza NO/NOx que la Parte C usa como dato; `practica/E04_gpt_eficiencia_convertidor.md` y `practica/E05_correccion_firmware.md` corresponden a la Parte A; `practica/E07_formacion_no2_linea.md` corresponde a la Parte B.

**Parte A — GPT y eficiencia, 4 min (1:07 a 1:11)**

1. verificar en la salida histórica la exclusión de ceros y coherencia de unidades de caudal;
2. comprobar `NO2_indicado = NOx - NO` en una fila;
3. interpretar el ajuste por ciclo `NO2_indicado = b + eta * NO2_GPT` ya resuelto en `SOL_M6.md`, §2;
4. separar pendiente, incertidumbre y criterio, conservando la advertencia D4.

**Parte B — línea, 2 min (1:11 a 1:13)**

Comparar configuraciones por residencia total, temperatura y `cambio_relativo_pct`. Elegir aceptar/vigilar, reducir residencia y repetir, o invalidar hasta corregir. Criterio 2 % es didáctico.

**Parte C — diferencia y covarianza, 3 min (1:13 a 1:16)**

Usar NOₓ=205, NO=200, η=0.97, u(NOₓ)=1.2, u(NO)=1.0, u(η)=0.01. Contrastar las salidas de plantilla con correlación 0 y 0.70 (`SOL_M6.md`, §4). Explicar el signo de la covarianza y por qué la incertidumbre relativa del NO₂ es grande.

**Parte D — Presupuesto Tipo B comparativo, 6 min (1:16 a 1:22)**

**Datos:** FS 200 ppb, y=100 ppb, \(c_i=1\), gl=Inf, independiente. Certificado gas \(U=1.8,k=2\) **SUPUESTO** común para aislar analizador. Ver [`../modulos/soluciones/SOL_M6_TipoB_NOx.md`](../modulos/soluciones/SOL_M6_TipoB_NOx.md) §§1-5.

| Ficha | Ruido / reproducibilidad | Deriva cero 24h | Deriva span 24h | Linealidad |
|---|---|---|---|---|
| **APNA-370** | reproducibilidad ±1.0%FS=2.0 rect →1.155 | ±1.0%FS/día=2.0 →1.155 | ±1.0%FS/día=2.0 →1.155 | 2.0 →1.155 |
| **Thermo 42i** | 0.20 RMS (1) →0.200 | <0.40 →0.231 | 1%FS=2.0 →1.155 | 2.0 →1.155 |
| **Teledyne T200** | <0.1 RMS →0.100 | <0.5 →0.289 | <0.5%FS=1.0 →0.577 | 2.0 →1.155 |

1. comprobar una conversión: límite \(\pm a\) rect → \(a/\sqrt3\), RMS →/1 o certificado →/k;
2. contrastar las salidas precalculadas \(u_c=\sqrt{\sum u_i^2}\), \(p_i\), ranking, \(U=2u_c\) y \(W=100U/y\);
3. auditar base FS y periodos diario/semanal del APNA, ruido vs reproducibilidad, certificado no viene de Table.

**Resultados esperados (verificados `plantilla_presupuesto.R` casos 5-7 y `plantilla_presupuesto_nox.R`):** APNA \(u_c=2.479,\ U=4.957,\ W=4.96\%\); 42i \(1.89,3.78,3.8\%\); T200 \(1.60,3.21,3.2\%\). Los cuatro límites APNA de ±1%FS (reproducibilidad, derivas diarias y linealidad) aportan cada uno 21.7% de la varianza; certificado supuesto 13.2%. T200 menor por span 0.5%FS. `plantillas/plantilla_presupuesto_nox.R`.

**Producto guiado:** anotar sobre tablas/salidas existentes la interpretación GPT, decisión de línea, efecto de covarianza, filas dominantes Anexo F y auditoría Tipo B (\(u_c/U/W\), ranking y SUPUESTO); usar las ramas causales ya identificadas en §3.3. Cerrar oralmente separando cálculo, supuestos y criterio. Las tablas completas, el diagrama desarrollado y la conclusión escrita quedan como consulta del solucionario.


## 5. Solucionario

## Solución M6 — NO/NO₂/NOₓ por quimioluminiscencia

### 1 Modelo y lectura correcta

NO₂ no se obtiene como señal directa. Modelo mínimo:

\[
c_{NO_2}=c_{NO_x}-c_{NO}.
\]

Si arquitectura exige corrección explícita de eficiencia:

\[
c_{NO_2}=\frac{c_{NO_x}-c_{NO}}{\eta_c}.
\]

Aplicar solo si software no la incorpora. Eficiencia cuantifica fracción convertida; selectividad trata conversión de especies distintas de NO₂; estabilidad trata cambio temporal/ambiental.

### 2 Resultado GPT sintético

Ejecutar:

```bash
Rscript datasets/generar_dataset_nox.R
```

Para cada ciclo, ajustar:

```r
lm(lectura_no2_nmol_mol ~ no2_gpt_nmol_mol, data = subconjunto)
```

Con semilla 20260819, resultados redondeados son: ciclo 1, intercepto 0.442 y pendiente 0.9707; ciclo 2, intercepto 0.145 y pendiente 0.9720; ciclo 3, intercepto 0.072 y pendiente 0.9719. Diferencias frente a parámetros generadores provienen del ruido sintético y cuatro niveles por ciclo. La deriva programada de η, −0.0015 por ciclo, es inobservable frente a la dispersión de las pendientes ajustadas con cuatro niveles y ruido sintético; no debe inferirse una tendencia a partir de estas tres pendientes. Pendiente se interpreta como eficiencia solo dentro del modelo generado; no equivale por sí sola a aprobación del equipo.

Chequeos correctos:

- `lectura_no2_nmol_mol = lectura_nox_nmol_mol - lectura_no_nmol_mol` salvo redondeo;
- concentración cero no entra en estimación de pendiente de niveles GPT;
- caudal de NO en mL/min debe convertirse a L/min antes de mezclar con dilución;
- incertidumbre de eficiencia requiere regresión, repetición y trazabilidad de GPT; `1-eta` no es `u(eta)`.

### 3 Diagnóstico de línea

| Configuración | Residencia total (s) | Cambio (%) | Decisión esperada |
|---|---:|---:|---|
| A corta | 3.01 | 0.90 | aceptar y vigilar |
| B larga | 9.34 | 2.15 | reducir residencia y repetir |
| C larga caliente | 10.56 | 3.10 | invalidar hasta corregir |

Criterio 2 % pertenece al ejercicio, no a EN 14211 ni a regla universal. Controles: reducir longitud/volumen, aumentar caudal dentro de diseño, medir residencia externa e interna, controlar temperatura, revisar filtro y depósitos, verificar caída de presión y repetir prueba.

### 4 Caso diferencial con covarianza

Datos: NOₓ=205 nmol/mol, NO=200 nmol/mol, η=0.97, u(NOₓ)=1.2 nmol/mol, u(NO)=1.0 nmol/mol y u(η)=0.01 (fracción adimensional, independiente de los canales en este caso).

Resultado:

\[
y=\frac{5}{0.97}=5.1546\ \mathrm{nmol/mol}.
\]

Coeficientes:

\[
c_{NO_x}=1.03093,\quad c_{NO}=-1.03093,\quad c_\eta=-5.3141.
\]

#### Sin covarianza, ρ=0

\[
u^2_{canales}=\frac{1.2^2+1.0^2}{0.97^2}=2.5933,
\]

\[
u^2_\eta=(5.3141\times0.01)^2=0.00282,
\]

\[
u_c=1.611\ \mathrm{nmol/mol},\qquad U(k=2)=3.222\ \mathrm{nmol/mol}.
\]

#### Correlación positiva, ρ=0.70

\[
\operatorname{cov}=0.70(1.2)(1.0)=0.84\ (\mathrm{nmol/mol})^2,
\]

\[
u^2_{canales}=\frac{1.2^2+1.0^2-2(0.84)}{0.97^2}=0.8077,
\]

\[
u_c=0.900\ \mathrm{nmol/mol},\qquad U(k=2)=1.800\ \mathrm{nmol/mol}.
\]

Correlación positiva reduce incertidumbre de diferencia por signos opuestos de coeficientes. No seleccionar ρ para obtener resultado favorable; estimarlo con datos o justificarlo desde fuentes compartidas. Este caso y el presupuesto EN siguiente son formulaciones distintas: no sumar otra vez precisiones de canal ni convertidor si esos efectos ya se propagaron aquí.

### 5 Anexo F: valor publicado

Cifras cotejadas con `BS EN 14211_2012.pdf`, F.4, p. física 90 (impresa 88). Anexo informativo; presupuesto del **analizador**: gas/patrón es una entrada, no presupuesto propio del patrón.

F.4 publica \(\sum u_i^2=30.4\ (\mathrm{nmol/mol})^2\), \(u_c=5.5\ \mathrm{nmol/mol}\) y \(W=10.6\%\). Con \(k=2\), \(U=11.0\ \mathrm{nmol/mol}\). Las filas mostradas son las u de F.4 redondeadas; su suma no reproduce exactamente el total publicado, por lo que se adopta el valor de la norma.

**Laboratorio frente a campo:** E.3 incluye \(2u_{r,z}^2+2u_{r,lh}^2\), los efectos sistemáticos una vez y \(u_{EC}^2\). E.5/E.29 reemplaza la precisión al nivel por \(u_{r,C}^2\), donde \(u_{r,C}=\max(\sqrt2u_{r,lh},u_{r,f})\), y añade derivas; F.1 utiliza influencias reales y añade \(u_{zg}^2\). El gas de calibración es \(u_{cg}\), no \(u_{gp}\) (presión). Para convertidor, E.28 usa \((1-E_c/100)l_h\); F.15 adopta por defecto \(u_{EC}=0.02l_h=2.08\) nmol/mol. Es una contribución al resultado, no la incertidumbre adimensional \(u(\eta_c)\). Fuentes: E.3, pp. físicas 66–68; E.28, p. 75; E.5/E.29, pp. 77–79; F.1, p. 83; F.15, p. 90.

**Lectura horario/anual (M6-05, «3.5 Presupuesto informativo EN 14211»):** F.2 usa condiciones reales del sitio frente a las condiciones de ensayo de aprobación y selecciona la mayor entre repetibilidad NO de laboratorio multiplicada por √2 y reproducibilidad NO₂ de campo. G.4 cambia de 104 a 21 nmol/mol, usa 7884 horas válidas y cuatro calibraciones: solo reduce componentes aleatorios conforme a G.3. Promediación instrumental, patrón y convertidor se recalculan al nivel anual; gas cero no disminuye por promediar, H₂O incluso aumenta en las tablas, y las derivas requieren registros entre calibraciones. No se divide todo el presupuesto por √7884. G.1 distingue demostrar el objetivo de desempeño de evaluar un promedio anual real; ninguno de estos ejemplos asigna incertidumbre al equipo propio. Fuentes: `BS EN 14211_2012.pdf`, F.1–F.2, p. física 83; F.4, p. física 90; G.1–G.3, pp. 91–93 y 98–100; G.4, p. 100.

Comparación con 15 % solo válida en contexto europeo de medición fija indicado por estándar. No usar como requisito colombiano sin fuente vigente.

### 6 Conclusión modelo

> NO₂ es diferencia corregida entre canales, no lectura directa. Datos GPT muestran eficiencia cercana a 97 %, pero decisión requiere incertidumbre, selectividad y criterio aplicable. Línea corta permanece bajo criterio didáctico; líneas larga y caliente requieren corrección y repetición. A 5 nmol/mol, incertidumbre de canales domina resultado relativo y cambia mucho al modelar covarianza positiva justificada. Presupuesto Anexo F da uc=5.5 nmol/mol y W=10.6 %, con reproducibilidad, promediación, convertidor y gas como fuentes dominantes.

### 7 Criterios de valoración

**Completa:** modelo y signos correctos; eficiencia por ciclo; decisiones de línea; cálculo con y sin covarianza; total Anexo F; separación criterio/incertidumbre; control APOA-370.

**Parcial:** cálculo principal correcto, pero omite trazabilidad, covarianza, selectividad o condición didáctica del criterio.

**Incorrecta:** NO₂ directo; doble corrección; `1-eta` tratado como incertidumbre; suma lineal; covarianza con signo incorrecto; uso de APOA-370 como NOx.

### 8 Nota de control documental

APOA-370 corresponde a O₃ por absorción UV. El manual local APNA-370 (HORIBA Ambient NOx Monitor, 2021) está disponible; verificar si corresponde al equipo realmente instalado queda a cargo del operador. Ninguna cifra APOA-370 entra en solución NOx.

## 6. Cierre, errores frecuentes y transición

### 5 Errores frecuentes y preguntas típicas

#### 1:22 a 1:26; acumulado 1:26 (4 min)

- llamar “medición directa” a NO₂;
- aplicar corrección por η dos veces;
- tratar eficiencia y selectividad como sinónimos;
- asumir independencia de canales compartidos;
- usar límite de aceptación como incertidumbre estándar;
- ignorar residencia interna o externa;
- sumar fuentes ya incluidas en certificado o reproducibilidad;
- atribuir especificaciones NOx al APOA-370.

**Preguntas cortas:**

1. **¿Toda respuesta NOₓ adicional es NO₂?** No; convertidor puede responder a otras especies NOy.
2. **¿η=0.97 implica u(η)=0.03?** No; eficiencia y su incertidumbre son magnitudes distintas.
3. **¿Correlación positiva siempre reduce incertidumbre?** Reduce varianza de esta diferencia; efecto depende de signos del modelo.
4. **¿Anexo F fija presupuesto completo universal?** No; es ejemplo informativo y fuentes del sitio deben evaluarse.


### 6 Cierre y transición

#### 1:26 a 1:30; acumulado 1:30 (4 min)

Lista oral:

1. ¿NO₂ fue medido o calculado?
2. ¿Eficiencia y selectividad se evaluaron por separado?
3. ¿Software ya corrige convertidor?
4. ¿Canales comparten fuentes y covarianza?
5. ¿Residencia incluye línea e instrumento?
6. ¿Criterios se separaron de incertidumbres estándar?

M7 integrará decisiones documentales, cálculo y validación. Transferencia clave: modelo debe representar arquitectura real antes de llenar presupuesto.

