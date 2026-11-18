# M6 — Incertidumbre en analizadores de NO, NO₂ y NOₓ por quimioluminiscencia

## 1 Ficha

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

## 2 Objetivos específicos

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

## 3. Guion de exposición con tiempos

El libreto de exposición está organizado en páginas/diapositivas Markdown independientes. Cada página conserva el texto dictable, el minutaje y sus apoyos; este apartado funciona como índice.

1. [M6 — Página 01 — 3.1 Qué mide analizador NOx — 0:00 a 0:12; acumulado 0:12 (12 min)](../paginas/M6_01_3_1_que_mide_analizador_nox_0_00_a_0_12_acumulado_0_12_12_min.md)
2. [M6 — Página 02 — 3.2 Modelo, convertidor y covarianza — 0:12 a 0:27; acumulado 0:27 (15 min)](../paginas/M6_02_3_2_modelo_convertidor_y_covarianza_0_12_a_0_27_acumulado_0_27_15_min.md)
3. [M6 — Página 03 — 3.3 Fuentes específicas — 0:27 a 0:45; acumulado 0:45 (18 min)](../paginas/M6_03_3_3_fuentes_especificas_0_27_a_0_45_acumulado_0_45_18_min.md)
4. [M6 — Página 04 — 3.4 Lectura crítica de fichas NOx — 0:45 a 0:55; acumulado 0:55 (10 min)](../paginas/M6_04_3_4_lectura_critica_fichas_nox_0_45_a_0_55_acumulado_0_55_10_min.md)
5. [M6 — Página 05 — 3.5 Presupuesto informativo EN 14211 — 0:55 a 1:07; acumulado 1:07 (12 min)](../paginas/M6_05_3_5_presupuesto_informativo_en_14211_0_55_a_1_07_acumulado_1_07_12_min.md)

## 4 Ejercicio/actividad — 1:07 a 1:22; acumulado 1:22 (15 min)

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
3. auditar la base FS y los periodos (APNA: especificaciones diarias y semanales), ruido vs reproducibilidad, certificado no viene de Table.

**Resultados esperados (verificados `plantilla_presupuesto.R` casos 5-7 y `plantilla_presupuesto_nox.R`):** APNA \(u_c=2.479,\ U=4.957,\ W=4.96\%\); 42i \(1.89,3.78,3.8\%\); T200 \(1.60,3.21,3.2\%\). Los cuatro límites APNA de ±1%FS (reproducibilidad, derivas diarias y linealidad) aportan cada uno 21.7% de la varianza; el certificado supuesto aporta 13.2%. T200 resulta menor por span 0.5%FS. Manual APNA-370, p. física 104; la deriva cero aditiva de ±1.0 ppb/día de la ficha comercial no aparece en el manual. La tabla del manual no especifica ruido y define sensibilidad mínima de detección 0.5 ppb (2σ) en rangos ≤0.2 ppm o 0.5%FS (2σ) por encima. Plantilla `plantillas/plantilla_presupuesto_nox.R` comparativa APNA/42i/T200.

**Producto guiado:** anotar sobre tablas/salidas existentes la interpretación GPT, decisión de línea, efecto de covarianza, filas dominantes Anexo F y auditoría Tipo B (\(u_c/U/W\), ranking y SUPUESTO); usar las ramas causales ya identificadas en §3.3. Cerrar oralmente separando cálculo, supuestos y criterio. Las tablas completas, el diagrama desarrollado y la conclusión escrita quedan como consulta del solucionario.

## 5 Errores frecuentes y preguntas típicas

### 1:22 a 1:26; acumulado 1:26 (4 min)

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

## 6 Cierre y transición

### 1:26 a 1:30; acumulado 1:30 (4 min)

Lista oral:

1. ¿NO₂ fue medido o calculado?
2. ¿Eficiencia y selectividad se evaluaron por separado?
3. ¿Software ya corrige convertidor?
4. ¿Canales comparten fuentes y covarianza?
5. ¿Residencia incluye línea e instrumento?
6. ¿Criterios se separaron de incertidumbres estándar?

M7 integrará decisiones documentales, cálculo y validación. Transferencia clave: modelo debe representar arquitectura real antes de llenar presupuesto.
