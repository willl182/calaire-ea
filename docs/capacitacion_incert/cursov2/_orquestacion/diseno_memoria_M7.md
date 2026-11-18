# Diseño implementable — memoria_calculo_M7.xlsx

## 1. Contrato y fuentes

Fuente normativa del diseño: `_orquestacion/BRIEF.md`. Fuente de resultados: `modulos/soluciones/SOL_M7.md`, §§1–8. Datos de seguimiento: `datasets/dataset_verificacion_multipunto.csv` y su `dataset_metadata.md`. Se inspeccionaron mediante `unzip -p` los estilos de M4 y M3 y la estructura de la primera hoja de M4. Se conserva la estructura M4 (cálculos, Auditoria, README), pero prevalecen las correcciones obligatorias del BRIEF: entradas como valores, fórmulas reales y colores semánticos M3. No copiar los porcentajes multiplicados por 100, las constantes escritas como fórmulas ni los colores de entrada de M4.

Libro sin macros, sin vínculos externos, sin gráficos y sin hojas ocultas. Orden exacto:

1. `M7_Modelo` — SOL §§1–2, entradas y fotometría.
2. `M7_Presupuesto` — SOL §3, propagación con covarianza.
3. `M7_Reporte` — SOL §§4–5, expansión y redondeo.
4. `Datos_E02` — CSV completo, certificado simulado y diferencias.
5. `M7_Seguimiento` — SOL §6, chequeo a nominal 100 y evidencia cualitativa.
6. `M7_Rubrica` — SOL §7, puntaje máximo, no calificación automática.
7. `Auditoria` — riesgos, límites y controles técnicos.
8. `README` — uso, trazabilidad y alcance.

Las fórmulas de este documento usan nombres Excel ingleses, coma de argumentos, punto decimal y `=` inicial. En XML `<f>` se elimina únicamente el primer `=` y se escapan `<`, `>` y `&`. Cadenas de fórmula llevan `<c t="str"><f>…</f><v>OK</v></c>` o el texto cacheado correspondiente; textos constantes usan `inlineStr`. Números son numéricos, no cadenas. Toda fórmula debe llevar caché calculada en Python con biblioteca estándar, sin redondear intermediarios; no escribir fórmulas como texto. `calcPr`: `calcMode="auto" fullCalcOnLoad="1" forceFullCalc="1"`.

Cada fila tabulada abajo define su etiqueta en A y sus valores/fórmulas en las columnas indicadas. Celdas no especificadas quedan vacías, no se rellenan con ceros. Todas las referencias SOL y tolerancias son VALORES independientes; nunca fórmulas que apunten al resultado que verifican. Un control OK demuestra reproducción numérica, no conformidad metrológica ni aceptación de datos.

## 2. Estilos y presentación

IDs locales de `cellXfs` del nuevo libro (no índices heredados de M3). Fuente Calibri 11, color por defecto `FF1F1F1F`, bordes finos `FFD9E1F2`, alineación vertical superior. Texto ajustado salvo números. Rellenos sólidos con `fgColor` ARGB; fondos blancos donde no se indique.

| ID | Uso | Relleno | Fuente | Formato |
|---:|---|---|---|---|
| 0 | Etiqueta / texto normal | FFFFFFFF | FF1F1F1F | General |
| 1 | Encabezado | FF1F4E78 | FFFFFFFF, negrita | General, centrado, ajuste |
| 2 | Entrada numérica | FFFFF2CC | FF1F1F1F | 0.000000 |
| 3 | Fórmula numérica | FFD9EAF7 | FF1F1F1F | 0.000000 |
| 4 | Control textual | FFE2F0D9 | FF1F1F1F, negrita | General |
| 5 | Evidencia / fuente / referencia SOL / tolerancia | FFE7E6E6 | FF1F1F1F | General |
| 6 | Fórmula porcentaje (fracción) | FFD9EAF7 | FF1F1F1F | 0.00% |
| 7 | Entrada entera | FFFFF2CC | FF1F1F1F | 0 |
| 8 | Fórmula de reporte decimal | FFD9EAF7 | FF1F1F1F | 0.0 |
| 9 | Fórmula textual | FFD9EAF7 | FF1F1F1F | General, ajuste |
| 10 | Evidencia numérica / SOL / tolerancia | FFE7E6E6 | FF1F1F1F | 0.000000 |
| 11 | Entrada textual | FFFFF2CC | FF1F1F1F | General, ajuste |
| 12 | Entrada porcentaje (fracción) | FFFFF2CC | FF1F1F1F | 0.00% |

Formatos personalizados: 164=`0.000000`, 165=`0.00%`, 166=`0.0`; enteros usan formato incorporado 1. Aplicar estilo 1 a toda fila 1 del rango usado; A de filas de datos estilo 0; fuente y notas estilo 5. Cada celda con fórmula recibe 3/6/8/9 salvo controles (4). Referencias y tolerancias numéricas reciben 10. El gris distingue referencias fijas de entradas editables del modelo.

Formato condicional en todos los controles: texto igual a `REVISAR`, relleno `FFFCE4D6`, fuente `FF9C0006`; `OK` mantiene verde. No depender solo del color: conservar texto. Todas las hojas: `showGridLines="0"`, congelar fila 1 (`ySplit=1`, `topLeftCell=A2`); autofiltro solo en `Datos_E02!A1:L25` y `Auditoria!A1:F19`. Sin combinaciones de celdas. Alto fila 1: 32; resto 24 como mínimo, notas largas 72–120, sin cortar contenido. Anchos en caracteres, por hoja, especificados abajo.

## 3. Hoja M7_Modelo — A1:G17

Columnas A:G: `Magnitud`, `Valor / cálculo`, `Unidad`, `Valor SOL`, `Tolerancia absoluta`, `Control`, `Fuente / interpretación`. Anchos: 27, 22, 25, 18, 20, 14, 85.

| Fila | A | B (valor o fórmula exacta) | C | D valor SOL | E tolerancia | G |
|---:|---|---|---|---:|---:|---|
| 2 | x | 100 | nmol/mol | 100 | 0 | SOL §1, valor asignado BIPM-SRP27 |
| 3 | a0 | 0.41 | nmol/mol | 0.41 | 0 | KRISS §14.1, ec. 9–10, p. 9; SOL §1 |
| 4 | u(a0) | 0.28 | nmol/mol | 0.28 | 0 | SOL §1 |
| 5 | a1 | 0.9971 | 1 | 0.9971 | 0 | SOL §1 |
| 6 | u(a1) | 0.0046 | 1 | 0.0046 | 0 | SOL §1 |
| 7 | cov(a0,a1) | -0.000347 | nmol/mol | -0.000347 | 0 | Covarianza publicada; no es u ni varianza individual |
| 8 | Constante fotométrica | 0.28 | nmol/mol | — | — | BIPM.QM-K1 v2.1, App. 1, ec. 14, p. 23; SOL §2 |
| 9 | Coeficiente fotométrico | 0.00292 | 1 | — | — | SOL §2; distinto de u(a1) |
| 10 | Término constante² | =B8^2 | (nmol/mol)² | 0.078400 | 0.0000005 | SOL §2 |
| 11 | Término proporcional² | =(B9*B2)^2 | (nmol/mol)² | 0.085264 | 0.0000005 | SOL §2 |
| 12 | u(x) | =SQRT(SUM(B10:B11)) | nmol/mol | 0.404554 | 0.0000005 | Expresión resumida; no agregar L, P, T ni D otra vez |
| 13 | c_x | =B5 | 1 | 0.9971 | 0 | SOL §1 |
| 14 | c_a0 | 1 | 1 | 1 | 0 | Derivada analítica del modelo, constante documentada |
| 15 | c_a1 | =B2 | nmol/mol | 100 | 0 | SOL §1 |
| 16 | Coeficiente covarianza | =2*B2 | nmol/mol | 200 | 0 | Derivado de ecuación SOL §3, no cifra tabulada |
| 17 | y | =B3+B5*B2 | nmol/mol | 100.120 | 0.0005 | SOL §3 |

B2:B9 y B14 son entradas estilo 2; restantes B son fórmulas estilo 3. D/E vacíos en filas 8–9 (el guion de la tabla significa celda ausente). F8:F9 vacías. Para cada r en {2,3,4,5,6,7,10,11,12,13,14,15,16,17}: `F[r]=IF(ABS(B[r]-D[r])<=E[r],"OK","REVISAR")`, sustituyendo [r] por el número de fila (ejemplo F12: `=IF(ABS(B12-D12)<=E12,"OK","REVISAR")`). D13:D16 son controles de identidad analítica, no nueva evidencia experimental. No vincular B4 y B8 entre sí aunque tengan el mismo número: son magnitudes diferentes.

## 4. Hoja M7_Presupuesto — A1:J12

Columnas A:J: `Componente / resultado`, `Estimación / cálculo`, `u estándar`, `Sensibilidad / coeficiente`, `Término en varianza`, `Unidad del término`, `Valor SOL`, `Tolerancia absoluta`, `Control`, `Origen / nota`. Anchos: 30, 22, 20, 24, 22, 24, 18, 20, 14, 85.

| Celda | Fórmula exacta |
|---|---|
| B2 | =M7_Modelo!B2 |
| C2 | =M7_Modelo!B12 |
| D2 | =M7_Modelo!B13 |
| E2 | =(C2*D2)^2 |
| B3 | =M7_Modelo!B3 |
| C3 | =M7_Modelo!B4 |
| D3 | =M7_Modelo!B14 |
| E3 | =(C3*D3)^2 |
| B4 | =M7_Modelo!B5 |
| C4 | =M7_Modelo!B6 |
| D4 | =M7_Modelo!B15 |
| E4 | =(C4*D4)^2 |
| B5 | =M7_Modelo!B7 |
| D5 | =M7_Modelo!B16 |
| E5 | =B5*D5 |
| B7 | =M7_Modelo!B17 |
| E8 | =SUM(E2:E5) |
| E9 | =SQRT(E8) |
| E10 | =SUM(E2:E4) |
| E11 | =SQRT(E10) |
| E12 | =-E5/E10 |

A2:A5 valores `Valor x`, `Intercepto a0`, `Pendiente a1`, `Covarianza a0,a1`; C5 texto gris `No aplica`. F2:F5 y F8/F10: `(nmol/mol)²`; F7/F9/F11: `nmol/mol`; F12: `1`. A7:A12: `y`, `Varianza combinada`, `u_c`, `Varianza sin covarianza`, `u sin covarianza (diagnóstico)`, `Reducción relativa de varianza`. Fila 6 vacía.

G2:G5 valores 0.162716, 0.078400, 0.211600, -0.069400; H2:H5 todos 0.0000005. G7=100.120, H7=0.0005; G8=0.383316, H8=0.0000005; G9=0.619125, H9=0.0000005. Controles I2:I5/I8:I9 siguen `=IF(ABS(E2-G2)<=H2,"OK","REVISAR")` con fila correspondiente. I7: `=IF(ABS(B7-G7)<=H7,"OK","REVISAR")`. G10:I12 vacías, porque SOL no publica esas cifras diagnósticas. E12 estilo 6; demás fórmulas estilo 3.

J2=`SOL §3; presupuesto BIPM resumido`. J3/J4=`SOL §3; regresión KRISS`. J5=`Término cruzado firmado; no elevar covarianza al cuadrado ni tomar ABS`. J7:J9=`SOL §3; cálculo sin redondeo intermedio`. J10:J12=`Diagnóstico derivado; no reemplaza el presupuesto publicado`. Los porcentajes de reducción son fracciones, no multiplicar por 100.

## 5. Hoja M7_Reporte — A1:G14

Columnas y anchos iguales a M7_Modelo. Rango A1:G14. Datos:

| Fila | A | B | C | D | E |
|---:|---|---|---|---:|---:|
| 2 | y sin redondear | =M7_Presupuesto!B7 | nmol/mol | 100.120 | 0.0005 |
| 3 | u_c sin redondear | =M7_Presupuesto!E9 | nmol/mol | 0.619125 | 0.0000005 |
| 4 | k convencional | 2 | 1 | 2 | 0 |
| 5 | U sin redondear | =B3*B4 | nmol/mol | 1.23825 | 0.000005 |
| 6 | Cifras significativas U | 2 | 1 | — | — |
| 7 | Decimales de reporte | =B6-1-INT(LOG10(ABS(B5))) | decimales | — | — |
| 8 | U reportada | =ROUND(B5,B7) | nmol/mol | 1.2 | 0.000000001 |
| 9 | y reportada | =ROUND(B2,B7) | nmol/mol | 100.1 | 0.000000001 |
| 10 | u_c para declaración | =ROUND(B3,3) | nmol/mol | 0.619 | 0.000000001 |
| 11 | Cobertura orientativa | 0.95 | 1 | — | — |

B4/B6 estilo 7; B11 estilo 12; B8:B9 estilo 8; otras fórmulas numéricas estilo 3. F2:F5 y F8:F10: patrón `=IF(ABS(B2-D2)<=E2,"OK","REVISAR")`, sustitución por fila. F6/F7/F11 vacías; D/E de esas filas vacías. G4=`Convención del ejercicio; no factor publicado por KRISS/BIPM`. G7=`Regla de dos cifras significativas; requiere U>0 y escenario base`. G11=`Aproximadamente 95 %; no probabilidad exacta demostrada`.

A12=`Resultado`; B12 fórmula textual estilo 9: `="("&TEXT(B9,"0.0")&" ± "&TEXT(B8,"0.0")&") nmol/mol"`. C12:F12 vacías. G12=`SOL §4: (100.1 ± 1.2) nmol/mol; el separador decimal visual puede depender de configuración regional`.

A13=`Declaración y alcance`; B13 texto gris: `O₃ en aire seco atribuido a KRISS-SRP5 frente a BIPM-SRP27, antes del transporte, a x=100 nmol/mol. Modelo y=a0+a1*x. Parámetros y covarianza KRISS §14.1, ec. 9–10, p. 9; u(x) BIPM.QM-K1 v2.1, App. 1, ec. 14, p. 23. Consultar B2:B12 para cifras, u_c, k y U. No representa incertidumbre de estación ni línea de muestreo.` G13=`SOL §§1,4,6`.

A14=`Welch–Satterthwaite`; B14 texto gris: `Opcional, no calculado: faltan grados de libertad sustentados. k=2 no resulta de un cálculo de ν_eff en este libro.` G14=`SOL §5; JCGM 100:2008, G.4`. No inventar entradas ν, ni resultados t o ν_eff. Altura filas 13–14 de 120; B ancho puede ampliarse a 55 en esta hoja para las declaraciones, sin combinar celdas.

Cachés esperadas: B3=0.6191252904010948; B5=1.2382505808021895; B7=1; B8=1.2; B9=100.1; B10=0.619; B12=`(100.1 ± 1.2) nmol/mol`.

## 6. Hoja Datos_E02 — A1:L30

A1:I1 conservan EXACTAMENTE los nueve nombres de cabecera del CSV y su orden: timestamp, ciclo, punto, nivel_nominal, lectura_ref, lectura_uut, T_celda_K, P_celda_kPa, flujo_L_min. J1=`X corregida (nmol/mol)`; K1=`UUT-X (nmol/mol)`; L1=`Fuente`.

El generador lee el CSV con `csv.DictReader`, conserva orden y exige 24 filas; no reconstruye datos desde este documento. Filas 2:25 son las 24 filas del archivo, sin ordenar ni filtrar: A/C cadenas estilo 11, B/D enteros estilo 7 y E:I números estilo 2. L2:L25 son textos grises `datasets/dataset_verificacion_multipunto.csv, registro n` con n=1…24. Fechas ISO se conservan como cadenas, no seriales Excel.

A27=`Certificado simulado`; A28=`Pendiente m`; B28 valor 1.003; A29=`Intercepto b (nmol/mol)`; B29 valor -0.4; A30=`Nota de unidades y alcance`; B30 texto gris: `CSV en ppb para fracción molar: numéricamente equivalente a nmol/mol. Dataset sintético E02/M5, distinto de la comparación KRISS/BIPM. No usar su certificado ni sus lecturas en el presupuesto de M7.` L28:L29=`dataset_metadata.md, certificado simulado`. B28:B29 estilo 2.

Para cada r=2…25: J[r] fórmula `=(E[r]-$B$29)/$B$28`; K[r] fórmula `=F[r]-J[r]`, reemplazando [r] literalmente por la fila; ejemplo J6 `=(E6-$B$29)/$B$28`, K6 `=F6-J6`. Todas J/K estilo 3. No se incluyen controles SOL por fila: el SOL solo publica tres diferencias, controladas en M7_Seguimiento. Anchos A:L: 25, 10, 16, 18, 18, 18, 17, 18, 18, 23, 23, 65. Fila 26 vacía.

Validaciones obligatorias del generador (fallar, no omitir datos): cabecera exacta, 24 registros, tres ciclos 1–3 de ocho filas cada uno, secuencia cero_pre/nivel×6/cero_post por ciclo, exactamente un punto nivel nominal 100 por ciclo, valores numéricos finitos y m distinto de cero. Las filas del libro para nominal 100 deben ser 6, 14 y 22; comprobar esta correspondencia antes de escribir las referencias siguientes.

## 7. Hoja M7_Seguimiento — A1:I14

A1:I1: `Control / ciclo`, `X corregida`, `UUT`, `Diferencia UUT-X`, `Valor SOL`, `Tolerancia absoluta`, `Control`, `Evidencia / fuente`, `Interpretación / acción`. Anchos: 28, 21, 18, 24, 18, 20, 14, 70, 85.

Filas 2–4 corresponden a ciclos 1–3, con A2:A4 textos `E02 ciclo 1`, `E02 ciclo 2`, `E02 ciclo 3`. Fórmulas:

| Fila | B | C | D | E valor SOL | F |
|---:|---|---|---|---:|---:|
| 2 | =Datos_E02!J6 | =Datos_E02!F6 | =C2-B2 | -0.2103 | 0.00005 |
| 3 | =Datos_E02!J14 | =Datos_E02!F14 | =C3-B3 | -0.5693 | 0.00005 |
| 4 | =Datos_E02!J22 | =Datos_E02!F22 | =C4-B4 | 0.6290 | 0.00005 |

G2 `=IF(ABS(D2-E2)<=F2,"OK","REVISAR")`, G3/G4 igual con fila respectiva. H2:H4=`SOL §6, E02/dataset sintético; referencia de cuatro decimales BRIEF`. I2:I4=`Nominal 100; no es validación externa independiente del dataset`.

A6=`Cambio ciclo 2−1`; D6 `=D3-D2`. A7=`Cambio ciclo 3−2`; D7 `=D4-D3`. A8=`Lectura de tendencia`; D8 fórmula textual: `=IF(OR(AND(D6>0,D7>0),AND(D6<0,D7<0)),"Monótona: investigar","No monótona en estos tres puntos")`. I8=`SOL §6: revisar también residuos y todos los niveles; no extrapolar a un año ni inventar una falla`. E6:G8 vacías (no cifras SOL publicadas). Cachés D2=-0.21032901296113948, D3=-0.5692522432701992, D4=0.6290428713858347; D8=`No monótona en estos tres puntos`. No añadir un criterio de aprobación QC no publicado para estos puntos.

Filas 9–14: A identifica tema, H da fuente y I contiene texto de evidencia; B:G vacías. Todo texto gris excepto etiqueta A. No son controles automáticos.

| Fila | A | H | I (texto obligatorio) |
|---:|---|---|---|
| 9 | E08 ilustrativo | SOL §6, ficha de seguimiento | Ceros 0.20/0.75/1.65 crecientes; span corregido 150.20/149.85/148.90 decreciente. Ejemplo ilustrativo, no CSV. Investigar incluso dentro de límites; evitar doble conteo si s_PI ya cubre deriva. |
| 10 | QC O₃ | SOL §6; tarjeta EPA 2017 | Cada 14 días; magnitud de diferencia <7.1 % o <1.5 ppb, el límite mayor. Solicitar error, trazabilidad, cero/span, alarmas, mantenimiento. Investigar t₀–t₂; distinguir analizador y sistema de comprobación. |
| 11 | QC NO₂/NOx/NO | SOL §6; tarjeta EPA 2017 | Cada 14 días; magnitud de diferencia <15.1 % o <1.5 ppb, el límite mayor. Control omitido: documentar no conformidad y evaluar vencimiento–t₂, ampliando a t₀ si hay indicios; no demuestra por sí solo falla instrumental. |
| 12 | Eficiencia NO₂ | SOL §6; tarjeta EPA 2017 | Durante multipunto, span y auditoría; cada 14 días. Distinguir >96 % citado y banda recomendada 96–104.1 %. Superar 104.1 % no implica deterioro automático; investigar ensayo/sesgo y canales dependientes de conversión. |
| 13 | Validación y registro | SOL §6; ISO/IEC 17025 §§7.6–7.7 | Validación externa: comparación independiente postransporte, QC histórico representativo, otra SRP o segundo nivel. Registrar procedimiento/versión, equipo, fecha, responsable, originales, tendencia, acción y periodo. Datos ya usados en componentes no son validación independiente. |
| 14 | Transferencia a NOx | SOL §6 | Modelo c_NO2=(c_NOx-c_NO)/eta_c. Reconocer correlación de canales e incertidumbre de eficiencia; evitar doble corrección de software. Validar con GPT independiente o método selectivo. Sin datos para cálculo numérico aquí. |

Las filas EPA son transcripción orientativa, NO motor automático de invalidación. t₀=último control satisfactorio pertinente, t₁=hallazgo, t₂=restablecimiento. Ventana de investigación no es ventana universal de invalidación; conservar/rechazar requiere evidencia documentada. La guía estadounidense de 2017 no verifica vigencia actual del CFR ni obligación local. Ningún límite QC equivale a u_c o U. Incluir estas cautelas en README y Auditoria.

## 8. Hoja M7_Rubrica — A1:D10

A1:D1: `Criterio`, `Puntaje máximo`, `Fuente`, `Nota`; anchos 85, 20, 35, 75. A2:A8 transcriben en orden los siete criterios SOL §7: (1) mensurando/unidad/nivel/alcance/modelo; (2) u(x) sin doble conteo; (3) propagación y covarianza con signo; (4) u_c, k, U y redondeo; (5) reporte GUM §7/QUAM cap. 9; (6) validación externa; (7) transferencia NOx. B2:B8 valores 1.5,1.5,2,1.5,1.5,1,1 (estilo 2), C2:C8=`SOL §7`. A9=`Total máximo`; B9 `=SUM(B2:B8)`; C9 valor 10 estilo 10; D9 `=IF(ABS(B9-C9)<=0,"OK","REVISAR")` estilo 4. A10=`Alcance`; D10 texto gris `No evalúa respuestas automáticamente. Tarjeta EPA y ficha formativas, sin añadir puntaje ni sustituir presupuesto.` Sin campo de nota obtenida inventada.

## 9. Hoja Auditoria — A1:F19

Columnas A:F: `ID`, `Ámbito / fuente`, `Riesgo / hallazgo`, `Tratamiento / límite`, `Estado / cálculo`, `Referencia / evidencia`. Anchos 18, 40, 85, 85, 24, 85. Filas 2–15 son evidencia textual estilo 5; E contiene texto fijo, no falso OK numérico. Se incluyen TODOS los riesgos del BRIEF, identificando los ajenos a M7 en vez de atribuirlos a su cálculo.

| Fila | ID | B | C | D | E | F |
|---:|---|---|---|---|---|---|
| 2 | B-M6-D6 | BRIEF, M6 §3 | NO₂ formado 0.18/0.43/0.62 subestimado 70–100× según metadata D6 | Advertencia transversal; no modificar SOL ni importar esos datos al presupuesto M7 | NO APLICA AL CÁLCULO M7 | BRIEF líneas 28–30; datasets/dataset_nox_metadata.md, D6 (citado por BRIEF) |
| 3 | B-M6-D4 | BRIEF, M6 §2 | Dataset GPT con NO residual ≈6 % | No usarlo como validación independiente de M7 | NO APLICA AL CÁLCULO M7 | BRIEF línea 30 |
| 4 | B-M6-F | BRIEF, M6 §5 | Filas del Anexo F no suman 30.4 | Conservar advertencia; no reproducir suma como dato M7 | NO APLICA AL CÁLCULO M7 | BRIEF línea 31 |
| 5 | B-TB-DER | BRIEF, TipoB | Deriva APNA 1 % FS semana/mes frente a ±1 % FS/día y ±2 % FS/semana en §5 | No escoger una periodicidad sin evidencia | NO APLICA AL CÁLCULO M7 | BRIEF línea 32 |
| 6 | B-M5-N | BRIEF, M5 §7 | 24 observaciones frente a siete medias | E02 incrusta 24 filas; solo tres puntos a nominal 100 en chequeo, no regresión nueva | CONTEXTO E02 | BRIEF línea 33; CSV; metadata |
| 7 | M7-COV | SOL §§1,3 | Quitar signo o tratar cov como u independiente | Usar E5 firmado y comprobar matriz de covarianza | DOCUMENTADO | M7_Presupuesto!E5 |
| 8 | M7-DOBLE | SOL §§2,8 | Duplicar L/P/T/D o sigma común al usar u(x) resumida | No desagregar ni volver a sumar; sigma común excluida solo en esta comparación | DOCUMENTADO | M7_Modelo!B12 |
| 9 | M7-K | SOL §§4–5 | Presentar k=2 como publicado o calculado con grados inventados | Convención aproximada 95 %; Welch–Satterthwaite no calculado | SUPUESTO EXPLÍCITO | M7_Reporte!B4, B14 |
| 10 | M7-RED | SOL §§3–4 | Redondear contribuciones o publicar 100.12 ±1.24 como resultado final de consigna | Mantener precisión interna y reportar 100.1 ±1.2 | DOCUMENTADO | M7_Reporte!B8:B12 |
| 11 | E02-D7 | dataset_metadata.md D7 | CSV en ppb | Equivalencia numérica con nmol/mol para fracción molar; no confundir con masa/volumen | DOCUMENTADO | Datos_E02!B30 |
| 12 | E02-D8 | dataset_metadata.md D8; SOL §6 | Dataset sintético conforme no garantiza ejercicio de rechazo | No inventar falla ni deriva anual; tres puntos no prueban estabilidad general | LIMITACIÓN | M7_Seguimiento!D2:D8 |
| 13 | M7-VAL | SOL §6 | Confundir reproducción SOL con validación externa | Requiere datos independientes, condiciones pertinentes; no extrapolar a estación | PENDIENTE EVIDENCIA EXTERNA | README; M7_Seguimiento!I13 |
| 14 | EPA-2017 | SOL §6 | Automatizar invalidación, actualizar CFR por inferencia o confundir QC con U | Guía orientativa 2017, sin vigencia actual/local verificada; ventanas requieren decisión documentada, no aceptación por defecto | LIMITACIÓN | Tarjeta EPA: pp. físicas 2–5 y 11 citadas en SOL |
| 15 | M7-NOX | SOL §6 | Doble corrección eta y omisión de correlación NO/NOx | Transferencia conceptual; sin presupuesto NOx numérico inventado | DOCUMENTADO | M7_Seguimiento!I14 |

Controles técnicos siguientes NO tienen Valor SOL; F especifica condición matemática, no referencia publicada. E16:E19 estilo 4 y resto texto gris:

- A16=`CTRL-COV`; B16=`Consistencia covarianza`; C16=`|cov| ≤ u(a0)u(a1)`; D16=`Necesario para matriz semidefinida positiva`; E16 `=IF(ABS(M7_Modelo!B7)<=M7_Modelo!B4*M7_Modelo!B6,"OK","REVISAR")`; F16=`Límite derivado, no valor SOL`.
- A17=`CTRL-VAR`; B17=`Varianza no negativa`; C17=`Suma firmada`; D17=`No corregir una varianza negativa con ABS`; E17 `=IF(M7_Presupuesto!E8>=0,"OK","REVISAR")`; F17=`Umbral matemático 0`.
- A18=`CTRL-RED`; B18=`Redondeo habilitado`; C18=`U positiva, dos cifras significativas`; D18=`La fórmula de decimales supone U>0`; E18 `=IF(AND(M7_Reporte!B5>0,M7_Reporte!B6=2),"OK","REVISAR")`; F18=`Condición de aplicación, no valor SOL`.
- A19=`CTRL-CSV`; B19=`Registros incrustados`; C19=`24 registros con ciclo`; D19=`Complementa validación estricta del generador`; E19 `=IF(COUNT(Datos_E02!B2:B25)=24,"OK","REVISAR")`; F19=`24, dataset_metadata.md; no cifra de SOL`.

## 10. Hoja README — A1:C15

A1:C1: `Tema`, `Instrucción / declaración`, `Fuente`. Anchos 30, 115, 75. A etiquetas estilo 0, B/C evidencia estilo 5; ninguna fórmula ni control, para no simular una validación inexistente. Contenido exacto o transcripción fiel sin alterar alcance:

| Fila | A | B | C |
|---:|---|---|---|
| 2 | Propósito | Reproducir SOL M7: comparación previa al transporte KRISS-SRP5/BIPM-SRP27 a 100 nmol/mol. Material didáctico, no certificado ni validación de equipo real. | SOL §§1,6 |
| 3 | Recorrido | M7_Modelo → M7_Presupuesto → M7_Reporte. Datos_E02/M7_Seguimiento son un caso sintético separado. M7_Rubrica es orientación; Auditoria reúne límites. | Este diseño |
| 4 | Colores | Amarillo entrada; azul fórmula; verde control; gris evidencia, Valor SOL y tolerancia. REVISAR se resalta, sin ocultar texto. | BRIEF; paleta M3 |
| 5 | Edición | Cambiar solo entradas amarillas con evidencia. Referencias SOL grises permanecen fijas: si se explora otro escenario, REVISAR puede ser esperado y no prueba error del nuevo escenario. | BRIEF |
| 6 | Fórmulas y caché | Fórmulas reales con caché para lectura inicial y recálculo automático al abrir. Vista previa sin motor Excel puede mostrar caché antigua tras editar. | Contrato de implementación |
| 7 | Referencias y tolerancias | Controles comparan resultados contra números publicados independientes. Tolerancia absoluta según último decimal de SOL; no es incertidumbre ni criterio QC. Los diagnósticos sin referencia no llevan control SOL. | SOL §§2–4,6; BRIEF |
| 8 | Unidades | nmol/mol, (nmol/mol)² y coeficientes adimensionales según magnitud. En E02, ppb de fracción molar equivale numéricamente a nmol/mol. | SOL §1; dataset_metadata.md D7 |
| 9 | Datos incrustados | CSV completo de 24 filas en orden original; certificado simulado m=1.003 y b=-0.4 solo para E02. No participa en la estimación KRISS/BIPM. | datasets/dataset_verificacion_multipunto.csv; dataset_metadata.md |
| 10 | Reporte | Consultar M7_Reporte: y, u_c, k=2 convencional, U y resultado redondeado. Cobertura aproximada 95 %, no exacta; Welch–Satterthwaite no calculado por falta de grados sustentados. | SOL §§4–5 |
| 11 | Validación externa | Requiere evidencia independiente; reproducir cifras del SOL no valida completitud del presupuesto ni incertidumbre de estación, línea o niveles distintos. | SOL §6 |
| 12 | Tarjeta EPA | Guía estadounidense de 2017 citada por SOL, no vigencia actual del CFR ni obligación local verificada. t₀ último control satisfactorio, t₁ hallazgo, t₂ restablecimiento. Ventana de investigación no equivale a invalidación universal; decidir con evidencia. QC no es u_c ni U. | SOL §6 |
| 13 | Riesgos | Leer Auditoria: incluye riesgos M6/TipoB/M5 del BRIEF como transversales, no como datos de M7. No se corrige ni reescribe el SOL. | _orquestacion/BRIEF.md |
| 14 | Fuentes primarias citadas | KRISS §14.1 ec. 9–10 p. 9; BIPM.QM-K1 v2.1 App. 1 ec. 14 p. 23; JCGM 100:2008 G.4 opcional. Referencias citadas a través del solucionario, no una nueva revisión documental. | modulos/soluciones/SOL_M7.md |
| 15 | Reproducción | Generador previsto solo biblioteca estándar Python, zipfile y SpreadsheetML; leer CSV al generar, incrustar valores y recalcular cachés con precisión completa. Sin macros, vínculos externos o datos operativos reales. | BRIEF |

## 11. Pruebas de aceptación para implementación

1. Ocho hojas en el orden fijado; rangos, anchos, congelación y cuadrícula según contrato. Ninguna entrada numérica como `=100` o `=2`.
2. Todos los controles SOL y técnicos inicialmente OK. Referencias y tolerancias deben existir como valores, no como fórmulas circulares. No hay control de conformidad de instrumento ni calificación automática.
3. Cachés a precisión completa esperadas: u(x)=0.4045540754954769; término x=0.16271612521424003; varianza=0.38331612521423997; u_c=0.6191252904010948; U=1.2382505808021895. Comparación con SOL a tolerancias definidas, sin sustituir el cálculo por sus cifras redondeadas. BRIEF U=1.238 y SOL U=1.23825 son consistentes a diferente presentación; referencia principal del control es la cifra más detallada del SOL.
4. Suma firmada incluye -0.069400 exactamente como término, no raíz ni cuadrado; escenario diagnóstico sin covarianza no reemplaza el resultado obligatorio.
5. Todos los porcentajes se almacenan como fracciones (B11 de Reporte=0.95; E12 de Presupuesto no multiplica por 100). Se respeta el redondeo final 100.1 ±1.2 y se conserva u_c=0.619.
6. Dataset de 24 registros leído del archivo, sin hardcodearlo en el generador; E02 nominal 100 en filas 6/14/22 comprobadas contra claves. Diferencias y sus tres controles reproducen BRIEF y SOL; no hay afirmación de deriva monótona.
7. Comprobar integridad ZIP/XML, ausencia de enlaces externos y presencia de `<f>` y `<v>` en cada fórmula. Recálculo en Excel/LibreOffice, si está disponible, debe mantener valores y controles; si no se ejecuta, registrar honestamente que se verificaron XML/cachés pero no un motor de hoja de cálculo.
8. Prueba conceptual de independencia: modificar una entrada de escenario sin modificar su referencia debe poder generar REVISAR. Restaurar el caso base en el archivo entregable. No sobrescribir fuentes ni otros entregables para hacer coincidir cifras.
