# Solución M7 — Taller integrador: presupuesto y reporte de incertidumbre

## 1. Alcance, mensurando y modelo

El mensurando es la **fracción de cantidad de ozono en aire seco atribuida a KRISS-SRP5 al compararla, antes del transporte, con BIPM-SRP27 para un valor asignado de 100 nmol mol⁻¹**, expresada en nmol mol⁻¹.

Modelo publicado:

\[
y=a_0+a_1x.
\]

Datos:

- \(x=100\ \mathrm{nmol\ mol^{-1}}\);
- \(a_0=0.41\ \mathrm{nmol\ mol^{-1}}\), \(u(a_0)=0.28\ \mathrm{nmol\ mol^{-1}}\);
- \(a_1=0.9971\), \(u(a_1)=0.0046\);
- \(\operatorname{cov}(a_0,a_1)=-3.47\times10^{-4}\ \mathrm{nmol\ mol^{-1}}\);
- \(c_x=a_1\), \(c_{a_0}=1\), \(c_{a_1}=x\).

Fuentes: KRISS report, §14.1, ecuaciones 9–10, p. 9; BIPM.QM-K1 protocol v2.1, App. 1, ecuación 14, p. 23.

## 2. Presupuesto fotométrico de BIPM-SRP27

La expresión publicada es

\[
u(x)=\sqrt{0.28^2+(2.92\times10^{-3}x)^2}\ \mathrm{nmol\ mol^{-1}}.
\]

Para \(x=100\ \mathrm{nmol\ mol^{-1}}\):

\[
\begin{aligned}
u(x)&=\sqrt{0.28^2+(0.00292\times100)^2}\\
&=\sqrt{0.078400+0.085264}\\
&=0.404554\ \mathrm{nmol\ mol^{-1}}.
\end{aligned}
\]

El término constante procede principalmente del cociente de intensidades \(D\). Las contribuciones relativas de longitud óptica, presión y temperatura crecen con \(x\). La incertidumbre de la sección eficaz común se fija en cero para esta comparación entre fotómetros que emplean el mismo valor convencional; no es cero en todo presupuesto fotométrico posible.

## 3. Presupuesto completado

Estimación:

\[
y=0.41+0.9971(100)=100.120\ \mathrm{nmol\ mol^{-1}}.
\]

Propagación:

\[
u_c^2(y)=a_1^2u^2(x)+u^2(a_0)+x^2u^2(a_1)+2x\operatorname{cov}(a_0,a_1).
\]

| Componente | Origen | Estimación | \(u\) estándar | \(c_i\) | Contribución o término en \(u_c^2\) |
|---|---|---:|---:|---:|---:|
| Valor \(x\) | BIPM App. 1, ec. 14 | 100 nmol mol⁻¹ | 0.404554 nmol mol⁻¹ | 0.9971 | 0.162716 |
| Intercepto \(a_0\) | KRISS §14.1 | 0.41 nmol mol⁻¹ | 0.28 nmol mol⁻¹ | 1 | 0.078400 |
| Pendiente \(a_1\) | KRISS §14.1 | 0.9971 | 0.0046 | 100 nmol mol⁻¹ | 0.211600 |
| Covarianza \(a_0,a_1\) | KRISS §14.1 | \(-3.47\times10^{-4}\) nmol mol⁻¹ | no aplica | \(2x\) | −0.069400 |
| **Combinación** | modelo | 100.120 nmol mol⁻¹ | — | — | **0.383316** |

Comprobación numérica:

\[
\begin{aligned}
u_c^2(y)
&=(0.9971)^2(0.404554)^2+(0.28)^2+(100\times0.0046)^2\\
&\quad+2(100)(-3.47\times10^{-4})\\
&=0.162716+0.078400+0.211600-0.069400\\
&=0.383316\ (\mathrm{nmol\ mol^{-1}})^2,
\end{aligned}
\]

\[
u_c(y)=\sqrt{0.383316}=0.619125\ \mathrm{nmol\ mol^{-1}}.
\]

La mayor contribución positiva a la varianza es la asociada a la pendiente \(a_1\). La covarianza negativa reduce la varianza combinada en \(0.069400\ (\mathrm{nmol\ mol^{-1}})^2\); conservar su signo es indispensable.

## 4. Incertidumbre expandida y reporte

Para el ejercicio obligatorio se usa

\[
k=2,
\]

como aproximación convencional a una cobertura de aproximadamente 95 %. La elección es explícita porque las fuentes utilizadas no proporcionan grados de libertad documentados para todas las entradas y el objetivo del taller es construir e interpretar el presupuesto. No debe presentarse \(k=2\) como factor publicado por KRISS o BIPM.

\[
U=ku_c(y)=2(0.619125)=1.23825\ \mathrm{nmol\ mol^{-1}}.
\]

Las cifras \(y=100.12\) nmol/mol y \(U\approx1.24\) nmol/mol se conservan solo como cálculo intermedio. Para el reporte según la consigna, se redondea \(U\) a dos cifras significativas y la estimación a la misma posición decimal:

\[
y=(100.1\pm1.2)\ \mathrm{nmol/mol},
\]

con \(u_c=0.619\ \mathrm{nmol/mol}\), \(k=2\), \(U=1.2\ \mathrm{nmol/mol}\) y cobertura aproximada de 95 % bajo la convención declarada.

### Declaración conforme a GUM §7

La fracción de cantidad de ozono en aire seco atribuida a KRISS-SRP5 al compararla, antes del transporte, con BIPM-SRP27 para un valor asignado de \(100\ \mathrm{nmol/mol}\) fue \(y=100.1\ \mathrm{nmol/mol}\). El resultado se obtuvo mediante el modelo \(y=a_0+a_1x\), con los parámetros de la regresión previa publicados por KRISS y la incertidumbre de \(x\) del presupuesto fotométrico de BIPM-SRP27. La incertidumbre estándar combinada fue \(u_c=0.619\ \mathrm{nmol/mol}\), incluida la covarianza publicada \(\operatorname{cov}(a_0,a_1)=-3.47\times10^{-4}\ \mathrm{nmol/mol}\). La incertidumbre expandida reportada fue \(U=1.2\ \mathrm{nmol/mol}\), obtenida con \(k=2\), para una cobertura aproximada de 95 % bajo la convención declarada. El resultado se expresa como \((100.1\pm1.2)\ \mathrm{nmol/mol}\), donde el valor después de ± es la incertidumbre expandida. Los parámetros y la covarianza proceden del informe KRISS, §14.1, ecuaciones 9–10, p. 9; \(u(x)\) procede del protocolo BIPM.QM-K1 v2.1, App. 1, ecuación 14, p. 23.

## 5. Material avanzado opcional: Welch–Satterthwaite

Welch–Satterthwaite no forma parte del ejercicio obligatorio. Puede estudiarse con JCGM 100:2008, Anexo G.4, y `handout_teorico_gum_o3.md`, §4.5, cuando se disponga de grados de libertad sustentados para las contribuciones relevantes. No corresponde inventar grados de libertad para reproducir una selección de \(k\); si una aplicación exige una cobertura más rigurosa, deben documentarse la información estadística, el cálculo de \(\nu_{eff}\) y el cuantil utilizado.

## 6. Validación externa, alcance y transferencia a NOx

### Validación externa propuesta

Respuesta válida: repetir comparación después del transporte y contrastar diferencia observada con incertidumbre declarada; usar serie QC histórica bajo condiciones representativas; comparar contra otra SRP o patrón independiente; o repetir evaluación en segundo nivel. Dato debe ser independiente de entradas ya usadas y cubrir condiciones pertinentes. Concordancia razonable apoya orden de magnitud; no prueba presupuesto completo por sí sola.

### Alcance

Ejemplo: “Resultado aplica a comparación previa al transporte entre KRISS-SRP5 y BIPM-SRP27, a 100 nmol mol⁻¹, bajo modelo y condiciones documentados; no representa por sí solo incertidumbre de medición de estación, línea de muestreo ni otros niveles.”

### Transferencia a NOx

Respuesta modelo, 45 palabras: “Mensurando: fracción molar de NO₂ calculada en aire de muestra mediante \(c_{NO_2}=(c_{NO_x}-c_{NO})/\eta_c\). Canales NO y NOx comparten calibración y pueden estar correlacionados. Validación externa: GPT independiente o comparación con método selectivo, bajo condiciones representativas de línea y convertidor.”

Debe reconocerse covarianza como término cruzado, incertidumbre de eficiencia y riesgo de doble corrección si software ya aplica \(\eta_c\).

### Tarjeta de validación O₃/NOx — Respuestas orientativas

Fuente verificada: `USEPA - Appendix D Air Quality Handbook.pdf`, revisión 1, marzo de 2017, plantillas Ozone y NO₂/NOx/NO, **Critical Criteria**, pp. físicas 5 y 11; introducción, pp. físicas 2–4. Se resuelve **una fila por equipo** y se contrastan las tres en el cierre. Los fallos son supuestos didácticos, no mediciones.

| Control, frecuencia y criterio de la plantilla | Evidencia que debe solicitarse | Acción justificada | Periodo de datos potencialmente afectado |
|---|---|---|---|
| QC O₃: cada 14 días; magnitud de diferencia <7.1 % o <1.5 ppb, el límite mayor. Control/frecuencia remiten a Part 58, App. A, §3.1; criterio recomendado con base en DQO §2.3.1.2 | Error calculado, nivel y trazabilidad del patrón, cero/span, alarmas y mantenimiento | Ante falla, distinguir problema del analizador de problema del sistema de comprobación; corregir causa y demostrar restablecimiento | Investigar inicialmente `t₀–t₂`; acotar con controles independientes y cronología. Un control satisfactorio posterior no valida retrospectivamente el periodo |
| QC NO₂/NOx/NO: cada 14 días; magnitud de diferencia <15.1 % o <1.5 ppb, el límite mayor. Control/frecuencia remiten a Part 58, App. A, §3.1.1; criterio recomendado con base en DQO §2.3.1.5 | Último control, vencimiento, registro de omisión y comprobaciones complementarias | Realizar el control omitido, documentar no conformidad y evaluar datos asociados; la omisión no demuestra por sí sola falla instrumental | Señalar vencimiento–`t₂`; ampliar hacia `t₀` si hay indicios previos. No limitar la revisión al instante del hallazgo `t₁` |
| Eficiencia NO₂: durante multipunto, span y auditoría; cada 14 días. Control y >96 % remiten a Part 50, App. F, §§1.5.10 y 2.4.10; frecuencia y banda 96–104.1 % son recomendaciones | Cálculo y datos originales de eficiencia, trazabilidad/estabilidad del ensayo, caudales y respuesta NO/NOx | Si supera 104.1 %, satisface >96 % tal como lo cita la plantilla, pero falla la banda recomendada: investigar sesgo o ensayo, sin atribuir automáticamente deterioro al convertidor | Investigar `t₀–t₂` del control pertinente; delimitar resultados dependientes de conversión. No invalidar automáticamente todos los canales |

`t₀` es el último control satisfactorio pertinente, `t₁` el hallazgo y `t₂` el restablecimiento comprobado. Las tres filas son críticas: la guía plantea invalidar los datos afectados salvo justificación convincente y documentada (p. física 2). La omisión de un chequeo requerido por CFR puede justificar invalidación aun en categorías operacional/sistemática (p. física 3). **Ventana de investigación no equivale a ventana universal de invalidación**; conservar/rechazar datos requiere evidencia y decisión documentadas, no aceptación por defecto. No redondear ni truncar resultados para forzar aceptación (p. física 4).

Las remisiones al CFR son las de esta guía estadounidense de 2017; no verifican su vigencia actual ni crean obligación local. Frecuencias, criterios y tratamiento real del periodo remiten al procedimiento aplicable. Los indicadores agregados de precisión/sesgo de las pp. físicas 7 y 13 no son el criterio de aceptación de un QC individual. Ningún límite de QC equivale a \(u_c\) o \(U\).

### Ficha de seguimiento — Lectura esperada

Respaldo: `BS EN ISO_IEC 17025_2017.pdf`, §§7.6 y 7.7.1, p. física 21; continuación de §7.7.1 y acciones de §7.7.3, p. física 22. La norma vincula contribuciones significativas y seguimiento con detección de tendencias; la ficha de M7-06/E15 no prescribe frecuencias ni criterios universales.

- **E08, ejemplo ilustrativo:** los ceros 0.20/0.75/1.65 nmol/mol crecen y el span corregido 150.20/149.85/148.90 nmol/mol disminuye. Investigar aun dentro de límites, conservar estado encontrado, condiciones e intervenciones y evaluar periodo afectado. Revisar si correcciones y términos de deriva de cero/span siguen sustentados; no sumarlos si `s_PI` ya cubre los mismos efectos.
- **E02/dataset sintético:** aplicar el certificado simulado `X=(lectura_ref+0.4)/1.003`. A nominal 100, las diferencias de ciclos 1–3 son aproximadamente −0.210/−0.569/+0.629 nmol/mol, sin deriva monótona en esos tres puntos; revisar también residuos y todos los niveles. No inventar una falla del dataset conforme ni extrapolar a un año. Curvatura o cambio persistente, si aparecen, motivan revisar rango/modelo, pendiente y residual antes de recalcular.
- **Registro y decisión:** identificar control, criterio/procedimiento y versión, equipo, fecha, responsable, datos originales, tendencia, acción, periodo y motivo para mantener/revisar modelo o incertidumbre. Si el control sale de criterio, prevenir el reporte de resultados incorrectos; si solo hay tendencia, investigar sin invalidación automática. Aumentar `U` no convierte un dato inválido en válido; datos usados para estimar componentes no son validación independiente.

## 7. Rúbrica corta

| Criterio | Puntaje |
|---|---:|
| Define mensurando, unidad, nivel, alcance y modelo | 1.5 |
| Calcula \(u(x)\) y completa celdas sin doble conteo | 1.5 |
| Propaga \(a_0\), \(a_1\), \(u(x)\) y covarianza con signo | 2.0 |
| Calcula \(u_c\), aplica \(k=2\), obtiene \(U\) y redondea | 1.5 |
| Presenta reporte coherente con GUM §7 y QUAM cap. 9 | 1.5 |
| Propone validación externa pertinente | 1.0 |
| Transfiere método a NOx: mensurando, dependencia y validación | 1.0 |
| **Total** | **10** |

La tarjeta EPA y la ficha se contrastan de forma formativa dentro de los tiempos de M7-05/M7-06, sin añadir puntaje ni sustituir el presupuesto evaluado.

## 8. Errores esperables y cierre

- Clasificar una fuente como Tipo A o Tipo B únicamente por su distribución.
- Llamar al mensurando solo “concentración” o cambiar de unidad sin documentarlo.
- Sumar \(0.28\) y \(2.92\times10^{-3}x\) linealmente.
- Usar la expresión resumida de \(u(x)\) y volver a agregar \(L_{opt}\), \(P\), \(T\) y \(D\).
- Incluir la incertidumbre de \(\sigma\) aunque ambos fotómetros usan el mismo valor convencional, o afirmar que siempre es cero.
- Eliminar el signo negativo de la covarianza o tratarla como incertidumbre independiente.
- Omitir \(u(x)\) y calcular solo la incertidumbre de la recta condicionada a un \(x\) exacto.
- Atribuir \(k=2\) al protocolo BIPM o al informe KRISS.
- Afirmar que \(k=2\) resulta de Welch–Satterthwaite sin calcular grados efectivos sustentados.
- Redondear contribuciones antes de terminar la combinación.
- Informar únicamente \(U\) sin \(u_c\), \(k\), cobertura, modelo y fuentes.

El cierre conecta mensurando, fotometría UV, SRP, propagación, covarianza y reporte. La secuencia transferible es: definir, modelar, documentar, propagar, revisar, interpretar y reportar.
