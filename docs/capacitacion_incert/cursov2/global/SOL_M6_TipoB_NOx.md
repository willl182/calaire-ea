# Solución M6-TipoB — Presupuesto Tipo B del analizador NOx a 100 nmol/mol (espejo de M4)

## 1. Enunciado resumido

Construya el presupuesto **Tipo B** del canal **NOx** por quimioluminiscencia para una indicación de **100 nmol/mol** (use numéricamente 100 ppb), escala completa **FS = 200 ppb**, coeficientes de sensibilidad **c_i = 1**, independencia y **gl = Inf**. Calcule el total, ordene contribuciones, audite filas marcadas **SUPUESTO**, construya diagrama causal, clasifique cobertura/calidad, proponga reemplazo de tres filas, describa presupuesto híbrido y evalúe dependencia con el nivel. Compare cualitativamente con O₃ M4 sin formar totales cruzados indebidos.

> **Control documental:** APOA-370 es analizador O₃ por absorción UV y no es fuente instrumental NOx. El manual local `APNA-370_Operaton_Manual_GZ9100497232L.pdf` (HORIBA Ambient NOx Monitor, 2021) está disponible; verificar si corresponde al equipo instalado queda a cargo del operador. Los valores H₂O y convertidor tomados del ejemplo informativo EN 14211 Anexo F no sustituyen especificaciones del equipo local.

## 2. Solución paso a paso

### 1. Modelo y conversiones

Para cada componente expresado en ppb equivalentes:

\[
u_i(y)=|c_i|u(x_i), \qquad c_i=1 .
\]

Conversiones:

- RMS como incertidumbre estándar: \(u=x\), divisor 1;
- límite bilateral \(\pm a\) rectangular: \(u=a/\sqrt3\);
- incertidumbre expandida de certificado: \(u=U/k\).

Combinación y participación:

\[
u_c(y)=\sqrt{\sum_i u_i^2(y)}, \qquad p_i=100\frac{u_i^2}{u_c^2}.
\]

Cadena por fila: \(\text{dato}\rightarrow a_i\rightarrow u(x_i)\rightarrow u_i(y)\rightarrow u_i^2\rightarrow p_i\). Todas las entradas ya están en ppb equivalentes y \(c_i=1\), por lo que \(u_i(y)=u(x_i)\) numéricamente, pero se distingue el paso para no ocultar la propagación.

### 2. Conversión de cada entrada

Suma de varianzas de referencia para porcentajes: \(\sum u_j^2 = 3.9167\ \text{ppb}^2\).

1. **Ruido RMS** — 0.30 ppb RMS, normal, divisor 1

\[
0.30\ \text{ppb RMS}\rightarrow u(x_1)=0.30/1=0.3000\ \text{ppb},\quad u_1(y)=0.3000,\quad u_1^2=0.0900,\quad p_1=2.30\%.
\]

2. **Deriva de cero 24 h** — límite ±1.0 ppb, rectangular

\[
\pm1.0\ \text{ppb}\rightarrow u(x_2)=1.0/\sqrt3=0.5774\ \text{ppb},\quad u_2^2=0.3333,\quad p_2=8.51\%.
\]

3. **Deriva de span 24 h — SUPUESTO** — 1.5 % de la lectura de 100 ppb, rectangular

\[
1.5\%\ \text{de lectura}\rightarrow a_3=1.5\ \text{ppb},\quad u(x_3)=1.5/\sqrt3=0.8660\ \text{ppb},\quad u_3^2=0.7500,\quad p_3=19.15\%.
\]

4. **Linealidad** — 1 % FS de 200 ppb, rectangular

\[
1\%\ \text{FS}\rightarrow a_4=2.0\ \text{ppb},\quad u(x_4)=2.0/\sqrt3=1.1547\ \text{ppb},\quad u_4^2=1.3333,\quad p_4=34.04\%.
\]

5. **Interferencia H₂O — SUPUESTO** — límite ±0.60 ppb tomado de EN 14211 Anexo F sin validación local, rectangular

\[
\pm0.60\ \text{ppb}\rightarrow u(x_5)=0.60/\sqrt3=0.3464\ \text{ppb},\quad u_5^2=0.1200,\quad p_5=3.06\%.
\]

6. **Eficiencia del convertidor — SUPUESTO** — efecto equivalente ±1.20 ppb, rectangular

\[
\pm1.20\ \text{ppb}\rightarrow u(x_6)=1.20/\sqrt3=0.6928\ \text{ppb},\quad u_6^2=0.4800,\quad p_6=12.26\%.
\]

7. **Certificado gas de calibración — SUPUESTO** — \(U=1.8\) ppb, \(k=2\)

\[
U=1.8,k=2\rightarrow u(x_7)=0.9000\ \text{ppb},\quad u_7^2=0.8100,\quad p_7=20.68\%.
\]

### 3. Presupuesto, contribuciones y ranking

| Ranking | Componente | Dato entrada | PDF y divisor | \(u_i(y)\) (ppb) | \(u_i^2\) (ppb²) | var % |
|---:|---|---:|---|---:|---:|---:|
| 1 | Linealidad | 2.0 ppb | rectangular, \(\sqrt3\) | 1.1547 | 1.3333 | **34.0** |
| 2 | Certificado gas | \(U=1.8,k=2\) | normal, 2 | 0.9000 | 0.8100 | **20.7** |
| 3 | Deriva span 24h SUPUESTO | 1.5 ppb | rectangular, \(\sqrt3\) | 0.8660 | 0.7500 | **19.1** |
| 4 | Convertidor SUPUESTO | 1.20 ppb | rectangular, \(\sqrt3\) | 0.6928 | 0.4800 | 12.3 |
| 5 | Deriva cero 24h | 1.0 ppb | rectangular, \(\sqrt3\) | 0.5774 | 0.3333 | 8.5 |
| 6 | H₂O SUPUESTO | 0.60 ppb | rectangular, \(\sqrt3\) | 0.3464 | 0.1200 | 3.1 |
| 7 | Ruido RMS | 0.30 ppb | normal, 1 | 0.3000 | 0.0900 | 2.3 |
| | **Suma** | | | | **3.9167** | **100.0** |

El ranking es matemático; no demuestra validez, pertinencia ni independencia.

### 4. Incertidumbre combinada, expandida y relativa

\[
\sum u_i^2 =0.0900+0.3333+0.7500+1.3333+0.1200+0.4800+0.8100=3.9167\ \text{ppb}^2
\]

\[
u_c=\sqrt{3.9167}=1.979\ \text{ppb}\approx1.98\ \text{ppb}
\]

Desarrollo explícito:

\[
u_c=\sqrt{0.30^2+\left(\frac{1.0}{\sqrt3}\right)^2+\left(\frac{1.5}{\sqrt3}\right)^2+\left(\frac{2.0}{\sqrt3}\right)^2+\left(\frac{0.60}{\sqrt3}\right)^2+\left(\frac{1.20}{\sqrt3}\right)^2+\left(\frac{1.8}{2}\right)^2}=1.98\ \text{ppb}
\]

Con \(gl=\infty\), \(k=2\):

\[
U=2u_c=3.958\ \text{ppb}\approx4.0\ \text{ppb},\qquad W=100U/y=100(3.958/100)=3.96\%\approx4.0\%.
\]

### 5. Auditoría de filas SUPUESTO

| Fila | Auditoría | Decisión ejercicio | Acción para presupuesto defendible |
|---|---|---|---|
| Deriva span 24h SUPUESTO | **Interpretación no respaldada.** Usa 1.5 % de lectura en 24 h; la ficha local APNA-370 y el núcleo EN 14211 declaran deriva de span como % de FS por periodo largo (típ. 1 % FS por semana/mes según versión). Porcentaje sobre lectura ≠ sobre FS y 24 h ≠ periodo especificado. | Se conserva sin corregir para reproducir el caso y se marca como supuesto didáctico. | Sustituir por historial de verificaciones de span del sistema real o modelo temporal justificado; no convertir “por semana” en “por 24 h” cambiando etiqueta. |
| H₂O SUPUESTO | **Fuente adicional requerida.** 0.60 ppb parafrasea EN 14211 Anexo F informativo; la matriz local (humedad, interferentes) no ha sido caracterizada. | Se mantiene como límite rectangular. | Ensayo de interferencia H₂O en matriz real o dato de validación del sitio; separar de otros interferentes y evitar doble conteo con reproducibilidad. |
| Convertidor SUPUESTO | **Fuente adicional requerida.** 1.20 ppb no procede de manual del equipo instalado; EN Anexo F es ejemplo informativo y convertidor real requiere GPT y selectividad. | Se mantiene como límite rectangular. | Medir eficiencia \(\eta_c\) por GPT (`practica/E04`) y su incertidumbre por regresión; distinguir eficiencia/selectividad/estabilidad; verificar si firmware ya corrige. |
| Certificado gas | **Fuente adicional requerida.** \(U=1.8,k=2\) es entrada supuesta, no dato de Table del equipo. | Conversión \(u=0.90\) correcta. | Certificado real vigente: mensurando, nivel, trazabilidad, vigencia, \(k\) y cobertura; declarar si ya incluye repetibilidad/presión. |

Ruido, deriva cero y linealidad sí tienen correspondencia documental genérica, conservando condiciones (RMS a 60 s, deriva 24 h, linealidad ±1 % FS).

### 6. Diagrama causal, cobertura y plan de reemplazo

```
Mensurando: fracción molar de NOx a la entrada del analizador, promediada 60 s,
            100 nmol/mol, escala 200, sin corrección externa de convertidor
├─ Respuesta instrumental: ruido, linealidad
├─ Estabilidad: deriva cero, deriva span
├─ Matriz/interferencias: H2O
├─ Conversión química: eficiencia convertidor
└─ Referencia: certificado gas
```

Clasificación:

| Fila | Calidad actual | Cobertura principal | Reemplazo recomendado |
|---|---|---|---|
| Ruido RMS | Verificada 60 s | Dispersión a promedio declarado | Precisión intermedia QC / covarianza medida E03 |
| Deriva cero | Verificada 24 h | Cambio aditivo corto | QC de ceros E08 (≥7 d) |
| Deriva span | Supuesto/extrapolada | No demostrada a 24 h | Historial span del sistema real |
| Linealidad | Verificada FS | Falta de ajuste documental | GPT multipunto E04 + residual |
| H₂O | Faltante | Ejemplo EN no validado | Ensayo interferencia matriz real |
| Convertidor | Faltante | Ejemplo EN no validado | GPT eficiencia + selectividad E04/E05 |
| Certificado | Faltante | Valor supuesto | Certificado real E14 |

Plan válido elige tres reemplazos y retira filas incluidas en \(u_{PI}\) para evitar doble conteo. Presupuesto híbrido conceptual:

\[
u_c^2=u_{PI}^2+u_{patron}^2+u_{\text{externas no cubiertas}}^2,
\]

sin sumar de nuevo ruido, deriva, operador o ambiente si ya están en \(u_{PI}\) (QUAM cap. 7).

### 7. Dependencia con el nivel

\[
u(c)=\sqrt{u_0^2+(u_r c)^2},
\]

- 10 nmol/mol: domina \(u_0\) (cero, ruido, resolución);
- 100 nmol/mol: ambos relevantes;
- 180 nmol/mol: domina \(u_r c\) (span, pendiente, patrón relativo).

Cerca de cero no usar \(W\) como resumen único; intervalo simétrico puede incluir valores no físicos (QUAM App. F).

### 8. Comparación prudente con O₃ M4

Linealidad: ambos 1 % FS → 2.0 ppb límite → \(u=1.15\) ppb. Ruido: O₃ 0.25 ppb RMS vs NOx 0.30 ppb RMS, no equivalentes sin revisar promedio y matriz. Deriva cero: O₃ <1 ppb/24 h vs NOx 1 ppb/24 h, homólogos solo conservando periodo. Deriva span: ambos casos didácticos usan % de lectura en 24 h como SUPUESTO frente a especificación real por mes/semana; no equiparar. No calcular total cruzado O₃+NOx ni usar APOA-370 como fuente NOx.

## 3. Resultado final destacado

> **Caso NOx Tipo B a 100 nmol/mol:** \(u_c=1.98\ \text{ppb}\); \(U(k=2)=4.0\ \text{ppb}\); \(W=4.0\%\). Ranking: **linealidad 34.0 %, certificado 20.7 %, deriva span SUPUESTO 19.1 %**. Tres filas requieren fuente adicional y deriva span es el supuesto documental más evidente, pese a ser tercera contribución.

## 4. Criterios de valoración

### Respuesta completa
- fórmulas de conversión, combinación, expansión y \(W\);
- siete filas con valor, PDF, divisor, \(u_i\), \(u_i^2\), \(p_i\);
- \(u_c\approx1.98\), \(U\approx4.0\), \(W\approx4.0\%\);
- ranking correcto;
- auditoría de cuatro SUPUESTO incluida deriva span (24 h vs periodo real y lectura vs FS);
- diagrama causal, cobertura, tres reemplazos concretos (E03/E04/E08/E14), estructura híbrida y dominancia cualitativa a 10/100/180.

### Respuesta parcial
- combinación correcta pero omite \(p_i\), auditoría de H₂O/convertidor, o confunde FS con lectura.

### Respuesta incorrecta
- suma lineal de \(u_i\); trata todo límite como \(u\) sin \(\sqrt3\); usa 1.5 % de FS en vez de lectura sin justificar; presenta deriva span como spec verificada; suma APOA-370 o EN totales a este presupuesto; atribuye H₂O/convertidor a manual del equipo.

## 5. Comparativa con fichas reales — APNA-370 vs Thermo 42i vs Teledyne T200 (FS 200 ppb, y=100 ppb)

> **Fuentes:** APNA-370 Operation Manual (GZ9100497232L), p. física 104 (impresa 92): deriva de cero/span “±1.0% of the full scale/day” y “±2.0% of the full scale/week (ambient temperature change: within 5°C)”; reproducibilidad y linealidad “±1.0% of the full scale”. La tabla no especifica ruido; sensibilidad mínima: “0.5 ppb (2σ)” para rangos ≤0.2 ppm y “0.5% (2σ) of the full scale” por encima. La ficha comercial `APNA-370-english.pdf` p. 2 agrega deriva cero ±1.0 ppb/día, que el manual no confirma; se adopta el manual. Thermo 42i manual Table 1-1 + catálogo; Teledyne T200 `SAL000046J` (11.04.21) y manual Table 2-1. Certificado gas \(U=1.8,k=2\) se mantiene **SUPUESTO** común para aislar aporte del analizador; no es spec de Table.

| Fila (PDF/divisor) | APNA-370 valor → \(u_i\) | Thermo 42i valor → \(u_i\) | Teledyne T200 valor → \(u_i\) |
|---|---|---|---|
| Reproducibilidad / ruido RMS | APNA reproducibilidad ±1.0% FS, rectangular: **2.0 ppb →1.155** | 0.20 ppb RMS →0.200 | <0.1 ppb RMS →0.100 |
| Deriva cero 24h (rect,√3) | **±1.0%FS/día=2.0 ppb →1.155** | **<0.40 ppb →0.231** | **<0.5 ppb →0.289** |
| Deriva span 24h (rect,√3) | **±1.0% FS/día =2.0 →1.155** | **±1% FS =2.0 →1.155** | **<0.5% FS =1.0 →0.577** |
| Linealidad 1%FS (rect,√3) | **2.0 →1.155** | **2.0 →1.155** | **2.0 →1.155** |
| Sensibilidad mínima / LDL, no usada aquí | APNA: 0.5 ppb (2σ) para rangos ≤0.2 ppm; 0.5%FS (2σ) para >0.2 ppm | LDL 0.40 ppb →0.400 (informativo) | LDL <0.2 ppb →0.200 (informativo) |
| **Certificado SUPUESTO (normal,2)** | **1.8 →0.900** | **1.8 →0.900** | **1.8 →0.900** |

Suma 5 filas analizador + certificado (sin LDL):

\[
\begin{aligned}
u_{c,APNA}&=\sqrt{1.155^2+1.155^2+1.155^2+1.155^2+0.90^2}= \sqrt{6.1433}=2.479\ \text{ppb},\ U=4.957,\ W=4.96\%\\
u_{c,42i}&=\sqrt{0.20^2+0.231^2+1.155^2+1.155^2+0.90^2}= \sqrt{3.572}=1.890\ \text{ppb},\ U=3.78,\ W=3.78\%\\
u_{c,T200}&=\sqrt{0.10^2+0.289^2+0.577^2+1.155^2+0.90^2}= \sqrt{2.570}=1.603\ \text{ppb},\ U=3.21,\ W=3.21\%
\end{aligned}
\]

APNA: repetibilidad, deriva cero diaria, deriva span diaria y linealidad aportan cada una 21.7 % de la varianza total; el certificado supuesto aporta 13.2 %. T200 resulta menor por **span <0.5% FS** frente a 1% FS de los otros. Verificación `Rscript plantillas/plantilla_presupuesto_nox.R` → `[OK] comparativa APNA/42i/T200`. No sumar fichas entre sí ni atribuir certificado a Table; el manual APNA especifica ±2.0%FS/semana si el cambio de temperatura ambiente está dentro de 5 °C. **Reproducibilidad APNA ≠ ruido RMS** de otras fichas aunque ambos se expresen como `u`.

## 6. Notas para instructor

- Resolver el caso sintético **sin corregir entradas** para separar cálculo reproducible de auditoría.
- Exigir que el porcentaje indique base (lectura vs FS) y periodo antes de aceptar cifra.
- Recordar: mayor contribución ≠ entrada mejor sustentada; deriva span es ejemplo.
- Aceptar redondeos si \(\sum u_i^2\approx3.92\) y resultados coinciden.
- **Comparativa real:** pedir que identifiquen que APNA y 42i comparten span 1% FS/día pero T200 declara 0.5% FS/día; que LDL no es \(u\) directa; y que no se forma total cruzado O₃+NOx.
- Extensión opcional a NO₂: aplicar modelo diferencial \(c_{NO2}=(c_{NOx}-c_{NO})/\eta_c\) con plantilla covarianza; mostrar que correlación 0.70 reduce \(u_c\) de 1.61 a 0.90 ppb a 5 nmol/mol (SOL_M6 §4).
