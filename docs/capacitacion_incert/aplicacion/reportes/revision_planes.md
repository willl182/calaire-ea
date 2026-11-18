# Revisión técnica de los planes de incertidumbre (O3, NO2, SO2, CO)

**Alcance.** Se revisaron los cuatro borradores frente a los libros Excel del cliente (fuente de verdad, leídos en XML: fórmula `<f>` y valor `<v>`), el checklist del curso y los módulos de cursov2. Los cálculos de verificación están en el directorio de trabajo de la revisión (`opus_chk/`: `an.py`, `an_no2.py`, `an_no2b.py`, `budget.py`). Los Excel no se modificaron.

**Versiones finales:** `plan_incertidumbre_O3.md`, `plan_incertidumbre_NO2.md`, `plan_incertidumbre_SO2.md` y `plan_incertidumbre_CO.md`.

## Cambios transversales

- **Un mismo método de presupuesto en los cuatro planes.** Los borradores usaban niveles distintos (100, 200, 400 y 40) y solo una curva (un día). Ahora todos se calculan a nivel de **span**, para una **lectura individual**, con las **tres curvas** de H1:
  - u² = s_r² + s_d² + u²(b̂) + u_q², con u²(b̂) = u_ref² + s_m²/3.
  - s_d sale de un ANOVA de un factor; k = t₀,₉₇₅(ν_eff), con el ν truncado.
  - Regla de sesgo: corregir o ajustar si |b̂| > 2·u(b̂).

  Motivo: en los cuatro libros, la variación entre días es la fuente que el formato omite. En O3, NO2 y SO2 es la mayor o la segunda mayor.
- **u_ref construida con la cadena real de cada gas.** Fotómetro en O3; cilindro + dilución en SO2 y CO; cilindro + dilución a través del canal NO en NO2. Los porcentajes del formato ya no se suman como filas independientes. Sensibilidad de los caudales: c = 1 − C/C_cil.
- **Resolución:** q/√12 en lugar de q/√6. Unidades: nmol/mol (µmol/mol en CO), citando la unidad del libro en cada celda.
- **Pendientes no cuantificados** (deriva, línea, interferentes, promediación): se listan como "no nulos" y bloquean la etapa de campo.
- **Normas:** sin cláusulas ni valores de criterio; todo marcado "verificar en la norma".
- **Datos sensibles:** nombres de analistas sustituidos por Analista 1/2 y el laboratorio sin nombre ni dirección. Se conservan modelos y series de equipos.
- **Tamaño:** de 40–43 KB por borrador a 13–18 KB. Se eliminaron repeticiones, advertencias redundantes y las secciones de anonimización extensas.

## O3 (borrador → final)

| Problema del borrador | Corrección y evidencia |
|---|---|
| Declaraba no haber leído el XLSX; las celdas venían del informe | Celdas verificadas en el XML |
| Trataba `H5!T13` = 0,62 como U con k = 2 | `T13` coincide con `J79` = `F79/(2*E79)*100` = 0,618 %, que ya es estándar. `T101 = R101/200` lo divide dos veces |
| u_ref = 0,31 nmol/mol (0,62 % / 2 a 100) | u_ref se toma del polinomio del certificado (`H5!F79`): U(400,76) = 2,529 → u = 1,265 nmol/mol. A 100 sería 1,075/2 = 0,54 |
| Sumaba los caudales de gas y aire (`T98:T99`) al fotómetro como fuentes independientes | En O3 el valor lo asigna el fotómetro. Se excluyen (SUPUESTO S2, confirmar con el diagrama del 6103) |
| Presupuesto de un solo día a 100 (s = 1,3795, `H1!G52`, inflada por las lecturas `G48:G50`) | Span, tres curvas: s_r = 0,444, s_d = 1,153 (errores diarios −1,145, +0,247, +1,173) |
| Pedía revisar si `H1!G51:G52` habían perdido sus fórmulas | Son fórmulas compartidas (`F51` `t="shared" ref=F51:M51`). Ítem eliminado |
| No detectaba la conclusión t errónea de QC | `H4!P99:P100` comparan p con t crítico: t = −6,10 y p = 9,1·10⁻⁶ son significativos, pero el libro dice "nula". `I100` compara con `I90`, que está vacía |
| No detectaba la fecha del informe | `H6!B10` = 44981 = 24/02/2023, anterior a los ensayos del 21–23/02/2024 (`H1!U34`, `U71`, `U108`) |
| Resultado del borrador: u_c = 0,635; U = 1,28 (100 nmol/mol, subtotal) | **Final:** 400,76 nmol/mol; u_c = 1,89; ν_eff = 13; k = 2,18; **U = 4,1 nmol/mol (1,03 %)** |

## NO2

| Problema del borrador | Corrección y evidencia |
|---|---|
| Presupuesto a 200 con un solo bloque GPT, sin comparar la indicación con la referencia: medía la dispersión de NO2 indicado, no su error | Se usa E = NO2_ind (`AK`) − NO2_OUT,corr por lectura, en los tres bloques (`AG82:AM91`, `AG190:AM199`, `AG298:AM307`). Errores diarios a 400: +0,03, −5,35 y −8,47 |
| Ignoraba que NO2_OUT usa lecturas brutas del canal NO | `H1!L82 = Q40` (respuesta NO). Pendiente NO del día 1 = 1,00924 (`AD43`). Se corrige con ΔNO/b_NO |
| ν_eff = 3,7·10⁵; U = 2,4 nmol/mol | **Final:** 402,08 nmol/mol; u_c = 5,54; ν_eff = 5,0; k = 2,78; **U = 15,4 nmol/mol (3,8 %)**. Sesgo significativo a 200 (−3,67; razón 2,8) |
| No cuantificaba la covarianza NO/NOx | Día 1 a 400: r = 0,64; s(NO2) = 0,289 frente a 0,475 si fueran independientes (`AI82:AJ91`) |
| No señalaba los datos duplicados | `H3!L37:L46 = H4!I37:I46` y `H3!P = H4!K` |
| No señalaba la lógica de F | `H4!I74`: F = 0,690 < 1 frente al crítico inferior 0,315 → "desiguales" (erróneo; p = 0,29) |
| Otros hallazgos nuevos | `H1!Y100 = I92` (debería ser NO2_CONV); serie 9197 del 4010M (`H1!AD21`) igual a la del Environics de O3 y SO2; curva 3 a 18 °C (`X250`) |
| Correcto en el borrador y conservado | Doble división `J99` → `T15` → `T118`; `AE63 = V71` (verificado: pendiente almacenada 0,99935, corregida 1,01745); Tipo A del canal NO (`H5!F37 = H1!P50`) |

## SO2

| Problema del borrador | Corrección y evidencia |
|---|---|
| Presupuesto solo con la curva 1 a 400 (E = −0,49): U = 6,9 nmol/mol | Las curvas 2 y 3 dan E = +17,77 y +4,65 (`H1!L80:M89`, `L117:M126`); s_d = 9,34. **Final:** 399,98 nmol/mol; u_c = 11,9; ν_eff = 4,7; k = 2,78; **U = 33 nmol/mol (8,3 %)** |
| No detectaba que H3 y H4 son copias de H1 | `H3!L38:L47 = H1!M43:M52`; `H4!I38:I47 = H1!M80:M89`; `H4!P38:P47 = H1!M117:M126` |
| Cronología no revisada | Curvas del 05/04, 06/02 y 07/02/2024 (`U36`, `U73`, `U110`); H4 del 09/04/2024 |
| Enfoque en la aritmética | Se reorienta: el primer paso es diagnosticar el analizador (sesgo de +4,4 % y s de hasta 7,7 nmol/mol con R² "cumple") |
| Correcto y conservado | `H1!H55`/`H56` constantes (valores correctos: 2,415 % y 0,756 %); `H5!T17` = 0,92 % sin origen; decisión t de span invertida (t = 8,53, `H4!I100:I101`) |

## CO

| Problema del borrador | Corrección y evidencia |
|---|---|
| Presupuesto del error medio de la curva 1 (u_c = 0,226; U = 0,45) | Lectura individual con tres curvas: **40,00 µmol/mol; u_c = 0,244; ν_eff ≈ 1200; k = 2; U = 0,49 µmol/mol (1,22 %)**. Los valores son próximos; la referencia domina con el 85 % |
| No detectaba que el redondeo del informe no coincide con el cálculo | `H5!T104` = 0,011069 → 0,0111 (2,21 %), pero `H6!A59` dice 0,0112 (2,24 %) |
| No valoraba el cero | Cero de las curvas: 0,480, 0,628 y 0,553 (`H1!E53`, `E90`, `E127`), por encima del criterio propio de ±0,41 (`H3!G51`). Impide extrapolar a 5 µmol/mol |
| No cuestionaba el valor del cilindro | "2026" µmol/mol (`H5!T13`, `H1!N23`) coincide con el año de los ensayos; el código 072722CA-1 sugiere un certificado de 2022 |
| Unidades de H2 | Span: rótulo "(0,4 ppm)" y lecturas de 0,040 para un span de 40 µmol/mol (`H2!N33:N58`) |
| Correcto y conservado | `H1!T15` en ppb frente a `H5!I18` en ppm; `M52` = 40,30; comparación de p con t crítico en `H4!I102`/`P102` |

## Brechas comunes a los cuatro gases (para el cliente)

1. **Combinación lineal en H5** (`T102`/`T123`/`T104`): el U% del informe es la suma de incertidumbres estándar ×2. Con RSS de las mismas filas: O3 1,27 %, NO2 1,66 %, SO2 2,41 % y CO 1,18 % (frente a 2,44 / 3,52 / 4,88 / 2,24 %). Ninguna de las dos cifras es el resultado final.
2. **Tipo A mal planteado:** combina incertidumbres relativas de cuatro niveles (100–400 o 10–40) de **una sola curva** y omite la variación entre días.
3. **Conversión U → u y doble conteo:** factor /200 universal sin k documentados; fotómetro dividido dos veces (O3, NO2); fuentes que no pertenecen a la cadena del gas (caudales en O3, fotómetro en NO2); constantes sin origen (0,92 % en SO2).
4. **Resolución con q/√6** y normalización a un nivel fijo; corresponde q/√12.
5. **k = 2 fijo** sin ν_eff. Con los datos reales, ν_eff vale 5 (NO2, SO2) y 13 (O3), así que k = 2,2–2,8.
6. **Pruebas F/t de H4 con fórmulas desalineadas.** Comparan valores p con t críticos y, cuando F < 1, lo comparan con el crítico inferior. Han producido al menos dos conclusiones falsas de "sin diferencia": QC de O3 y span de SO2.
7. **La "precisión intermedia" no existe como tal:** mismo día (los cuatro), mismo analista (O3) o datos copiados de otras hojas (NO2, SO2). `H6!B49` afirma reproducibilidad entre analistas, días y condiciones sin evidencia.
8. **R² ≥ 0,995 como único criterio de linealidad:** el SO2 lo cumple con errores del 4–9 %. Faltan residuos y error por nivel.
9. **Trazabilidad sin certificados:** U, k, vigencia y alcance del cilindro, los MFC y el fotómetro no están en el libro. Los códigos de los certificados sugieren emisión en 2022.
10. **Unidades y cero:** H2 en ppm sin conversión; porcentajes de cero con #DIV/0!; rótulos ppb/ppm cruzados (CO).
11. **Temperatura:** varias curvas a 18–19 °C frente al rango declarado "20–30 °C". Hay que aclarar a qué temperatura aplica.
12. **Sin regla de decisión:** las bandas de aceptación (±7,1 % en O3, ±10,1 % en el resto) no se relacionan con U. En NO2, además, el texto (±15,1 %) contradice la fórmula (±10,1 %).
13. **Alcance:** el informe aplica U a "medición directa en campo" (`H6!B14`), pero los datos son de banco. Deriva, línea, interferentes y promediación horaria no están evaluados.

## Lo que no se pudo verificar

- Los certificados (cilindros, MFC, fotómetro): ni U, ni k, ni vigencia. Tampoco si el polinomio de `H5!F79` está en nmol/mol con k = 2.
- La arquitectura del Environics 6103 y del Sabio 4010M, y si el firmware del APNA-370 aplica η.
- Las especificaciones de los manuales de APSA-370 y APMA-370 (el curso solo cubre APOA/APNA).
- Los textos de EN 14625/14211/14212/14626 y 40 CFR 50/53/58: criterios y cláusulas quedan "verificar en la norma".
- La independencia temporal de las lecturas: las horas no están registradas en H1.
- El recálculo en Excel: se usaron los valores almacenados en el XML, comprobando la coherencia entre fórmulas y valores en las celdas clave.

## Revisión v2 (memoria de cálculo y curva)

Recálculo independiente desde los libros de Excel (lectura XML con `python -I`, `zipfile` y `xml.etree`; los libros no se modificaron): s_r, ANOVA (s_E, s_m, s_d), b̂, u_ref, u_q, u(b̂), Welch–Satterthwaite, k = t₀,₉₇₅(⌊ν_eff⌋), U; OLS de los 150 pares (a, b, s_res, u(a), u(b), r), u_c[y(t₀)] por las dos formas, residuos por nivel, r_max y u_l; validación del método con el dataset del curso (u_c[y(120)] = 0,119879; u_l = 0,163427 nmol/mol, que reproducen SOL_M5 §7). **Todos los números de §5/§5bis de O3, SO2 y CO coinciden con el recálculo** al último dígito publicado. Las correcciones son de coherencia, redondeo, estructura y redacción.

Reglas comunes verificadas en los tres planes: k de A = t₀,₉₇₅(⌊ν_eff⌋) con ν_eff sin redondear; en B, si domina u_l (ν = ∞), k = z₀,₉₇₅ = 1,959964; s_E solo sirve para el descuento ANOVA y no se suma a s_r; s_d² + s_m²/3 se declara como predicción de día nuevo; en B entra max(u_c[y(t₀)]; u_l) sin s_r, s_d ni u(b̂); se adopta A (lectura individual) y B queda como sensibilidad de la recta media.

### O3

| Error encontrado | Corrección y evidencia |
|---|---|
| Ninguno numérico | Recalculado: s_r = 0,443561; s_m = 1,166774; s_d = 1,153109; u_ref = U_fot(400,761333)/2 = 1,264515 (polinomio de la fórmula de `H5!F79`); u_c = 1,891878; ν_eff = 12,961102 → 12; k = 2,178813; U = 4,122048 → 4,1 nmol/mol. Curva: a = 0,510701; b = 0,998806617; u(a) = 0,105565; u(b) = 0,000429640; r = −0,817246; u_c[y(400)] = 0,105002 (Δ entre formas 5,6·10⁻¹⁷); r_max = 0,343721 % (100 ppb); u_l = 0,793790; U_B = 2,926266 |
| §1 largo, con la explicación de D3 repetida y sin los valores de curva | Reescrito: añade u_c[y(400)], u_l y el término que entra en B; D3 en una frase |
| §5bis citaba un directorio temporal de scripts (`sol2_O3`) | Eliminado; se declara la regla de redondeo común (u_c a tres cifras, U a dos cifras significativas) |
| §5 «Nota de recálculo» redundante con A.9 | Resumida en una frase |
| §4 con filas de prioridad 3 intercaladas entre filas de prioridad 2 | Reordenado por prioridad |
| §6 paso 7: «≥ 2 analistas × ≥ 5 días … ν ≥ 8» ambiguo y distinto de SO2/CO | Unificado: ≥ 9 ocasiones independientes, ν(s_d) = ocasiones − 1 ≥ 8 |

### SO2

| Error encontrado | Corrección y evidencia |
|---|---|
| Ninguno en el cálculo | Recalculado: s_r = 3,778769; s_E = 3,798278; s_m = 9,418639; s_d = 9,341738; c = 0,980199; u_ref = 3,285963 (0,821531 %); u_c = 11,912808; ν_eff = 4,735883 → 4; k = 2,776445; U = 33,075257. Curva: a = 2,664957; b = 1,021819294; u(a) = 1,185342; u(b) = 0,004833858; r = −0,816725; u_c[y(400)] = 1,183176; r_max = 1,676834 % (300); u_l = 3,872483; U_B = 9,954164. Curva 2 sola: r₂,400 = −6,747; u_l,2 = 5,569. Asignación D6 confirmada en `H5!N15/N16` (aire T15, gas T16); q en `H5!I18` = `H1!T15` (`H1!T14` es el intervalo) |
| U publicado con tres cifras (33,1; U_B 9,95), distinto de O3/CO | Dos cifras significativas: **U = 33 nmol/mol (8,3 %)**, U_B ≈ 10 nmol/mol (2,5 %); u_c = 11,9. Actualizado en §1, §4, §5, §5.1, A.8, A.9 (`ROUND(…,0)`), §6 y §7 |
| §1 y §5 con punto decimal en el texto (el resto del cuerpo usa coma) | Pasado a coma decimal; §5bis conserva el punto declarado para las fórmulas |
| Separador de argumentos `;` en las fórmulas Excel, mientras O3 y CO usan `,` (y el propio SO2 mezclaba ambos) | Unificado a `,` en todas las fórmulas, con nota de localización (`;` en Excel en español) |
| Signo c = +1 en las dos filas de u(b̂) (en O3 es −1) | c = −1 en referencia y s_m/√3, rotuladas «parte de u(b̂)», con la nota de que forman una sola u²(b̂) |
| §5 «Lectura»: «U se acercaría a 1,5–2 %» con el analizador estable | Corregido: ≈ 2 %. La referencia sola ya da U ≈ 1,6 % (2·0,8215 %) |
| §4 con filas duplicadas (`H5!T104`/`H6!A59` dos veces; `H1!U46:U120` dos veces) y prioridades desordenadas | Filas fusionadas y tabla reordenada por prioridad |
| B.2: frase confusa sobre `CORREL`; A.8: detalle de implementación del script | Simplificadas |
| Título «5bis. Memoria de cálculo reproducible» y sin separador | Título y separador iguales a los de O3/CO |

### CO

| Error encontrado | Corrección y evidencia |
|---|---|
| Ninguno en el cálculo | Recalculado: s_r = 0,093781; s_E = 0,095151; s_m = 0,030558; s_d = 0,005333; c = 0,980257; u_ref = 0,224471 (0,561182 %); u_c = 0,243988; ν_eff = 1216,307804 → 1216; k = 1,961917 (D5: t de la tabla, no 2); U = 0,478685 → 0,48 µmol/mol. Curva con cero: a = 0,380735; b = 0,991053283; u(a) = 0,028621; u(b) = 0,001168398; r = −0,816523; u_c[y(40)] = 0,028618; r_max = 1,714972 % (10 ppm); u_l = 0,396056; r_0 = +0,172931 (solo absoluto); U_B = 0,892281. Cilindro 2026 en `H1!N23`, `H5!T13`, `N26`; fechas `H1!U36:U110` = 21–23/09/2026 |
| Numeración de §5bis distinta del resto (5bis.0…5bis.15) y B.6 situado antes de B.1 | Encabezados A.1–A.9 y B.1–B.6 en orden; referencias internas de §4, §6 y §7 actualizadas |
| Tabla de discrepancias dentro de A.9 | Movida a «§5bis C. Registro de discrepancias y pendientes», como en O3/SO2 |
| Separador `---` justo debajo de un párrafo (Markdown lo convertía en encabezado setext) | Separado con línea en blanco |
| §1 «Nota de actualización» repetía la «Nota de cuadre» de §5 | Eliminada de §1 |
| §4 con `H5!T100:T103` en dos filas y prioridades desordenadas; `H5!T18` en prioridad 3 (2 en O3/SO2) | Filas fusionadas (U/(100·k) una sola vez, c = 0,980257); tabla reordenada; T18 en prioridad 2 |
| «Annex A/E.11» | «Anexo A (término E.11)» |
| Signo c = +1 en la fila de referencia de u(b̂) | c = −1, igual que O3/SO2 |
| §6 paso 9: «≥2 analistas × ≥5 días; ν ≥ 8» | Unificado: ≥ 9 ocasiones independientes |
| A.8: detalle de implementación del script | Eliminado |

### NO2

| Error encontrado | Corrección y evidencia |
|---|---|
| Ninguno en el cálculo | Recalculado: AK = AJ − AI en las 30 filas; Xcorr = (AG − AI)/b_NO,día + I con `AD43/AD145/AD253` = 1,009241/1,000778/1,007953 → X̄ = 402,079522; s_r = 0,337095; s_E = 0,848880; s_m = 4,303564; s_d = 4,295183; b̂ = −4,596522; c = 0,992162; u_ref = 2,429749 (`T14` 1 %, `T17` gas 0,42 %, `T16` aire 0,54 %, confirmados en `N16/N17`); u_c = 5,535293; ν_eff = 4,960979 → 4; k = 2,776445; U = 15,368438. A 200: b̂ = −3,670882, R = 2,821 (significativo). Con AL sin corregir: ν_eff = 5,129 → 5, U = 13,85 |
| — (comprobación GPT y covarianza) | η_libro = media(AM)/media(AL) = 0,986875/0,990754/0,988231 (400) y 0,973672/0,986060/0,988538 (200); η_EN (ec. 17) = 0,986828/… Covarianza día 1: r = 0,641864, s(AK) = 0,288685 frente a 0,474497 sin covarianza; identidad s(AK)² = s(AI)² + s(AJ)² − 2cov exacta en los tres días |
| — (comprobación de curvas) | NOx con W71/W174/W282 (`AE63/166/274` apuntan a V): b diaria = 1,017452/0,996897/0,999882; a₁ = 1,472193; R²₁ = 0,999981. Global de 150 pares: NO u_G[400] = 0,318797, r_max = 0,3666 % (200), u_l = 0,846687; NOx u_G = 0,430093, r_max = 0,7186 % (100), u_l = 1,659640. Diferencia GPT: u_G = 0,330582, u_l = 1,915655, u_c,B = 3,094095, U_B = 6,064314. B no suma los canales |
| Citas de EN 14211:2012 | Verificadas en `docs_add/BS EN 14211_2012.pdf`: §8.4.14 ec. (17), tabla 1 (≥ 98 %), tabla 6 y §9.6.3 (< 95 %), §8.4.6/Anexo A (≥ 6 niveles, ≥ 5 repeticiones), E.11. Se retiró la afirmación no verificada «reporta el menor resultado» |
| U con tres cifras (15,4; sensibilidad 13,9) | Dos cifras significativas: **U = 15 nmol/mol (3,8 %)**, 14 en la sensibilidad; ajustado en §1, §5, A.8, A.9 (`ROUND(…,0)`), §6 y §7 |
| Plan inflado (83,5 KB): normativa de η repetida en §2.3, §2.6, A.1a y C; §2.5 duplicaba las fórmulas de B; notas de recálculo duplicadas; §4 con filas solapadas (T119:T122 y T16/T17; dos filas de auxiliares) y desordenadas; §7 y C muy extensos | Recortado a 74,7 KB sin quitar entradas, sustituciones ni resultados: normativa en §2.3 (A.1a la remite), §2.5 compacto, «Nota de recálculo» eliminada, §4 fusionada y ordenada por prioridad, C y §7 condensados |
| §5bis citaba scripts en un directorio temporal | Eliminado |
| §6 paso 8: «≥2 analistas × ≥5 días; ν ≥ 8» | Unificado: ≥ 9 ocasiones independientes |
| «otra persona analista» | «un segundo analista» |

### Pasada final de consistencia entre los cuatro planes

- k de A = t₀,₉₇₅(⌊ν_eff⌋) con ν_eff sin redondear (O3 12,96 → 12; SO2 4,74 → 4; CO 1216,31 → 1216; NO2 4,96 → 4). En B, si domina u_l (ν = ∞): k = 1,959964.
- U con dos cifras significativas y u_c con tres en los cuatro planes. Fórmulas Excel con separador `,` y nota de localización.
- Símbolo de la curva GUM unificado a u_G ≡ u_c[y(t₀)] (en CO era u_y y en SO2 u_GUM).
- Las dos filas que forman u(b̂) llevan c = −1 en los cuatro planes; en §6 la precisión intermedia es ≥ 9 ocasiones independientes en los cuatro.
- En los cuatro se adopta A y B queda como sensibilidad; en B entra u_l, no la suma con u_G.

---

## Revisión de la propuesta de diseño (`propuesta_diseno_experimental.md`, v0.1 → v0.2, 2026-10-21)

**Estado de partida.** El archivo de 89 650 B era idéntico a la copia de respaldo y terminaba completo: §13 y la frase de «Resultado esperado» están cerradas, y no hay ninguna sección truncada. La v0.2 se reescribió en sitio (≈72 KB, −20 %) sin quitar requisitos. Lo que impide bajar de 65 KB es el contenido nuevo verificado: la tabla de criterios EN, la regla de k, la correspondencia con el Anexo E y el procedimiento E5-O3. Fuentes contrastadas con `pdftotext`: manual del APOA-370 (página impresa = PDF − 12) y BS EN 14211, 14212, 14625 y 14626:2012 (página impresa = PDF − 2).

**Cambios propios de la revisión, además de los insumos:**
- Se eliminó la afirmación «no se localizaron PDF de EN 14212/14626», y todos los «verificar en la norma» de SO2 y CO quedan resueltos con cláusulas.
- E2 pasa a la secuencia de EN §8.4.9: T0 → extremo → T0 → otro extremo → T0, con la T0 central compartida. Son 60 presentaciones por gas en lugar de 72, porque la doble T0 central no aportaba información independiente.
- E0 pasa de tres a cuatro ciclos de respuesta (EN §8.4.3) y extrae 20 mediciones individuales para el formato EN (§8.4.5).
- Se añade un requisito de viabilidad GPT: con el rango de 0–500, generar 475 nmol/mol de NO2 exige más de 500 nmol/mol de NO en el canal NO.
- Se citan los rangos de certificación de la cláusula 1 frente al rango configurado.
- Se añade u_EC (EN 14211, Tabla E.2, nº 21) en la correspondencia con el Anexo E.
- Los ν, las fórmulas de ANOVA, V_pred, LOF y u(b) se revisaron y son correctos.
- El calendario de E1 se comprobó: seis días por analista y tres en cada mitad.
- El esfuerzo total queda en 112 d-a.

### A. Cambios de `revision_E5.md`: aplicados, ajustados y rechazados

| Nº | Cambio propuesto | Decisión | Motivo |
|---|---|---|---|
| 1 | Prerrequisito: documentación del fabricante (compensación, RS-232C, diagrama V1016118A) | Aplicado | Verificado: el manual muestra CELL, PUMP y AMBIENT (p. 48) pero no describe ninguna compensación T/P; el diagrama se cita en §10.5 (p. 95) y no está en el PDF; la guía RS-232C es un documento aparte |
| 2 | «Regulación térmica no descrita» en vez de «calefactor» | Aplicado | El manual no menciona ningún calefactor de celda |
| 3 | Candidatos de F-00 (Tg0 = 20–23 °C; 0/30 °C; ventana de P desde la línea base de 72 h) | Ajustado | Tg0 y 0/30 °C verificados (EN 14625, Tabla 2 y §8.4.8). Rechazado que 72 h den la ventana de uso: la Tabla 5 (§9.2.2) pide el **rango anual**, que sale de los registros del sitio |
| 4 | Fila T_gas: referencia aguas arriba, tramo corto, T en la entrada | Aplicado | Con un ajuste: solo span al 70–80 %, como en §8.4.8 (el cero es opcional) |
| 5 | Fila de presión con restrictor de escape y límites PUMP/FLO1 | Ajustado | Los límites PRE1 (≥65 kPa, p. 84), FLO1 (0,4–1,0 L/min, p. 85) y caudal (0,5–0,9 L/min, p. 48) son correctos y se mantienen. No se prescribe el restrictor de escape, porque el manual pide una contrapresión de escape estable dentro de ±490 Pa (p. 3): el método lo fija el fabricante. La regresión natural queda como diagnóstico, no como b_gp |
| 6 | Sensores: PS_3 y T_amb en sitio; TS_1 y PS_1 solo con servicio | Aplicado | Coherente con el manual (sensores TS_1, PS_1 y PS_3 en la lista de alarmas) |
| 7 | b_gt y b_gp según las fórmulas (6) y (7); κ | Ajustado | Fórmulas verificadas (EN 14625 §8.4.7–8.4.8). κ queda solo como diagnóstico, sin umbral; b_raw,P lleva el factor ∂P_celda/∂P_gas y no se calcula sin conocer P_celda |
| 8 | Distinguir la salida compensada (c_T, c_P) de la no compensada (b_raw) | Aplicado | Es correcto: x_ind = x·(T0/T)(P/P0) sin compensar, de modo que ∂x/∂P = +x/P y ∂x/∂T = −x/T |
| 9 | §7.7–7.8, Tabla 1 y «u = \|b\|·ΔX/√3 (E.13–E.16; Tabla 5)» | Ajustado | 2 K y 2 kPa como expandida verificados (p. 15); \|b_gp\| ≤2,0 y \|b_gt\| ≤1,0 verificados (Tabla 1, p. 17). Cita corregida: (E.15) y (E.16) llevan el factor l/c_t (c_t, concentración del ensayo), y la Tabla 5 está en §9.2.2 (condiciones del sitio), no en el Anexo E |
| 10 | Regla de canal único (T_celda en E2, T_gas en E5, P en un solo sitio) | Aplicado | |
| 11 | Remite al 16 | — | |
| 12 | Fila E5-O3 de §1.3 | Ajustado | «Span con T_gas perturbada; presión solo si el fabricante la autoriza» |
| 13 | Esfuerzo E5-O3 de 6–8 d-a; «presentación» = par cero/span | Ajustado / rechazado | Esfuerzo recalculado en 5 d-a (+1,5 si se autoriza P): consulta y línea base 1, T_gas con diez mesetas de 1,5–2 h 2,5, análisis 1,5. Se rechaza redefinir «presentación» como par: en todo el protocolo es una ventana τ de un nivel |
| 14 | Campos de F-06 y F-00 (CELL, PUMP, AMBIENT, variable de P) | Aplicado | |
| 15 | Fila «T/P O3» de §9 | Aplicado | Integrada en la fila «T_gas y P en O3» |
| 16 | Filas nuevas «T_celda ← T_caseta» y «P natural» | Aplicado | Integradas en las filas de b_st y de T_gas/P para no duplicar |
| 17 | Redacción de «Si A se construye…» | Aplicado | |
| 18 | «ν = 14 (origen no derivado)» | Ajustado | El origen sí se deriva (15 ciclos − 1, ignorando el día). Se mantiene la prohibición y se añade t₀,₉₇₅(2) = 4,30 con la recomendación de simular o añadir días (A-2) |
| 19 | ANOVA de SO2 por nivel | Aplicado | |
| 20 | Redacción de la estabilización de SO2 | Aplicado | |
| 21 | Dilución de CO: 1:2026 y 1:405; caudal mínimo; dos etapas o cilindro bajo | Aplicado | Aritmética comprobada (2026/5 = 405,2). Se añade el ejemplo de ≈2,5 mL/min para 5 L/min y la comprobación del intervalo calibrado del MFC en F-00 |

**Hallazgos y otras afirmaciones de `revision_E5.md`:**
- **H1, sin compensación documentada:** confirmado. El manual no da ninguna compensación T/P (búsqueda de «compensat» sin resultados). El plan de O3 §2.2 afirma lo contrario (impacto O3-1).
- **H2, PUMP ≤65 kPa y PRE1:** confirmado el dato (pp. 48 y 84), pero se rechaza la inferencia de que la celda trabaja por debajo de 65 kPa: PUMP es la succión de la bomba y la posición de la celda depende del diagrama, que no está disponible. La inviabilidad del ensayo a 80–110 kPa se fundamenta en otra cosa: la alimentación del gas a presión atmosférica + 0–0,5 kPa (p. 26), el riesgo de alterar PUMP o activar PRE1 y la dependencia de la presión local. Se rechazan c_P ≈ −1,67 y −6,25 nmol/mol/kPa y el ejemplo numérico de §1.3, que se basan en los 60 kPa supuestos.
- **H3, T_celda sigue al ambiente:** se acepta como indicio («ambiente + 5 a 15 °C», p. 48), no como prueba de que no haya regulación.
- **H4, confusión c_T/c_P frente a b_gt/b_gp:** confirmado y corregido.
- **O-6, la referencia contamina b_gt:** aceptado (referencia aguas arriba y comprobación de pérdidas a Tg0).
- **O-20, sesgo de ≈−40 % por variable equivocada:** rechazado. Un cociente constante lo absorbe la calibración de span; solo cuentan sus variaciones. Se sustituye por una regresión diagnóstica frente a PUMP y AMBIENT.
- **κ ≥0,9 como criterio:** rechazado, porque es un umbral sin fuente.
- **Vía A = |x/T|·u(T) y «nunca A + B»:** ajustado. Un error constante del sensor queda absorbido por la calibración, de modo que la vía A cubre solo la deriva del sensor entre calibraciones. A y B pueden coexistir si son mecanismos distintos documentados, y nunca se añade además c·Δq a una salida compensada.
- **Resolución q/√12 ≈ 0,03:** no se incorpora, porque la resolución no está documentada.
- **Datos del manual usados:** T90 ≤120 s (p. 92); calentamiento de unas 3 h (p. 4); ±980/±490 Pa (p. 3). El desfase de páginas (PDF − 12) está verificado.
- **Resto de observaciones:** A-1, A-6, B-1 a B-4, C-2 a C-5, D-2, D-3 y D-4 aplicados. A-3 se ajusta como el cambio 18. O-22 aplicado: nota sobre los valores del curso M2.

### B. Datos tomados de `verificacion_EN14212_EN14626.md`, sección (d), con cita verificada

Verificados en el PDF:

| Dato incorporado al protocolo | Cita comprobada |
|---|---|
| ≥2 analizadores en el ensayo de laboratorio | EN 14212 §8.4.1 (p. 19); EN 14626 §8.4.1 (p. 18) |
| Calentamiento del fabricante, o ≥4 h recomendadas; autocero y autoajuste desactivados; filtro instalado | §8.4.2.1 (EN 14212, 14626 y 14625) |
| Respuesta: cuatro ciclos, t_r y t_f ≤180 s, t_d ≤10 s | §8.4.3; Tabla 1 |
| Deriva en 12 h con 20 mediciones individuales; D_s,s = (C_s,2 − C_s,1) − D_s,z | §8.4.4 (EN 14212 p. 23; EN 14625 fórmula 3) |
| Repetibilidad con 20 mediciones individuales a cero y a c_t | §8.4.5 (EN 14212 pp. 23–24) |
| Linealidad: ≥6 niveles con cero, 0–95 %, secuencia 80/40/0/60/20/95, ≥5 mediciones, ≥4 tiempos de respuesta, <1,5 % | §8.4.6 (EN 14212 p. 24; EN 14626 p. 23) |
| Presión a 80 y 110 kPa ±0,2, tres medidas, ≥4 tiempos de respuesta | §8.4.7 (EN 14212 pp. 24–25) |
| T del gas a 0 y 30 °C, 70–80 %, tres medidas, ≥30 min | §8.4.8 (EN 14212 p. 25) |
| T ambiente: T_S,1 = 0 °C, T_S,0 (Tabla 2), T_S,2 = 30 °C; T_S,0 → extremo → T_S,0; se informa el mayor | §8.4.9 (EN 14212 pp. 25–26; EN 14626 pp. 24–25) |
| Interferentes: una medición independiente y dos individuales; U ≤5 %; corrección por dilución; sustancias y concentraciones | §8.4.11 (EN 14212 p. 27); Tabla 1 (EN 14212 pp. 17–18; EN 14626 pp. 16–17) |
| Valores de la Tabla 1 para SO2 y CO (§2.3 del protocolo) | EN 14212 Tabla 1 (pp. 17–18); EN 14626 Tabla 1 (pp. 16–17) |
| Gases de ensayo de laboratorio con U ≤3 % | §8.4.2.3 |
| U ≤15 % o ≤25 % según el Anexo I de la Directiva, al valor límite | E.1.1 b y d (EN 14212 p. 56) |
| Tabla E.2 (componentes) más u_cg (Tabla E.3); (E.3) cuadratura; (E.4) k = 2; (E.5) W | EN 14212 pp. 59–60; EN 14626 p. 60 |
| (E.11) u_l = r_max·l/(100√3); (E.13), (E.15) y (E.16) con el factor l/c_t | EN 14212 pp. 62–63 |

Incorporados por esta revisión, sin venir de la verificación:
- Rangos de certificación (cláusula 1, NOTA 3): O3, 250 nmol/mol; NO2, 261; NO, 962; SO2, 376 nmol/mol; CO, 86 µmol/mol.
- Factores de conversión (§10): 1 µg/m³ SO2 = 0,376 nmol/mol; 1 mg/m³ CO = 0,86 µmol/mol.
- Anexo F de EN 14626 con k = 2 (F.2, p. 76).
- Criterios de EN 14211 (Tabla 1, p. 18: b_gp ≤8,0, b_gt y b_st ≤3,0, E_c ≥98 %) y su §8.4.14 (cuatro mediciones individuales por etapa, ≥12 min, fórmula 17, se informa la menor).

Correcciones de forma a la verificación:
- «E.3», «E.4» y «E.5» son **fórmulas**. Las subcláusulas E.3, E.4 y E.5 del Anexo E son los requisitos b), c) y d) de la aprobación de tipo.
- En §8.4.5 la norma pide mediciones **individuales** consecutivas, tras esperar una lectura independiente, no separadas por ≥1 tiempo de respuesta.
- La unidad de b_gt y b_st para SO2 es nmol/mol/°C en la Tabla 1 y nmol/mol/K en la Tabla E.1. Es equivalente para diferencias.

### C. Comprobación de los «impactos» de la verificación, sección (c)

| Impacto | Resultado |
|---|---|
| 1. CO, l_8h = 10 mg/m³ ≈ 8,6 µmol/mol en E.11 | **Correcto en la forma; el valor sigue pendiente.** La norma no da el límite (remite a la Directiva, que no está en el repositorio). La conversión 10 × 0,86 es correcta. Solo afecta a la variante B y a W |
| 2. SO2, límite horario 350 µg/m³ ≈ 132 nmol/mol; W ≈ 25 % | **Parcial.** La conversión es correcta (350 × 0,376 = 131,6) y el valor está pendiente de la Directiva. Se rechaza la conclusión W ≈ 25 %: divide una U con t (k = 2,78) a 400 nmol/mol y con otra estructura por un límite que exige la U del Anexo E (Tabla E.2 al valor límite y k = 2) |
| 3. Faltan componentes de la Tabla E.2 | **Confirmado** (lista verificada; en NO2 también u_EC). Afecta solo al formato EN, no a la variante A, que tiene otro mensurando |
| 4. k = 2 (E.4) frente a t | **Confirmado** (E.4, k = 2). CO: 2 × 0,244 = 0,49; SO2: 2 × 11,9 = 23,8. Decisión: regla §2.4 del protocolo; los planes conservan t |
| 5. Seis niveles | **Confirmado** (§8.4.6) |
| 6. 20 medidas para la repetibilidad; «cambia s_r, ν y u_r» | **Parcial.** Las 20 medidas están confirmadas, pero la s_r de EN es otra magnitud (individuales consecutivas, que entran en u_r,z = s_r,z/√m). La s_r de E1 sigue siendo la del presupuesto GUM. Se cubre con E0 |
| 7 a 11. Temperatura, interferentes, u_cg ≤3 %, campo, unidades | **Confirmados** como pendientes. La temperatura se cubre parcialmente con E2 y E5-O3; los interferentes y el campo, fuera de alcance |

### D. Impactos pendientes sobre los planes (acciones; no se ha recalculado ningún plan)

**Comunes a los cuatro gases**
- **G-1.** Añadir la regla de k del protocolo (§2.4) al texto de §5 de cada plan. Los planes mantienen t₀,₉₇₅(⌊ν_eff⌋) para la variante A, y el formato EN se informa aparte con k = 2.
- **G-2.** Al ejecutar E1, E3, E2 y E4, sustituir las tres ocasiones provisionales, la curva de cinco niveles y los supuestos térmicos, según el mapa F-08.
- **G-3.** Declarar en cada plan que el presupuesto en formato del Anexo E es **parcial** mientras falten u_V, u_H2O, u_int, u_av, u_Δsc y (salvo O3) u_gp y u_gt. Ninguna se pone a cero.
- **G-4.** Fijar c_t y el valor límite con la Directiva 2008/50/CE (no está en el repositorio) antes de calcular W.

**O3**
- **O3-1.** §2.2 del plan afirma que «el APOA-370 compensa T y P internamente». El manual no lo documenta: hay que cambiarlo a «estado de compensación desconocido, pendiente del fabricante».
- **O3-2.** No usar c_T y c_P con los valores del curso (101,325 kPa; 0,15 K; 0,05 kPa). La contribución T/P del analizador queda pendiente (no nula) hasta E5-O3 (vía B).
- **O3-3.** Evitar un término de T_celda separado de b_st (E2).
- **O3-4.** Sustituir τ y el calentamiento provisionales por los del manual (120 s y unas 3 h) hasta tener E0.
- **O3-5.** En formato EN, c_t es el umbral de alerta horario.

**NO2**
- **NO2-1.** Revisar la viabilidad del GPT a 400 y 475 nmol/mol con el rango del canal NO: NO_inicial > NO2 + residual.
- **NO2-2.** Informar la menor η de los dos niveles e incluir u(η) con ν = 2 entre días.
- **NO2-3.** En formato EN, incluir u_EC y declarar que los niveles 250/475 son una adaptación de los ≈131/248 del rango de certificación.
- **NO2-4.** Usar como referencia la Tabla 1 de EN 14211 (b_gp ≤8,0; b_gt y b_st ≤3,0 nmol/mol/K).

**SO2**
- **SO2-1.** Sustituir 400 nmol/mol por el límite horario (≈132 nmol/mol si se confirman los 350 µg/m³) en u_l,lh de la variante B y en W.
- **SO2-2.** No comparar U = 33 nmol/mol (t, variante A) con W_req.
- **SO2-3.** Declarar que el sexto nivel de 475 supera el 95 % del rango de certificación (357 nmol/mol); es una adaptación.
- **SO2-4.** Conciliar el QC = 80.
- **SO2-5.** La repetibilidad con 20 individuales (E0) solo entra en el formato EN.

**CO**
- **CO-1.** Sustituir 40 µmol/mol por l_8h (≈8,6 µmol/mol si se confirman los 10 mg/m³) en u_l (E.11) y en W. U_A no cambia.
- **CO-2.** Los criterios absolutos de la Tabla 1 están definidos para el rango de certificación de 86 µmol/mol, frente a los 50 configurados (§8.2).
- **CO-3.** Separar el cero bruto, r_z (≤0,50, residuo de la recta) y el criterio interno ±0,41.
- **CO-4.** Evaluar la viabilidad y u(X) a 1 y 5 µmol/mol (diluciones 1:2026 y 1:405).
- **CO-5.** k = 1,96 (ν_eff = 1216) frente a k = 2: diferencia despreciable; no requiere acción salvo declararlo.
- **CO-6.** Los interferentes H2O, CO2, NO y N2O siguen pendientes.
