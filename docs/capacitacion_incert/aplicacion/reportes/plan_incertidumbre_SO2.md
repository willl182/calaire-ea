# Plan para una estimación de incertidumbre de SO2

**Analizador:** HORIBA APSA-370, serie 12LN5R3M (fluorescencia UV, 0–500 nmol/mol, resolución 0,01). **Calibrador:** Environics 6103, serie 9197. **Aire cero:** Sabio 1001, serie 3071519. **Cilindro de SO2:** EI0085086, 20,2 µmol/mol, certificado 110322CA-3.
**Fuente de verdad:** `FO-AM-132-02 … Dioxido de azufre (SO2) - 12LN5R3M.xlsx`, leído en XML (fórmula y valor). Los recálculos son propios.
**Convenciones:** H1…H6 son las seis hojas del libro, identificadas en §5bis. 1 ppb ≡ 1 nmol/mol (SO2); 1 ppm ≡ 1 µmol/mol (concentración del cilindro). Personas: Analista 1/2. Las fórmulas y valores XML se contrastan con recálculos de las lecturas, no solo con resultados almacenados.

---

## 1. Resumen ejecutivo

**Diagnóstico.** En SO2 el problema principal **no es la hoja de cálculo sino el desempeño del analizador** durante los ensayos. Las tres curvas muestran errores y dispersión muy superiores a los de O3, NO2 y CO:

- Curva 2 (06/02/2024): +13,1, +17,6, +26,6 y +17,8 nmol/mol a 100–400.
- Desviación típica por lectura de hasta 7,7 nmol/mol.

Aun así, todas "cumplen" el criterio R² ≥ 0,995 (`H1!U46`, `U83`, `U120`). Sobre esa base, el libro presenta U = 4,88 % (`H6!A59`) con una aritmética incorrecta y con datos reutilizados:

1. **Suma lineal.** `H5!T104 = SUM(T99:U103)` = 0,024394, de donde salen el "0,0244" y el 4,88 %. Con RSS de las mismas filas daría 2,41 %.
2. **Tipo A.** `H5!Q40` combina cuatro niveles y solo de la curva 1, la de menor sesgo a 400 (−0,49 nmol/mol). Omite la curva 2.
3. **Constantes en lugar de fórmulas.** `H5!T17` = 0,92 % ("división de escala") está tecleado y desvinculado de `T91` (= 0,00204 %). `H1!H55` = 200,37 y `H56` = 200,35 son números donde debería haber fórmulas de % error y CV.
4. **Datos duplicados.** El span de H3 es la curva 1 de H1 (`H3!L38:L47 = H1!M43:M52`). Las dos "analistas" de H4 son las curvas 2 y 3 (`H4!I38:I47 = H1!M80:M89`, `H4!P38:P47 = H1!M117:M126`). No hay repetibilidad ni precisión intermedia independientes.
5. **Prueba t invertida.** En H4, span: t = 8,53 y p bilateral = 3,5·10⁻⁶, pero `I100:I101` concluyen "se acepta la hipótesis nula" porque comparan p con t crítico. `H6!B49` afirma que no hay diferencia, cuando las medias difieren en 13,8 nmol/mol.

**Resultado adoptado, provisional (§5, variante A), a 400 nmol/mol, lectura individual en banco en una ocasión nueva:** u_c = 11,9 nmol/mol; ν_eff = 4,74 (⌊ν_eff⌋ = 4); k = t₀,₉₇₅(4) = 2,776445; **U = 33 nmol/mol (8,3 %; 33,075257 y 8,268814 % sin redondear), cobertura aproximada del 95 %.** Domina la variación entre ocasiones (61,5 %). La curva global de 150 pares da u_G[y(400)] = 1,183176 y u_l = 3,872483 nmol/mol: en la variante B entra **el mayor, u_l**, no su suma. B da U_B ≈ 10 nmol/mol (2,5 %; 9,954164 sin redondear), pero solo como sensibilidad de la respuesta media ajustada, **no como sustituto de la predicción de una lectura individual**. La memoria está en §5bis. **Ninguna variante es aprobable como incertidumbre del método hasta diagnosticar y estabilizar el analizador.** U se expresa con dos cifras significativas en los cuatro gases.

### Tabla de brechas

| Requisito del curso (marco transferible) | Estado | Evidencia en celda |
|---|---|---|
| Equipo, técnica, intervalo | Cumple | `H1!I10:I14`, `T10:T15` |
| Mensurando y modelo de fluorescencia | Falta | `H5!D97:T105`: lista sin ecuación |
| Trazabilidad (cilindro, dilución) con U y k | Parcial | `H5!T13:T16`, `H1!F23:U23`; sin certificados |
| Conversión U → u y fuentes identificadas | Falla | `H5!T17` = 0,92 % sin origen |
| Tipo A del nivel y entre días | Falla | `H5!F36:Q40` (curva 1, cuatro niveles combinados) |
| Datos independientes para repetibilidad e intermedia | Falla | H3 = curva 1; H4 = curvas 2 y 3 |
| Resolución | Falla | `H5!T89 = I18/SQRT(6)` |
| Combinación, ν_eff, k | Falla | `H5!T104`, `T18 = 2` |
| Regresión y residuos | Falla | R² "cumple" con residuos de hasta 6,4 nmol/mol (curva 1, 300) y 6,7 (curva 2) |
| Fórmulas íntegras | Falla | `H1!H55`, `H56` constantes; `D55` = #DIV/0! |
| Pruebas F/t | Falla | `H4!I100:I101`; `P75` |
| Ambiente | Parcial | Curvas 2 y 3 a 19 y 18 °C (`H1!N80`, `N117`) frente a "20–30" |
| Cronología | Parcial | Curvas del 05/04, 06/02 y 07/02/2024 (`U36`, `U73`, `U110`); H4 del 09/04/2024. No son tres días consecutivos |

---

## 2. Mensurando y modelo de medición

### 2.1 Mensurando

- **Etapa 1 (este plan):** fracción molar de SO2, en nmol/mol, en el gas de ensayo entregado al puerto de muestra del APSA-370, dada por **una lectura individual** en las condiciones de verificación, a 400 nmol/mol.
- **Etapa 2:** promedio horario de campo. Añade adsorción en la línea, humedad, interferentes, deriva y promediación.

### 2.2 Modelo físico (fluorescencia UV; **no cubierto por el curso**: conocimiento general, contrastado con EN 14212:2012 §5.2 y §7.3 (pp. 12 y 15); arquitectura concreta del APSA-370, verificar en el manual)

La excitación de SO2 en el UV (≈ 200–220 nm) produce SO2*, que emite fluorescencia (≈ 240–420 nm) detectada por un fotomultiplicador. Con una lámpara monitorizada por un detector de referencia:

x_SO2 = (S − S₀) / (K · f_Q · f_PT)

- S, S₀: señal con muestra y de cero (con depurador).
- K: sensibilidad de calibración.
- f_Q: factor de extinción (*quenching*) por O2, N2 y **H2O**.
- f_PT: corrección de presión y temperatura de la cámara.

Fuentes propias de la técnica:

- Deriva de la lámpara y de la ganancia del fotomultiplicador.
- Extinción por vapor de agua: diferencia entre gas seco de calibración y aire húmedo de campo.
- **Interferencia de hidrocarburos aromáticos**, que fluorescen en bandas próximas. Se controla con un depurador de HC (*kicker*), cuya eficiencia debe verificarse.
- Interferencia de NO.
- Adsorción de SO2 en superficies húmedas o sucias.
- Caudal y presión de la cámara.

EN 14212:2012 §7.3 (p. 15) indica que el filtro óptico reduce las interferencias de vapor de agua, hidrocarburos aromáticos y NO; §5.2 (p. 12) describe el depurador de hidrocarburos aromáticos, y §7.2 (p. 15) exige trampas selectivas que no retengan SO₂ y un depurador de H₂S si se esperan altas concentraciones. Para aprobación de tipo, §8.4.11 (pp. 27–28) ensaya por separado en cero y concentración de ensayo: H₂O 19 mmol/mol (criterio ≤10 nmol/mol), H₂S 200 nmol/mol (≤5), NH₃ 200 nmol/mol (≤5), NO 500 nmol/mol (≤5), NO₂ 200 nmol/mol (≤5) y m-xileno 1 µmol/mol (≤10); mezcla trazable con U expandida ≤5 %, corrigiendo la dilución. El criterio de m-xileno no es intercambiable con un límite genérico para todos los aromáticos. La norma no confirma el desempeño del APSA-370 ni del kicker instalado: obtener el manual y ensayar la configuración real.

### 2.3 Valor de referencia (dilución dinámica)

X = C_cil · Q_g/(Q_g + Q_a). Sensibilidades relativas: 1 para C_cil, +(1 − r) para Q_g y −(1 − r) para Q_a, con r = X/C_cil. A 400 nmol/mol, r = 0,0198 y c = 0,980. Además: impureza de SO2 en el aire cero y adsorción en el colector del calibrador.

### 2.4 Modelo operacional del presupuesto (común a los cuatro gases)

**Variante A, adoptada provisionalmente:** C = I − b_apl + δ_r + δ_d + δ_q. I es una indicación individual; δ_r, δ_d y δ_q son correcciones de esperanza cero por repetibilidad, ocasión y redondeo. El sesgo estimado es b̂ = media de los errores diarios E_kj = I_kj − X_kj (con signo). Para cada ocasión k hay 10 lecturas; s_r es la desviación agrupada de I (ν = 27), s_E la agrupada de E, y s_m la desviación muestral de las tres medias de E (ν = 2). Se estima s_d² = max(0; s_m² − s_E²/10), con ν = 2 como aproximación. La resolución q produce u_q = q/√12.

u²(C) = s_r² + s_d² + u²(b̂) + u_q², con u²(b̂) = u_ref² + s_m²/3. Las sensibilidades tienen magnitud 1 (la del sesgo es −1). **Regla de sesgo:** si |b̂| > 2·u(b̂), ajustar o aplicar b_apl = b̂ y verificar de nuevo; en caso contrario, se adopta b_apl = 0, conservando u(b̂). Una falta de significación con solo tres ocasiones no prueba buen desempeño.

**Control del solapamiento:** s_E se usa para separar la varianza entre ocasiones, no se suma a s_r. La suma s_d² + s_m²/3 representa variación de una ocasión nueva más incertidumbre de la media de tres ocasiones; no dos estimaciones independientes de una misma repetibilidad. Es una interpretación predictiva aproximada (SUPUESTO S6), pendiente de aprobación y de más días independientes. Esta es una propuesta local, no la estructura de incertidumbre de aprobación de tipo de EN 14212:2012 Annex E.2–E.4 (pp. 56–60), que enumera repetibilidad, falta de ajuste, influencias ambientales/interferentes, promediación, diferencia de puerto y gas de calibración y combina sus componentes en cuadratura con k=2. No sumar una especificación del manual a los datos empíricos sin analizar solapamientos; tampoco omitir componentes EN y atribuirlo a esa norma.

### 2.5 Curva de calibración: dos métodos

Se reúnen **150 pares individuales**, no 15 medias: tres ocasiones × cinco niveles nominales (0, 100, 200, 300, 400 nmol/mol) × diez lecturas. X_i es la salida de referencia y y_i la respuesta del analizador en la misma fila. Se ajusta OLS sin ponderar y = a + b·X: Sxx = Σ(X_i − X̄)², Sxy = Σ(X_i − X̄)(y_i − ȳ), b = Sxy/Sxx, a = ȳ − bX̄ y s_res² = Σ[y_i − (a+bX_i)]²/(n−2). Se supone independencia, varianza residual constante y X fijo para OLS; la incertidumbre común de referencia se incorpora aparte. **SUPUESTO:** estas condiciones no están demostradas por las tres series inestables.

**Método 1 — estructura GUM, Anexo H.3.** u(b) = s_res/√Sxx; u(a) = s_res·√[ΣX_i²/(nSxx)]; r(a,b) = −X̄√n/√ΣX_i². En t₀ = 400 nmol/mol:

u²_GUM[y(t₀)] = u²(a) + t₀²u²(b) + 2t₀r(a,b)u(a)u(b)
= s_res²[1/n + (t₀−X̄)²/Sxx].

Al centrar X en X̄, el intercepto pasa a ser ȳ, su incertidumbre es s_res/√n y su correlación con b es cero. Ambas parametrizaciones deben coincidir a menos de 10⁻⁹ nmol/mol. Se estima la incertidumbre de **la recta media**, no de una nueva lectura: esta última requiere además la dispersión predictiva y sus dependencias. Tampoco se ha hecho una calibración inversa X = (I−a)/b; no se presenta la incertidumbre de y como si fuese automáticamente la de una concentración corregida por inversión.

**Método 2 — falta de ajuste, adaptación del método EN enseñado en el curso.** Sin reajustar sobre medias, por cada nivel nominal c se calcula r_c = ȳ_c − (a+bX̄_c); para c≠0, r_c,rel = 100r_c/X̄_c. El cero solo tiene residuo absoluto y no entra en r_max = max|r_c,rel|. El término rectangular es u_l = (r_max/100)t₀/√3. Se usa el máximo **observado**, no un límite de aceptación. La curva 2 tiene residuos de medias de hasta aproximadamente 6,7 nmol/mol; una recta con R² alto no implica falta de ajuste despreciable. En el agrupamiento global los signos y diferencias entre ocasiones pueden compensarse: no sustituye el diagnóstico por curva.

**Regla de uso:** A conserva s_r, s_d, u(b̂), u_q, sin añadir ninguna fila de curva. B emplea u_curva = max(u_G[y(t₀)]; u_l), con u²_c,B = u_curva² + u_ref² + u_q²; **no** suma s_r, s_d ni u(b̂), ni suma u_l y u_G. Es una regla propuesta que conserva el mayor término de curva, pendiente de aprobación; no demuestra cobertura conjunta de efectos distintos ni equivale a una prescripción de GUM o EN. Cuando domina GUM, ν_curva = n−2; cuando domina u_l, se adopta ν_curva = ∞ (Tipo B). Referencia y resolución tienen ν = ∞ bajo los supuestos indicados.

**Alcance normativo:** EN 14212:2012 §8.4.6 (p. 24) y Annex A.1 (p. 49) exigen para el ensayo de falta de ajuste al menos seis niveles, incluido cero, distribuidos entre 0 y 95 % del rango de certificación, en secuencia nominal 80 %, 40 %, 0 %, 60 %, 20 % y 95 %, y al menos cinco mediciones individuales por nivel. Tras cada cambio de concentración se esperan al menos cuatro tiempos de respuesta; la incertidumbre de las razones de dilución debe ser <1,5 %. Este libro tiene cinco niveles (0, 100, 200, 300 y 400 nmol/mol) y diez repeticiones por curva: no cumple el diseño de seis niveles, aunque supera el mínimo de repeticiones. Las referencias también varían ligeramente. Annex A.1–A.2 (pp. 49–50) ajusta la recta y evalúa los residuos promedio por nivel; el criterio del cero es absoluto (Tabla 1, pp. 17–18, r_z ≤5,0 nmol/mol), separado del r_max, que se refiere a niveles superiores a cero. La fórmula de componente por falta de ajuste sí está en Annex E.3.2, E.11 (p. 62): u_l,lh = r_max·l_h/(100√3), donde l_h es el límite horario aplicable; la norma no da su valor numérico (remite a la Directiva 2008/50/CE). El 400 nmol/mol del plan no es el límite horario: con el factor de la norma (1 µg/m³ = 0,376 nmol/mol, §10), 350 µg/m³ equivalen a ≈132 nmol/mol, valor a confirmar en la Directiva. Impacto pendiente (§5bis C). No es una conformidad del conjunto de cinco niveles ni una autorización para atribuir esa incertidumbre de aprobación de tipo a una lectura individual.

### 2.6 Alcance normativo y criterios de desempeño EN 14212:2012

La estructura de incertidumbre de aprobación de tipo de EN 14212 no es la Variante A/B local de este plan. Annex E.2–E.4 (pp. 56–60) enumera repetibilidad en cero y límite horario, falta de ajuste, presión, temperatura del gas y ambiente, tensión, agua, otros interferentes, promediación, diferencia entre puerto de muestra/calibración y gas de calibración; combina las componentes en cuadratura y usa k=2. Las Variantes A/B son modelos locales para lectura individual/recta media, respectivamente; ni la regla max(u_G,u_l), ni la exclusión de componentes como fórmula universal proceden de EN. No recalcular U con la estructura de aprobación de tipo hasta definir alcance y modelo apropiados (impacto pendiente, §5bis C).

Criterios de aprobación de tipo relevantes: repetibilidad ≤1,0 nmol/mol en cero y ≤3,0 nmol/mol en concentración de ensayo (§8.4.5, pp. 23–24); falta de ajuste: r_max ≤4,0 % y residuo absoluto de cero ≤5,0 nmol/mol (§8.4.6, p. 24; Tabla 1, pp. 17–18); b_gp ≤2,0 nmol/mol/kPa, b_gt ≤1,0 nmol/mol/°C, b_st ≤1,0 nmol/mol/K y b_V ≤0,3 nmol/mol/V (Tabla 1, pp. 17–18; §§8.4.7–8.4.10, pp. 24–26); promediación ≤7 %, efectos de interferentes y diferencia de puerto según Tabla 1 (§§8.4.11–8.4.13, pp. 27–29). Deriva corta: cero ≤2,0 y span ≤6,0 nmol/mol en 12 h; subida/bajada ≤180 s y diferencia entre tiempos ≤10 s (§§8.4.3–8.4.4, pp. 21–23; Tabla 1). Las condiciones ordinarias de laboratorio son 20–23 °C con estabilidad ±2 °C; no es un rango general 20–30 °C (Tabla 2, p. 20). Para interferentes y concentraciones exactas véase §2.2.

Estas son pruebas/criterios de aprobación de tipo, no límites automáticos de servicio, ni demuestran el desempeño de este APSA-370. La mención de 40 CFR Part 50, Appendix A-1 (`H6!I16`), 40 CFR Part 53 (LD, `H6!B47`) y 40 CFR Part 58, Appendix A requiere confirmar la aplicabilidad al programa y al uso previsto; no se infiere conformidad EN ni desempeño de este analizador por citar esos documentos. La comprobación específica de EPA para SO₂ se resume en §2.7; Appendix D del QA Handbook no es un apéndice del CFR.

### 2.7 Referencias EPA para SO₂: método y validación de red

**Identidad y alcance de los documentos.** 40 CFR Part 50, Appendix A-1 es el método de referencia de fluorescencia UV para SO₂ ambiental y remite a procedimientos QA adicionales de Part 58, Appendix A (Appendix A-1 §1.1, PDF p. 1). El QA Handbook Vol. II, Appendix D es una plantilla de validación/MQO (SO₂, PDF pp. 14–16; revisión 1, marzo de 2017), no el 40 CFR Part 50, Appendix D. La plantilla identifica como críticos, operativos y sistemáticos criterios distintos; los límites y frecuencias siguientes se transcriben/parafrasean de esa plantilla, y sus citas regulatorias se atribuyen como referencias de la plantilla, no como verificación independiente del texto del CFR que no se proporcionó.

**Calibración y consistencia del procedimiento observado.** Appendix A-1 §4 (PDF pp. 2–4) describe una mezcla dinámica del gas patrón comprimido con aire limpio de caudales medidos; pide control/estabilidad de cada caudal dentro de ±2 % y exactitud de medición ±2 %, trazables a NIST (§§4.1.1–4.1.2, p. 2). El patrón certificado debe ser ≥10 ppm SO₂ en N₂ y trazable a SRM NIST (§4.1.6.1, p. 3); el aire cero debe no causar respuesta detectable/cambio de sensibilidad, contener <0,1 ppm de aromáticos y tener O₂/N₂ aproximadamente como aire ambiente (§4.1.6.2, p. 3). Se purgan líneas/regulador, comprueban fugas y calibración de caudal, y se corrigen los caudales a 25 °C y 760 mm Hg (§§4.2.2–4.2.3, p. 3). Se ajusta cero tras respuesta estable, se genera primero un punto cercano al 80 % del límite superior de medición y luego otros puntos; se sugieren ≥5 concentraciones distintas, equiespaciadas, en el rango. La respuesta se ajusta por regresión lineal y ningún punto debe desviarse de la recta más de 2 % de la concentración máxima ensayada (§§4.2.4–4.2.9, pp. 3–4).

El libro documenta un patrón SO₂ de 20,2 ppm, dilución dinámica, cero y cinco niveles nominales (0, 100, 200, 300, 400 nmol/mol), por lo que esos elementos son compatibles en principio con el mínimo sugerido de puntos y el nivel 400 equivale al 80 % del rango 0–500; no prueba la secuencia de ajuste ni la conformidad. Los datos disponibles no demuestran trazabilidad NIST/SRM del cilindro, certificado vigente, calidad/composición del aire cero, calibración/trazabilidad ni tolerancias de los MFC, corrección de caudales a condiciones de referencia, caudal total excedente, purga/estanqueidad, respuesta estable ni desviación individual de cada punto frente a la recta con el límite EPA. Por tanto, la consistencia completa del procedimiento del cliente queda **pendiente de verificar con registros de calibración, certificados y el manual**; no declarar conformidad con A-1 ni inferirla del R² o del número de niveles.

**Criterios de validación de Appendix D (SO₂).** Aplican solo como referencias de QA/QC para el programa de monitoreo correspondiente; no se incorporan automáticamente como contribuciones a U ni como regla de decisión del mensurando de laboratorio de §2.1. Los límites de ± expresados por la plantilla se presentan como magnitudes de diferencia/error, no como incertidumbres.

| Categoría Appendix D | Verificación/frecuencia | Criterio SO₂ y cita de la plantilla |
|---|---|---|
| Crítico: QC de un punto, analizador individual | Cada 14 días | Diferencia porcentual <10,1 % o diferencia <1,5 ppb, el valor que resulte mayor; concentración de QC indicada 0,005–0,08 ppm. La plantilla remite a 40 CFR Part 58 App. A §§2.3.1.2 y 3.1.1 y a una nota técnica AMTIC (PDF p. 14). |
| Crítico: deriva cero/span | Cada 14 días | Cero <3,1 ppb/24 h; <5,1 ppb para intervalo >24 h–14 días; span <10,1 % (PDF p. 14, cero/span; cita QA Handbook Vol. II §12.3). |
| Operativo: temperatura del shelter | Diaria, con valores horarios | 20–30 °C (promedio horario), o el rango más amplio del fabricante si corresponde; control <2,1 °C de desviación estándar en 24 h. El chequeo del dispositivo es cada 180 días y dos veces/año, <2,1 °C frente al patrón (PDF p. 14, Appendix D cita QA Handbook Vol. II §7.2.2). |
| Operativo: evaluación anual de desempeño, analizador único | Cada sitio cada 365 días y una vez/año | Auditorías niveles 3–10: diferencia porcentual <15,1 %; niveles 1–2: diferencia <1,5 ppb o <15,1 %. La sugerencia de tres concentraciones de auditoría (sin cero) es recomendación de la plantilla (PDF p. 14; atribuye los criterios a 40 CFR Part 58 App. A §3.1.2 y recomendación AMTIC). |
| Operativo: auditoría federal NPAP | 20 % de sitios/año | Niveles 1–2: diferencia <1,5 ppb; otros niveles: diferencia porcentual <15,1 % (PDF p. 14; plantilla cita 40 CFR Part 58 App. A §3.1.3 y NPAP QAPP/SOP). |
| Operativo: verificación/calibración multipunto | Al recibir, ajustar, reparar, instalar o mover; luego cada 182 días y 2/año si cero/span manual es quincenal; anual si cero/span continuo es diario | Cero + cuatro puntos ascendentes; cada punto dentro de <2,1 % o <1,5 ppb respecto de la recta de mejor ajuste, lo que sea mayor. Pendiente 1±0,05 está expresamente identificada como recomendación (PDF p. 14; Appendix D cita 40 CFR Part 50 App. A-1 §4). |
| Operativo: estándar gaseoso | Todos los cilindros | Trazable a NIST (p. 14; Appendix D cita A-1 §4.1.6.1, Green Book y Part 50 App. F §1.3.1). |
| Operativo: aire cero | Anual, cada 365 días | Concentraciones por debajo del LDL y aromáticos <0,1 ppm (PDF p. 15; Appendix D cita A-1 §4.1.6.2; el límite de aromáticos se confirma directamente en A-1 §4.1.6.2, PDF p. 3). |
| Operativo: sistema de dilución de gas | Anual y tras falla de QC de un punto o evaluación de desempeño | Exactitud <2,1 % (PDF p. 15; Appendix D cita A-1 §4.1.2). Es criterio de verificación del sistema, distinto de las tolerancias de caudal ±2 % del método A-1 §4.1.2, PDF p. 2. |
| Operativo: ruido / LDL | Anual, cada 365 días | Ruido <0,001 ppm (rango estándar) o <0,0005 ppm (rango bajo); LDL <0,002 ppm o <0,001 ppm, respectivamente (PDF p. 15). Appendix D atribuye las definiciones/procedimientos a 40 CFR Part 53 §§53.20 y 53.23; ese texto de Part 53 no está entre las fuentes cotejadas y se debe **verificar en 40 CFR Part 53** para el rango y método aplicables. |
| Sistemático: precisión con QC de un punto | Cálculo anual y cuando corresponda para estimaciones de valor de diseño | CV con límite de confianza del 90 % <10,1 % (PDF p. 15; plantilla atribuye a 40 CFR Part 58 App. A §§2.3.1.6, 3.1.1 y 4(b), 4.1.2). |
| Sistemático: sesgo con QC de un punto | Cálculo anual y cuando corresponda para estimaciones de valor de diseño | Límite de confianza del 95 % <10,1 % (PDF p. 16; plantilla atribuye a 40 CFR Part 58 App. A §§2.3.1.6, 3.1.1 y 4(b), 4.1.3). |

**Discrepancia del formato del cliente.** Para SO₂, ±10,1 % coincide numéricamente con el umbral porcentual de QC de un punto del Appendix D, pero el formato no es equivalente si omite la alternativa de 1,5 ppb y la regla «lo que resulte mayor», el rango 0,005–0,08 ppm o la frecuencia quincenal. ±15,1 % corresponde en esta plantilla a auditorías de niveles 3–10 (y a otras categorías/gases), no sustituye el QC de un punto SO₂ de 10,1 %/1,5 ppb. ±7,1 % es el criterio de O₃ indicado por el usuario, no SO₂; verificarlo contra la plantilla O₃, no extrapolarlo. No se dispone aquí del formulario original del cliente para confirmar cómo implementa el comparador, rango y frecuencia.

**Impactos pendientes en este plan.** Los umbrales de QC, deriva, auditoría, precisión/sesgo y LDL sirven para decidir aceptación/seguimiento del monitor en el contexto regulatorio aplicable; no son datos para recalcular U. Si el resultado se usa para operación de una red EPA, confirmar con el QA plan vigente la aplicabilidad, método de cálculo y disparadores de invalidación/corrección. La deriva/span y linealidad podrían requerir una regla de decisión o evaluación de desempeño distinta de la regla local de sesgo en §2.4; la frecuencia propuesta y la serie de tres ocasiones no demuestran los chequeos quincenales ni los criterios multipunto. No recalcular U ni el presupuesto: cualquier efecto sobre su aceptación queda pendiente hasta aprobar mensurando, regla de decisión y alcance regulatorio. Verificar el detalle legal de Part 58 App. A, Part 53 y las recomendaciones/frecuencias actuales antes de afirmar cumplimiento; la fuente disponible es la revisión 1 de Appendix D (03/2017).

---

## 3. Evidencia que debe conseguir el cliente

**Imprescindible**

| Evidencia | Para qué |
|---|---|
| **Historial de mantenimiento y diagnóstico del APSA-370 de feb–abr/2024**: lámpara, ganancia del PMT, caudal, presión de cámara, depurador de HC, alarmas, ajustes entre el 07/02 y el 05/04 | Explicar el sesgo de +4,4 % de la curva 2 y la dispersión de 4–8 nmol/mol |
| Certificado del cilindro EI0085086 (valor, U, **k**, fecha y vigencia en feb–abr/2024 —el código 110322CA-3 sugiere emisión en 2022—, estabilidad) | u_ref |
| Certificados de los MFC del 6103 (U, k, intervalo, caudales usados) | Sensibilidades de la dilución |
| Origen documental del 0,92 % (`H5!T17`) | Decidir si es una fuente real o un error |
| Registros originales de H3/H4 que demuestren series independientes | Hoy son copias de H1 |
| Configuración: tiempo de integración, filtro digital, rango | Definir la lectura individual |

**Recomendable:** ensayo de interferencia con aromáticos y de humedad (aire húmedo frente a seco), ensayo de transmisión de la línea a bajo nivel y comparación interlaboratorio.

---

## 4. Correcciones al Excel (copia controlada; no modificar el original)

| Prio. | Celda | Problema verificado | Corrección |
|---|---|---|---|
| 1 | `H5!T104` | `=SUM(T99:U103)` | `=SQRT(SUMSQ(...))` sobre filas estándar y depuradas del mismo nivel |
| 1 | `H5!F36:Q40`, `T99` | Curva 1 sola, cuatro niveles combinados | Por nivel: s_r, s_d de las tres curvas y u(b̂) (§5) |
| 1 | `H5!T17`, `R102`, `T102` | 0,92 % tecleado y desvinculado de `T91` | Eliminar hasta que se documente. Usar la resolución `=I18/SQRT(12)` en nmol/mol |
| 1 | `H5!T100:T103` | Filas relativas almacenadas o con divisor /200, sin sensibilidades de dilución | Reconstruir desde `T14` (cilindro 1,5 %), `T16` (gas 0,42 %) y `T15` (aire 0,54 %), una sola división por k y una conversión %→fracción. c = 0,980199; k de certificados = 2, SUPUESTO (§5bis A.4). `T101` ya contiene 0,0027 estándar relativo: no dividir otra vez |
| 1 | `H5!N15:T16` | Duda de asignación gas/aire (D6) | Rótulos confirmados: `N15` aire → `T15` = 0,54 %; `N16` gas → `T16` = 0,42 %. Son incertidumbres, no caudales medidos. Q_g y Q_a reales: PENDIENTE |
| 1 | `H1!L43:M52`, `L80:M89`, `L117:M126` | Riesgo de mezclar filas intercaladas o de usar H3/H4 otra vez | Solo estos 30 pares de span para A; errores con signo `=M43-L43`, análogos. No usar un rango continuo entre 43 y 126 |
| 1 | `H5!I18`, `H1!T15`, `H1!T14` | La celda equivalente de resolución no es T14 en SO2 | q = `H5!I18` = `H1!T15` = 0,01 ppb. `H1!T14` contiene el intervalo «0 - 500», no q. Usar `=H5!I18/SQRT(12)` |
| 1 | H3 completa; `H4!H38:R47` | Copias de H1 | Repetir los ensayos de repetibilidad y precisión intermedia con datos nuevos y fechados |
| 1 | `H4!I100`, `I101` | Comparan p (`I88`, `I90`) con t crítico (`I89`, `I91`). t = 8,53 y p = 3,5·10⁻⁶ son **significativos** | `=IF(I90<0.05,"Diferencia significativa","No se rechaza H0")` y corregir `H6!B49` |
| 1 | `H6!A59`; `H5!T104` | "0,0244" y "4,88 %"; no declara variante, ν ni alcance de curva | Declarar nivel, u_c, ν_eff, k, U y alcance: A U = 33 nmol/mol para lectura individual; B U ≈ 10 nmol/mol solo como sensibilidad de la recta media; no sumar las dos variantes. No aprobar mientras el analizador no sea estable |
| 2 | `H1!H55`, `H56` | Constantes 200,37 y 200,35 | `=ABS(H53-I53)/H53` (2,415 %) y `=(I54/I53)*100` (0,756 %) |
| 2 | `H1!F55:L55` y análogas | % error guardado como fracción (0,0204) con rótulo "%" | Uniformar: error con signo en nmol/mol y, aparte, % ×100 |
| 2 | `H1!D55`, `D92`, `D129` | #DIV/0! (referencia cero) | Error absoluto en cero |
| 2 | `H1!U46`, `U83`, `U120`; medias en `D53:M53`, `D90:M90`, `D127:M127` | R² como único criterio de aceptación; medias a veces almacenadas | Recalcular desde las diez lecturas; añadir residuos y error por nivel (globales y por curva), cero absoluto, r_max sin cero y u_l observado, con un criterio documentado. No afirmar conformidad EN con cinco niveles |
| 2 | `H4!P75` | F = 0,512 < 1 comparado con el crítico **inferior** 0,315 → "desiguales"; erróneo | p bilateral de `F.TEST` frente a α, o Welch directo |
| 2 | `H4!P101:P102` | p comparado con t crítico (conclusión correcta por azar, p = 0,215) | Igual que `I101` |
| 2 | `H5!T18` | k = 2 fijo; no distingue certificado y cobertura final | Cobertura A: `=T.INV.2T(0.05,INT(nu_eff))`; guardar por separado k de cada certificado. Con ν_eff = 4,735883, usar 4 y k = 2,776445 |
| 2 | `H1!D43:M52`, `D80:M89`, `D117:M126` | No existe cálculo global de 150 pares ni incertidumbre de parámetros | Apilar pares D/E, F/G, H/I, J/K, L/M y crear la columna de nivel nominal en la copia (§5bis B.1); `SLOPE`, `INTERCEPT`, `STEYX`, `DEVSQ`, covarianza |
| 2 | `H1!T39:U43`, `T76:U80`, `T113:U117`; `T44:T46`, `T81:T83`, `T118:T120` | Regresiones existentes sobre cinco medias; no son el ajuste global ni su s_res | Conservar como diagnóstico por curva, recalcular medias desde lecturas y separar OLS de 50/150 pares. No usar el s de cinco medias para inferir n=150 |
| 3 | `H2!L59:N60` | ppm sin conversión | ×1000: 2s₀ = 0,029 nmol/mol. No sumar el LD al presupuesto |

---

## 5. Presupuesto modelo con los datos disponibles

**Variante A adoptada provisionalmente. Alcance:** lectura individual a 400 nmol/mol en banco en una ocasión nueva; tres ocasiones **no consecutivas**, en el orden del libro (05/04, 06/02 y 07/02/2024). Datos: `H1!L43:M52`, `L80:M89` y `L117:M126`. Se mantiene A porque conserva la dispersión predictiva entre ocasiones; la incertidumbre GUM de la recta media de B no cubre por sí sola una lectura nueva. La adopción predictiva y los supuestos requieren aprobación del responsable; no se aprueba el método con este analizador inestable.

| Dato (recalculado) | Curva 1 (05/04) | Curva 2 (06/02) | Curva 3 (07/02) |
|---|---:|---:|---:|
| X_ref medio | 400,221 | 400,175 | 399,546 |
| Ī analizador | 399,728 | 417,946 | 404,191 |
| s(I) por lectura | 4,101 | 4,787 | 1,763 |
| E = Ī − X | −0,493 | +17,771 | +4,645 |

Resultados derivados: s_r agrupada = 3,779 (ν = 27); s_E agrupada = 3,798; s_m = 9,419; s_d = 9,342 (ν = 2); b̂ = +7,31; X̄ = 399,98 nmol/mol.

**Supuestos**

- **S1 — SUPUESTO:** cilindro, U = 1,5 %, k = 2 (`H5!T14`); MFC, 0,42 % y 0,54 % con k = 2 (`T16`, `T15`), como incertidumbre relativa del caudal. Resulta u_rel,ref = 0,822 %, es decir, 3,29 nmol/mol.
- **S2 — exclusión provisional, no valor nulo:** el 0,92 % se excluye por no tener origen. No se ha demostrado que sea nulo.
- **S3 — SUPUESTO:** lecturas independientes, sin autocorrelación demostrada.
- **S4 — SUPUESTO:** las tres ocasiones representan la variación del periodo; cronología y ajustes no conciliados.
- **S5 — SUPUESTO:** ν = ∞ para las componentes Tipo B y normalidad suficiente para la aproximación t.
- **S6 — SUPUESTO:** s_d² + s_m²/3 se interpreta como variación de ocasión nueva + incertidumbre de la media de tres ocasiones; independencia de los efectos de referencia/caudal y cuantización residual. Ver control de dependencias en §5bis A.7.

| Fuente | Valor y origen | Tipo / distribución | Divisor | u(x_i) nmol/mol | c_i | \|c_i\|·u | % var. | ν |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Repetibilidad (1 lectura) | s_r agrupada | A, normal | 1 | 3,779 | 1 | 3,779 | 10,1 | 27 |
| Variación entre ocasiones | s_d (ANOVA) | A, normal | 1 | 9,342 | 1 | 9,342 | 61,5 | 2 |
| Referencia: cilindro + dilución (parte de u(b̂)) | 0,822 % × 399,98 (S1) | B, normal | 2 (en cada U) | 3,286 | −1 | 3,286 | 7,6 | ∞ |
| Estimación del sesgo b̂ (parte estadística) | s_m/√3 | A, normal | √3 | 5,438 | −1 | 5,438 | 20,8 | 2 |
| Resolución | q = 0,01 | B, rectangular | √12 | 0,0029 | 1 | 0,0029 | 0,0 | ∞ |

Las dos filas marcadas «parte de u(b̂)» descomponen una sola u²(b̂) = u_ref² + s_m²/3 (c = −1 por −b̂); no se añade otra fila u(b̂).

- **u_c** = √141,914990 = 11,912808 → **11,9 nmol/mol**.
- **ν_eff = 4,74** (sin redondear: 4,735883); ν_eff′ = ⌊ν_eff⌋ = **4**.
- **k** = t₀,₉₇₅(4) = **2,776445**, cobertura aproximada 95 %.
- **U = 33 nmol/mol (8,3 % a 400 nmol/mol)**; sin redondear 33,075257 nmol/mol (8,268814 %).

**Sesgo:** b̂ = +7,307667 nmol/mol, u(b̂) = 6,353567 nmol/mol y |b̂|/u(b̂) = 1,150168 < 2. Se adopta **b_apl = 0**, conservando u(b̂), según la regla de §2.4. No es significativo por la gran dispersión y los pocos días, no porque el analizador esté ajustado. El anterior «u_c′ = 14,0 sin corrección» era √(u_c²+b̂²), un indicador RMS, **no** la incertidumbre GUM adoptada; no se añade b̂² como nueva varianza.

**Lectura del resultado**

- El analizador de SO2, tal como estaba en esos ensayos, **no permite una incertidumbre competitiva**. La variante A da 8,3 %, aproximadamente 1,7 veces el 4,88 % del libro, que ignora las curvas 2 y 3 en su Tipo A. Esta comparación no valida ninguno de los presupuestos como incertidumbre de campo.
- Con el analizador estabilizado (s_r ≈ 1,8 y s_d ≈ 1, como en la curva 3) y más días, la referencia (0,82 %) sería la contribución dominante, y U se acercaría a ≈2 % (la referencia sola ya fija U ≈ 1,6 % con k ≈ 2; estimación orientativa, **no un resultado**).
- **Fuera del presupuesto (no nulos):** extinción por H2O, aromáticos, NO, adsorción en la línea, deriva entre verificaciones, aire cero y promediación horaria.


### 5.1 Curva y variante B: sensibilidad, no reemplazo de A

| Componente B a t₀ = 400 | u (nmol/mol) | Tipo / ν | % de varianza B |
|---|---:|---|---:|
| Curva = max(u_G[y(400)]; u_l) = max(1,183176; 3,872483) | 3,872483 | B, rectangular / ∞, domina u_l | 58,139 |
| Referencia (la misma de A) | 3,285963 | B, normal / ∞, S1 | 41,861 |
| Resolución | 0,002887 | B, rectangular / ∞ | 0,000032 |

**Sensibilidad B:** u_c,B = 5,078749 nmol/mol; ν_eff,B = ∞ bajo S5; k_B = z₀,₉₇₅ = 1,959964; **U_B ≈ 10 nmol/mol (2,5 %; 9,954164 sin redondear)**. No se suman s_r, s_d ni u(b̂), ni se suma u_G con u_l. En B entra **u_l**; en A **no entra ningún término de curva**. u_l supera la incertidumbre de la recta, pero B reduce la dispersión al estimar una media ajustada: no acredita una mejora ni cubre por sí sola variabilidad de una lectura en una ocasión nueva. Si se rechaza S6, se reformula el modelo predictivo y se valida B para el mensurando pertinente; no se cambia a B solo para obtener U menor.

---

## 5bis. Memoria de cálculo

**Lectura y precisión.** Recálculo con Python aislado (`python -I`) y biblioteca estándar: `zipfile`, `xml.etree.ElementTree`, `statistics`, `math`, `csv`. Se resolvieron `xl/workbook.xml` y `xl/_rels/workbook.xml.rels`, se leyeron `<f>` y `<v>` de cada hoja y `xl/sharedStrings.xml`. El libro no se modificó. Las fórmulas almacenadas se transcriben como evidencia, pero los resultados siguientes se calculan desde las lecturas con precisión completa; cifras intermedias mostradas con al menos tres decimales. En fórmulas y tablas largas se usa punto decimal para facilitar la reproducción; no redondear entradas en Excel.

**Diccionario de hojas y fórmulas Excel.** H1 = `'1. LIN, CURV DE CAL Y SENSI'`; H2 = `'2. LIMITES'`; H3 = `'3. PRECI. (REPETI), EXA Y VER'`; H4 = `'4. PRECI. (PRECI INTERME)'`; H5 = `'5. INCERTIDUMBRE'`; H6 = `'6. INFORME'`. En las fórmulas abreviadas siguientes sustituir `H1!`…`H6!` por el nombre entre comillas simples correspondiente. Funciones Excel en inglés, punto decimal y coma como separador de argumentos (misma convención en los cuatro planes); en Excel en español usar `;` y los nombres de función locales. Los nombres simbólicos definidos a continuación son **nombres propuestos para la copia de trabajo**, no celdas ya existentes en el libro. Para Excel sin matrices dinámicas, copiar a columnas continuas exactamente los pares indicados, conservando día y nivel, y aplicar las mismas fórmulas.

### A.1 Entradas verificadas y estructura real

1. **Entradas.** Fechas `H1!U36` = 45387, `U73` = 45328 y `U110` = 45329 (seriales Excel). Span: L/M en filas 43–52, 80–89 y 117–126. La tabla siguiente contiene los **150 pares completos**, en orden de fila dentro de cada vector; X = salida del calibrador (ppb), y = respuesta (ppb). Valores mostrados a seis decimales; los originales conservan todos sus dígitos. En cada curva, los cinco pares de columnas son D/E, F/G, H/I, J/K y L/M; los rótulos de nivel están en `D41:L41`, `D78:L78`, `D115:L115` (columnas alternas).

| Curva | Nivel nominal | Rango X / rango y en H1 | X, 10 valores (ppb) | y, 10 valores (ppb) |
|---:|---:|---|---|---|
| 1 | 0 | `D43:D52` / `E43:E52` | 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000 | 0.510000; 0.920000; 0.860000; 0.430000; 0.920000; 0.840000; 0.880000; 0.920000; 1.010000; 0.780000 |
| 1 | 100 | `F43:F52` / `G43:G52` | 100.110831; 100.612365; 100.612365; 100.612365; 100.110831; 100.110831; 100.110831; 100.110831; 100.110831; 100.300422 | 99.370000; 98.370000; 96.570000; 95.330000; 98.670000; 99.190000; 99.710000; 96.130000; 99.780000; 99.250000 |
| 1 | 200 | `H43:H52` / `I43:I52` | 200.307846; 200.679218; 200.213319; 200.305601; 200.258337; 200.211074; 200.163811; 200.116547; 200.069284; 200.590000 | 203.790000; 206.240000; 207.150000; 207.170000; 202.840000; 203.430000; 206.410000; 205.090000; 204.620000; 204.540000 |
| 1 | 300 | `J43:J52` / `K43:K52` | 300.807907; 301.066872; 300.807907; 301.066872; 300.807907; 301.066872; 300.807907; 301.066872; 300.807907; 301.066872 | 308.410000; 315.420000; 314.360000; 309.950000; 312.360000; 316.520000; 308.910000; 306.820000; 307.140000; 309.360000 |
| 1 | 400 | `L43:L52` / `M43:M52` | 400.180000; 400.180000; 400.230000; 400.270000; 400.310000; 400.270000; 400.180000; 400.230000; 400.180000; 400.180000 | 394.590000; 398.050000; 394.260000; 407.260000; 403.280000; 402.410000; 402.510000; 398.460000; 397.270000; 399.190000 |
| 2 | 0 | `D80:D89` / `E80:E89` | 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000 | 0.650000; 1.040000; 1.202412; 2.090649; 1.170635; 0.698097; 2.137190; 1.497293; 1.824114; 2.793723 |
| 2 | 100 | `F80:F89` / `G80:G89` | 100.040000; 101.010000; 100.040000; 101.010000; 100.040000; 101.010000; 100.040000; 101.010000; 100.040000; 101.010000 | 108.980883; 119.171042; 110.693269; 112.606939; 115.981347; 104.802464; 106.664021; 119.593227; 120.698299; 117.524664 |
| 2 | 200 | `H80:H89` / `I80:I89` | 200.140000; 200.080000; 200.080000; 200.080000; 200.140000; 200.104000; 200.100000; 200.100000; 200.100000; 200.100000 | 224.700000; 225.560000; 226.670000; 205.790000; 214.340000; 215.420000; 222.460000; 209.160000; 212.290000; 220.310000 |
| 2 | 300 | `J80:J89` / `K80:K89` | 301.220000; 301.490000; 301.710000; 301.490000; 301.220000; 301.220000; 301.710000; 301.490000; 301.710000; 301.490000 | 328.330000; 312.620000; 323.060000; 336.630000; 321.090000; 335.330000; 337.360000; 327.440000; 328.550000; 330.550000 |
| 2 | 400 | `L80:L89` / `M80:M89` | 400.150000; 400.230000; 400.230000; 400.150000; 400.150000; 400.150000; 400.080000; 400.230000; 400.150000; 400.230000 | 422.150000; 420.120000; 412.380000; 417.110000; 412.060000; 421.780000; 426.680000; 417.570000; 412.980000; 416.630000 |
| 3 | 0 | `D117:D126` / `E117:E126` | 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000; 0.000000 | 0.460000; 1.330000; 1.140000; 0.810000; 0.550000; 0.780000; 1.220000; 0.460000; 0.580000; 0.710000 |
| 3 | 100 | `F117:F126` / `G117:G126` | 99.970000; 99.990000; 99.990000; 99.990000; 99.970000; 99.990000; 99.990000; 99.990000; 99.970000; 99.990000 | 97.535700; 103.580000; 105.910000; 108.410000; 109.160000; 99.840000; 105.120000; 101.270000; 103.470000; 106.510000 |
| 3 | 200 | `H117:H126` / `I117:I126` | 200.890000; 200.610000; 200.610000; 200.610000; 200.740000; 200.330000; 200.330000; 200.480000; 200.280000; 200.190000 | 202.630000; 200.480000; 201.520000; 199.970000; 203.490000; 199.450000; 199.540000; 199.470000; 199.390000; 199.670000 |
| 3 | 300 | `J117:J126` / `K117:K126` | 299.980000; 299.970000; 300.120000; 300.510000; 299.980000; 299.970000; 300.120000; 299.980000; 299.970000; 300.120000 | 306.890000; 308.400000; 312.620000; 303.410000; 305.430000; 309.450000; 305.840000; 307.010000; 302.640000; 301.140000 |
| 3 | 400 | `L117:L126` / `M117:M126` | 399.630000; 399.350000; 399.460000; 399.630000; 399.350000; 399.460000; 399.630000; 399.350000; 399.460000; 400.140000 | 405.560000; 406.920000; 404.330000; 402.550000; 403.230000; 405.330000; 401.770000; 403.470000; 406.280000; 402.470000 |

2. **Fórmula.** n_span = Σ_k n_k; n_curva = niveles × lecturas; n = curvas × niveles × lecturas. Fecha = 30/12/1899 + serial Excel (fechas posteriores a 1900).
3. **Sustitución.** n_span = 10+10+10; n_curva = 5×10; n = 3×5×10. Las fechas son 05/04/2024, 06/02/2024 y 07/02/2024, respectivamente.
4. **Resultado.** 30 pares de span, 50 por curva, **150 pares y cinco niveles**. No son tres días consecutivos: la curva 1 es posterior a las otras. No usar `L43:M126` continuo: incluye otros bloques y resultados, ni incorporar H3/H4 como réplicas nuevas.
5. **Excel.** `=COUNT(H1!M43:M52,H1!M80:M89,H1!M117:M126)` → 30; `=COUNT(x)` → 150 una vez apilado (§B.1); `=TEXT(H1!U36,"dd/mm/yyyy")`, análogas para U73/U110.

### A.2 Repetibilidad agrupada de una indicación

1. **Entradas.** Los tres vectores y de span de A.1: `H1!M43:M52`, `M80:M89`, `M117:M126`, diez valores cada uno. Sus medias son 399.728, 417.946 y 404.191 ppb (tabla §5).
2. **Fórmula.** Para cada k: s_k = √[Σ_j(I_kj−Ī_k)²/9]; s_r² = Σ_k 9s_k²/27, ν = 3(10−1).
3. **Sustitución y 4. resultado intermedio.**

| Curva | Σ(I−Ī)² (ppb²) | s_k = √[suma/9] (nmol/mol) |
|---:|---:|---:|
| 1 | 151.333160 | 4.100584782 |
| 2 | 206.240840 | 4.787029234 |
| 3 | 27.961490 | 1.762620839 |

s_r = √[(151.333160+206.240840+27.961490)/27] = **3.778768612 nmol/mol**; s_r² = 14.279092222 (nmol/mol)²; **ν = 27**. Es una lectura, no s_r/√30.
5. **Excel.** Por curva: `=STDEV.S(H1!M43:M52)` y análogas. Definir `s_r = SQRT((DEVSQ(H1!M43:M52)+DEVSQ(H1!M80:M89)+DEVSQ(H1!M117:M126))/27)`.

### A.3 Errores con signo, ANOVA entre ocasiones y sesgo estimado

1. **Entradas.** Los 30 pares L/M de A.1. Ejemplo: `L43` = 400.180 y `M43` = 394.590 ppb; `L80` = 400.150 y `M80` = 422.150; `L117` = 399.630 y `M117` = 405.560. Los errores calculados de cada pareja son:

| j | E_1j (ppb) | E_2j (ppb) | E_3j (ppb) |
|---:|---:|---:|---:|
| 1 | -5.590 | +22.000 | +5.930 |
| 2 | -2.130 | +19.890 | +7.570 |
| 3 | -5.970 | +12.150 | +4.870 |
| 4 | +6.990 | +16.960 | +2.920 |
| 5 | +2.970 | +11.910 | +3.880 |
| 6 | +2.140 | +21.630 | +5.870 |
| 7 | +2.330 | +26.600 | +2.140 |
| 8 | -1.770 | +17.340 | +4.120 |
| 9 | -2.910 | +12.830 | +6.820 |
| 10 | -0.990 | +16.400 | +2.330 |

2. **Fórmulas.** E_kj = I_kj−X_kj; Ē_k = ΣE_kj/10; b̂ = ΣĒ_k/3. s_E² = Σ_kΣ_j(E_kj−Ē_k)²/27; s_m² = Σ_k(Ē_k−b̂)²/2; s_d² = max(0; s_m²−s_E²/10).
3. **Sustitución.** E_11 = 394.590−400.180 = −5.590; E_21 = 422.150−400.150 = +22.000; E_31 = 405.560−399.630 = +5.930 nmol/mol. Las medias son (−4.930/10; 177.710/10; 46.450/10) = (−0.493; 17.771; 4.645). b̂ = (−0.493+17.771+4.645)/3 = 7.307666667.

s_E² = (149.266010+208.301290+31.959450)/27 = 14.426916667.

s_m² = [(−0.493−7.307666667)²+(17.771−7.307666667)²+(4.645−7.307666667)²]/2 = 88.710769333.

s_d² = max(0; 88.710769333−14.426916667/10) = 87.268077667 (nmol/mol)².
4. **Resultado.** s_E = 3.798278119, s_m = 9.418639463, s_d = **9.341738471 nmol/mol**; ν(s_m) = ν(s_d) = 2 (este último aproximado). La varianza entre ocasiones es positiva; si fuese negativa se tomaría s_d = 0 y se declararía estimación por debajo de cero, no ausencia demostrada del efecto. X̄_span = (400.221+400.175+399.546)/3 = **399.980666667 nmol/mol**.
5. **Excel.** Definir matrices `e_1 = H1!M43:M52-H1!L43:L52`, `e_2 = H1!M80:M89-H1!L80:L89`, `e_3 = H1!M117:M126-H1!L117:L126`. Después: `e_media_1 = AVERAGE(e_1)` y análogas; `sesgo = AVERAGE(e_media_1,e_media_2,e_media_3)`; `s_E = SQRT((DEVSQ(e_1)+DEVSQ(e_2)+DEVSQ(e_3))/27)`; `s_m = STDEV.S(e_media_1,e_media_2,e_media_3)`; `s_d = SQRT(MAX(0,s_m^2-s_E^2/10))`; `x_span = AVERAGE(H1!L43:L52,H1!L80:L89,H1!L117:L126)`. Alternativa sin matrices: columnas auxiliares con `=H1!M43-H1!L43`, copiar diez filas por ocasión.

### A.4 Incertidumbre de referencia: cilindro y dilución

1. **Entradas.** `H5!T13` = 20.2 ppm (coincide con `H1!T13` y `N23`); `H5!N14` rotula incertidumbre expandida de cilindro y `T14` = 1.5 %. **Asignación D6 confirmada en rótulos:** `N16` «salida de gas» → `T16` = 0.42 %; `N15` «salida de aire» → `T15` = 0.54 %. **No son valores de Q_g o Q_a.** `T18` = 2 es el factor general del libro, no prueba del k de cada certificado. **SUPUESTO S1:** k_cil = k_g = k_a = 2 y porcentajes relativos al caudal, fuentes independientes. PENDIENTE: certificados, caudales reales, bases de referencia y sus correlaciones. X̄_span = 399.980666667 ppb, calculado de A.3.
2. **Fórmula.** C_cil = 1000·C_cil,ppm; c = 1−X̄_span/C_cil. Para X = C_cilQ_g/(Q_g+Q_a), sensibilidades relativas 1, +c, −c. u_rel,ref = √[(U_cil/(100k_cil))²+(cU_g/(100k_g))²+(cU_a/(100k_a))²]; u_ref = X̄_span·u_rel,ref. Se propaga una incertidumbre común de referencia, **no** se divide por √30.
3. **Sustitución.** C_cil = 20.2×1000 = 20200.000 ppb; c = 1−399.980666667/20200.000 = 0.980198976898.

u_rel,ref = √[(1.5/(100×2))²+(0.980198976898×0.42/(100×2))²+(0.980198976898×0.54/(100×2))²] = 0.008215305436.

u_ref = 399.980666667×0.008215305436 = 3.285963345 nmol/mol.
4. **Resultado.** u_rel,ref = **0.821530544 %**, u_ref = **3.285963345 nmol/mol**, ν = ∞ bajo S5. `H5!T17` = 0.92 % queda excluido, no supuesto cero. En particular, `T101` = 0.0027 ya es 0.54/(100×2): no se divide otra vez por 2; se reconstruye desde T15 con la sensibilidad correspondiente.
5. **Excel.** Definir `k_cil`, `k_g`, `k_a` = 2 (SUPUESTO, separados del k final); `c_dil = 1-x_span/(1000*H5!T13)`; `u_ref = x_span*SQRT((H5!T14/(100*k_cil))^2+(c_dil*H5!T16/(100*k_g))^2+(c_dil*H5!T15/(100*k_a))^2)`. Usar solo **un k** por U; /100 convierte porcentaje a fracción, no es otro factor de cobertura.

### A.5 Resolución

1. **Entradas.** `H5!I18` = 0.01 ppb, coincide con `H1!T15` = 0.01. `H1!T14` es el intervalo «0 - 500», no la resolución.
2. **Fórmula.** u_q = q/√12, rectangular de ancho q, sensibilidad 1.
3. **Sustitución.** u_q = 0.010/√12.
4. **Resultado.** **u_q = 0.002886751346 nmol/mol**, ν = ∞. No √6, no división por 400 para una contribución absoluta. Suponer cuantización independiente del ruido ya observado es S6; si el redondeo está completamente incluido en la dispersión, depurar ese solapamiento. Su efecto numérico aquí es despreciable, no una justificación universal para duplicarlo.
5. **Excel.** `u_q = H5!I18/SQRT(12)` (equivalente usando H1!T15).

### A.6 Incertidumbre del sesgo y decisión de corrección

1. **Entradas.** A.3 (los 30 pares L/M): b̂ = 7.307666667, s_m² = 88.710769333; A.4 (`H5!T13:T16`): u_ref = 3.285963345 nmol/mol.
2. **Fórmula.** u(b̂) = √[u_ref²+s_m²/3]; R_b = |b̂|/u(b̂). Aplicar b_apl = b̂ si R_b > 2; en caso contrario b_apl = 0 conservando u(b̂).
3. **Sustitución.** u(b̂) = √[(3.285963345)²+88.710769333/3] = 6.353566837; R_b = |7.307666667|/6.353566837 = 1.150167592.
4. **Resultado.** u(b̂) = **6.353566837 nmol/mol**; R_b < 2 → **b_apl = 0 nmol/mol**. El componente de estimación de media es s_m/√3 = 5.437854029 nmol/mol, ν = 2. No se concluye ausencia de sesgo: u(b̂) es grande.
5. **Excel.** `u_sesgo = SQRT(u_ref^2+s_m^2/3)`; `razon_sesgo = ABS(sesgo)/u_sesgo`; `b_apl = IF(ABS(sesgo)>2*u_sesgo,sesgo,0)`; resultado con corrección `=I-b_apl`, donde I es la lectura individual a informar, no un nuevo dato supuesto. **PENDIENTE: I de una muestra a informar**; aquí se calcula la incertidumbre al nivel de reporte, no se inventa un resultado C de muestra.

### A.7 Combinación A y control del doble conteo (D8)

1. **Entradas.** A.2 s_r = 3.778768612; A.3 s_d = 9.341738471; A.6 u_sesgo = 6.353566837; A.5 u_q = 0.002886751346, todos nmol/mol, procedentes de los rangos y celdas ya listados.
2. **Fórmula.** u_c,A² = s_r²+s_d²+u_sesgo²+u_q² = s_r²+s_d²+u_ref²+s_m²/3+u_q².
3. **Sustitución.** u_c,A = √[14.279092222+87.268077667+10.797555105+29.570256444+0.000008333333].
4. **Resultado.** Varianza = **141.914989772 (nmol/mol)²**; **u_c,A = 11.912807804 nmol/mol**. Las fracciones de varianza de estas cinco fuentes son 10.061722, 61.493206, 7.608467, 20.836598 y 0.000005872 %, respectivamente.

**Dependencias y alcance:** s_E contiene ruido de indicación y variación de X; no se añade como otra fila de repetibilidad. Solo se usa en s_d² = s_m²−s_E²/10. La s_m²/3 estima incertidumbre de la media de tres ocasiones e incluye s_d²/3; sumarla a s_d² se acepta aquí **solo** como predicción de una ocasión nueva más estimación de su centro. No se ha demostrado independencia exacta entre estimadores: ANOVA y Welch–Satterthwaite son aproximaciones bajo S3–S6. La referencia común se suma una sola vez (no en una fila más u_sesgo completo); la tabla §5 separa u_ref y s_m/√3. Si no se aprueba esta interpretación, no se declara cerrado A: reformular y validar el mensurando de B o un modelo predictivo jerárquico. **Nunca** añadir s_res, u_G o u_l a esta A para el mismo efecto de curva.
5. **Excel.** `u_total_A = SQRT(s_r^2+s_d^2+u_sesgo^2+u_q^2)`. Para cada porcentaje de varianza: `=100*componente^2/u_total_A^2`, sin añadir u_ref otra vez si se utiliza u_sesgo.

### A.8 Grados de libertad, cobertura y expansión

1. **Entradas.** Contribuciones desagregadas del presupuesto (independencia de efectos supuesta; estimadores no exactamente independientes): (s_r,27) = (3.778768612,27), (s_d,2) = (9.341738471,2), (u_ref,∞) = (3.285963345,∞), (s_m/√3,2) = (5.437854029,2), (u_q,∞) = (0.002886751346,∞); u_A² = 141.914989772. Los ν son asignaciones del modelo, no celdas del libro.
2. **Fórmula.** ν_eff = u_A⁴/[s_r⁴/27+s_d⁴/2+(s_m/√3)⁴/2]; ν_eff′ = floor(ν_eff); k = t₀,₉₇₅(ν_eff′); U_A = k·u_A. Las componentes con ν = ∞ aportan 0 al denominador.
3. **Sustitución.** Denominador = 7.551573137+3807.858689818+437.200033095 = 4252.610296049 (nmol/mol)⁴. ν_eff = (141.914989772)²/4252.610296049 = 4.735882886; ν_eff′ = 4. k = t₀,₉₇₅(4) = 2.776445105198; U_A = 2.776445105198×11.912807804 = 33.075256916.
4. **Resultado.** **ν_eff = 4.74; ν_eff′ = 4; k = 2.776445; U_A = 33.075 → 33 nmol/mol (8.3 % de 400)**. k es el cuantil t de ⌊ν_eff⌋, no de ν redondeado al entero más próximo. La combinación y la cobertura siguen condicionadas por los supuestos de distribución y estabilidad.
5. **Excel.** `nu_eff = u_total_A^4/(s_r^4/27+s_d^4/2+(s_m/SQRT(3))^4/2)`; `k_A = T.INV.2T(0.05,INT(nu_eff))`; `U_expandida_A = k_A*u_total_A`; `=100*U_expandida_A/400`. No aplicar al resultado el k de certificado almacenado en T18.

### A.9 Cuadre con §5 y cambios de presentación

1. **Entradas.** Resultados A.7/A.8 y tabla de §5: componentes a tres decimales (resolución 0.0029), u_c a tres, ν_eff a dos, k a seis y U a un decimal.
2. **Fórmula.** Valor publicado = redondeo del resultado sin redondeos intermedios; Δ = valor publicado − valor recalculado al mismo número de decimales.
3. **Sustitución.** ROUND(11.912807804;3) = 11.913; ROUND(4.735882886;2) = 4.74; ROUND(2.776445105198;6) = 2.776445; ROUND(33.075256916;0) = 33 (dos cifras significativas, misma regla en los cuatro gases).
4. **Resultado.** Δ = 0 en las cuatro magnitudes, a la precisión publicada. Los antiguos 11.9, 4.7, 2.78 y 33 eran redondeos compatibles: **no cambia el presupuesto A**; se aclaran ν sin truncar y la t exacta. Una versión intermedia publicaba U = 33.1 (tres cifras); se vuelve a dos cifras significativas. Se elimina la interpretación de √(u_c²+b̂²) como incertidumbre «sin corrección», por inconsistencia con la regla de sesgo. La referencia se recalculó con c exacto y una sola división por cada k.
5. **Excel.** `=ROUND(u_total_A,3)`, `=ROUND(nu_eff,2)`, `=ROUND(k_A,6)`, `=ROUND(U_expandida_A,0)`. Comprobar contra §5, no recalcular U con los componentes ya redondeados de su tabla.

### B.1 Apilamiento y ajuste OLS de las tres curvas juntas

1. **Entradas.** Los **150 valores X/y de A.1** (no las regresiones T44/T81/T118 sobre medias); nivel_reporte = `H1!T11` = 400 ppb. Para la copia Excel, definir matrices continuas `x`, `y` y `nivel` con este orden: curva 1, niveles 0/100/200/300/400; curva 2, mismo orden; curva 3, mismo orden; diez filas por nivel. Las columnas de referencia originales son D/F/H/J/L, las de respuesta E/G/I/K/M. La columna `nivel` es nueva y contiene el nominal repetido diez veces, **no X redondeado**.
2. **Fórmulas.** n = COUNT(x); X̄ = ΣX/n; ȳ = Σy/n; Sxx = ΣX²−nX̄²; Sxy = Σ(X−X̄)(y−ȳ); b = Sxy/Sxx; a = ȳ−bX̄; SSE = Σ[y−(a+bX)]²; s_res = √[SSE/(n−2)].
3. **Sustitución.** n = 150; ΣX = 30041.165437044, Σy = 31096.385966155; X̄ = 200.274436246957, ȳ = 207.309239774370. ΣX² = 9019669.973444024; Sxx = 9019669.973444024−150×(200.274436246957)² = 3003192.501338565; Sxy = 3068720.042480039 (nmol/mol)².

b = 3068720.042480039/3003192.501338565 = 1.021819294338; a = 207.309239774370−1.021819294338×200.274436246957 = 2.664956654491 nmol/mol. SSE = 10385.625935102 (nmol/mol)²; s_res = √[10385.625935102/(150−2)].
4. **Resultado.** **y = 2.664956654 + 1.021819294338·X**; **s_res = 8.376941459 nmol/mol**, ν = 148. Ejemplo del primer par: X = `H1!D43` = 0.000, y = `E43` = 0.510 → e = 0.510−(2.664956654+1.021819294338×0) = -2.154956654 nmol/mol. Este s_res contiene dispersión, cambios entre ocasiones y falta de ajuste; no es s_r de span.
5. **Excel.** Apilar X con:

```excel
=VSTACK(H1!D43:D52,H1!F43:F52,H1!H43:H52,H1!J43:J52,H1!L43:L52,
        H1!D80:D89,H1!F80:F89,H1!H80:H89,H1!J80:J89,H1!L80:L89,
        H1!D117:D126,H1!F117:F126,H1!H117:H126,H1!J117:J126,H1!L117:L126)
```

Para y, sustituir D/F/H/J/L por E/G/I/K/M, respectivamente. Volcar cada apilamiento en una columna nueva de la copia y nombrar los **rangos físicos resultantes** `x`, `y` (incluido todo el rango derramado), no directamente la expresión VSTACK, para que AVERAGEIFS acepte rangos. Definir el rango físico `nivel` como los 15 bloques nominales indicados. `n_pares = COUNT(x)`; `x_media = AVERAGE(x)`; `y_media = AVERAGE(y)`; `s_xx = DEVSQ(x)`; `s_xy = SUMPRODUCT(x-x_media,y-y_media)`; `b_fit = SLOPE(y,x)`; `a_fit = INTERCEPT(y,x)`; `s_res = STEYX(y,x)`; SSE: `=SUMPRODUCT((y-(a_fit+b_fit*x))^2)`. **No reemplazar la referencia por el nominal.**

### B.2 Incertidumbres de parámetros y correlación

1. **Entradas.** B.1: n = 150, X̄ = 200.274436246957, ΣX² = 9019669.973444024, Sxx = 3003192.501338565, s_res = 8.376941459157. Origen: las matrices de A.1.
2. **Fórmulas.** u(b) = s_res/√Sxx; u(a) = s_res√[ΣX²/(nSxx)]; r_ab = −X̄√n/√ΣX²; cov(a,b) = r_ab·u(a)·u(b) = −X̄s_res²/Sxx.
3. **Sustitución.** u(b) = 8.376941459157/√3003192.501338565; u(a) = 8.376941459157√[9019669.973444024/(150×3003192.501338565)]; r_ab = −200.274436246957√150/√9019669.973444024.
4. **Resultado.** **u(a) = 1.185341771043 nmol/mol; u(b) = 0.004833858074 (adimensional); r_ab = -0.816724951660**; cov(a,b) = -0.004679649303599 nmol/mol (intercepto × pendiente). Al centrar X, u(a_centrado) = 8.376941459157/√150 = 0.683974406003 nmol/mol y r(a_centrado,b) = 0; u(b) no cambia.
5. **Excel.** `u_b = s_res/SQRT(s_xx)`; `u_a = s_res*SQRT(SUMSQ(x)/(n_pares*s_xx))`; `r_ab = -x_media*SQRT(n_pares)/SQRT(SUMSQ(x))`; `cov_ab = r_ab*u_a*u_b`. Centrado: `=s_res/SQRT(n_pares)`; la correlación de los parámetros centrados es 0 por la identidad Σ(X−X̄)=0 (no confundir con CORREL(x,y)).

### B.3 Incertidumbre de la recta media en t₀ = 400

1. **Entradas.** `H1!T11` = 400 ppb; matrices de B.1 y u(a), u(b), r_ab de B.2. n = 150, X̄ = 200.274436246957, Sxx = 3003192.501338565, s_res = 8.376941459157.
2. **Fórmulas.** Forma centrada: u_G = s_res√[1/n+(t₀−X̄)²/Sxx]. Forma con covarianza: u_G,cov = √[u(a)²+t₀²u(b)²+2t₀cov(a,b)].
3. **Sustitución.** Centrada: 8.376941459157√[1/150+(400.000−200.274436246957)²/3003192.501338565]. Con covarianza: √[(1.185341771043)²+400²×(0.004833858074)²+2×400×(-0.004679649303599)]. El término cruzado es **-3.743719442879 (nmol/mol)²**, no cero con origen X=0.
4. **Resultado.** Centrada = **1.183175849961 nmol/mol**; covarianza = **1.183175849961 nmol/mol**; diferencia calculada sin redondeos = **4.441e-16 nmol/mol < 10⁻⁹**. La respuesta ajustada es ŷ(400) = 2.664956654491+1.021819294338×400 = 411.392674390 nmol/mol; no se confunde con la indicación de una muestra ni se invierte la curva sin otro modelo.
5. **Excel.** `nivel_reporte = H1!T11`; `u_gum = s_res*SQRT(1/n_pares+(nivel_reporte-x_media)^2/s_xx)`; `u_gum_cov = SQRT(u_a^2+nivel_reporte^2*u_b^2+2*nivel_reporte*cov_ab)`; `=ABS(u_gum-u_gum_cov)<1E-9`. Verificación adicional centrada: `=SQRT((s_res/SQRT(n_pares))^2+(nivel_reporte-x_media)^2*u_b^2)`.

### B.4 Falta de ajuste de medias de nivel y término rectangular

1. **Entradas.** Las mismas matrices de 150 pares, nivel nominal de A.1, a = 2.664956654491, b = 1.021819294338 y t₀ = `H1!T11` = 400 ppb. Cada nivel combina 30 observaciones, diez por ocasión.
2. **Fórmulas.** X̄_c = mean(X|nivel=c), ȳ_c = mean(y|nivel=c); ŷ_c = a+bX̄_c; r_c = ȳ_c−ŷ_c. Solo para c≠0, r_c,rel = 100r_c/X̄_c. r_max = max|r_c,rel| para niveles positivos; u_l = (r_max/100)t₀/√3.
3. **Sustitución por nivel y 4. resultados.** Cada fila muestra explícitamente ȳ_c−(a+bX̄_c); las unidades absolutas son nmol/mol. Usar a y b completos de B.1.

| c | n_c | X̄_c | ȳ_c | a+bX̄_c | r_c = ȳ_c−(a+bX̄_c) | 100r_c/X̄_c (%) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 30 | 0.000000000 | 1.040470388 | 2.664956654 | -1.624486267 | No se divide; excluido de r_max |
| 100 | 30 | 100.263083528 | 105.329728484 | 105.115709913 | +0.214018571 | +0.213457001 |
| 200 | 30 | 200.300301225 | 207.786333333 | 207.335669108 | +0.450664225 | +0.224994282 |
| 300 | 30 | 300.828129815 | 315.101333333 | 310.056943980 | +5.044389354 | +1.676834330 |
| 400 | 30 | 399.980666667 | 407.288333333 | 411.372919217 | -4.084585883 | -1.021195829 |

Ejemplo, 300: r_300 = 315.101333333−(2.664956654491+1.021819294338×300.828129815) = 5.044389354 nmol/mol; r_300,rel = 100×5.044389354/300.828129815 = 1.676834330 %.

r_max = max(0.213457001; 0.224994282; 1.676834330; 1.021195829) = **1.676834330 %**.

u_l = (1.676834330/100)×400.000/√3 = **3.872483006 nmol/mol**. u_l > u_G = 1.183175850, por lo que domina el término de curva B, pero no representa por sí solo la variación entre ocasiones. El residuo de cero es **-1.624486267 nmol/mol** y nunca se expresa en porcentaje.
5. **Excel.** Para cada `nivel_c` (nombre propuesto con valor 0, 100, 200, 300 o 400): `x_c = AVERAGEIFS(x,nivel,nivel_c)`; `y_c = AVERAGEIFS(y,nivel,nivel_c)`; `res_c = y_c-(a_fit+b_fit*x_c)`; `res_rel_c = IF(nivel_c=0,NA(),100*res_c/x_c)`. Definir los cuatro valores positivos `res_rel_100`, `res_rel_200`, `res_rel_300`, `res_rel_400`; `r_max = MAX(ABS(res_rel_100),ABS(res_rel_200),ABS(res_rel_300),ABS(res_rel_400))`; `u_lineal = (r_max/100)*nivel_reporte/SQRT(3)`.

**Comprobación diagnóstica de la curva 2, sin mezclar ajustes.** Se aplica el mismo algoritmo a sus 50 pares `D80:M89`, no se insertan estos residuos en el r_max global. a₂ = 6.094510955480, b₂ = 1.046039222143. Los coeficientes originales `T81` = 1.046036991 y `T82` = 6.094958261 proceden de cinco medias, de ahí la pequeña diferencia respecto a OLS con 50 referencias ligeramente variables.

| c | X̄₂,c | ȳ₂,c | a₂+b₂X̄₂,c | r₂,c | r₂,c,rel (%) |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.000000000 | 1.510411163 | 6.094510955 | -4.584099792 | No aplicable |
| 100 | 100.525000000 | 113.671615481 | 111.247603761 | +2.424011720 | +2.411352121 |
| 200 | 200.102400000 | 217.670000000 | 215.409469800 | +2.260530200 | +1.129686700 |
| 300 | 301.475000000 | 328.096000000 | 321.449185451 | +6.646814549 | +2.204764756 |
| 400 | 400.175000000 | 417.946000000 | 424.693256676 | -6.747256676 | -1.686076511 |

Así, por ejemplo, r₂,400 = 417.946000−(6.094510955480+1.046039222143×400.175000) = -6.747256676 nmol/mol. Para la curva 2 sola, r_max,2 = 2.411352121 % (a 100) y u_l,2 = (2.411352121/100)×400/√3 = 5.568779185 nmol/mol. Excel: repetir B.1–B.4 solo con esos cinco bloques de diez filas. **No** sumar u_l,2 al u_l global. La compensación entre ocasiones explica por qué el global es menor; no «cura» la curva 2.

**Desviación del diseño EN 14212:2012:** el método de falta de ajuste exige seis niveles, 0–95 % del rango de certificación, en orden 80 %, 40 %, 0 %, 60 %, 20 %, 95 %; ≥5 mediciones individuales por nivel; esperar ≥4 tiempos de respuesta después de cada cambio y tener incertidumbre de las razones de dilución <1,5 % (§8.4.6, p. 24; Annex A.1, p. 49). Los datos tienen cinco niveles y diez repeticiones en cada curva: no cumplen el número de niveles y, aun con más repeticiones, no acreditan por sí solos secuencia/estabilidad de ensayo. El criterio normativo de falta de ajuste es r_max ≤4,0 % y residuo absoluto en cero ≤5,0 nmol/mol (Tabla 1, pp. 17–18; §8.4.6, p. 24); r_max es un criterio de desempeño, no un valor sustitutivo de la desviación observada. El máximo medido en este conjunto no demuestra conformidad EN.

### B.5 Elección del término, presupuesto B y cobertura

1. **Entradas.** B.3 u_G = 1.183175849961; B.4 u_l = 3.872483006209; A.4 u_ref = 3.285963345032; A.5 u_q = 0.002886751346 nmol/mol. Proceden de los 150 pares y de `H5!T13:T16`, `I18`.
2. **Fórmulas.** u_curva = max(u_G;u_l). u_c,B² = u_curva²+u_ref²+u_q². Si domina GUM, ν_curva = 148; si domina u_l, ν_curva = ∞. ν_eff,B se obtiene por Welch–Satterthwaite y, con todos los ν = ∞, se usa el límite normal k_B = z₀,₉₇₅ (no se introduce un infinito numérico en T.INV.2T).
3. **Sustitución.** u_curva = max(1.183175849961;3.872483006209) = 3.872483006209. u_c,B = √[(3.872483006209)²+(3.285963345032)²+(0.002886751346)²] = √25.793688071604. Denominador de Welch–Satterthwaite = 0 bajo S5; ν_eff,B → ∞. U_B = 1.959963984540×5.078748671829 = 9.954164483315.
4. **Resultado.** **u_c,B = 5.078748672 nmol/mol; ν_eff,B = ∞; k_B = 1.959963985; U_B = 9.954 → ≈10 nmol/mol (2.5 %)**. El uso de normal para la combinación con un término rectangular es una aproximación de cobertura, no una validación exacta del 95 %. Una simulación JCGM 101 sería útil tras resolver modelo y distribuciones; no se ha ejecutado ni se afirma su validación. B no incorpora la amplitud de s_res como ruido de una lectura nueva: esa es la razón para conservar A en el mensurando individual. **A y B no son incertidumbres intercambiables de idéntico alcance.**
5. **Excel.** `u_curva = MAX(u_gum,u_lineal)`; `u_total_B = SQRT(u_curva^2+u_ref^2+u_q^2)`. Si domina GUM: `nu_B = u_total_B^4/(u_gum^4/(n_pares-2))` y `=T.INV.2T(0.05,INT(nu_B))`. En este caso domina u_l: `k_B = NORM.S.INV(0.975)`; `U_expandida_B = k_B*u_total_B`; `=100*U_expandida_B/nivel_reporte`. No añadir otras filas de repetibilidad, día, sesgo ni el otro término de curva.

### B.6 Validación numérica del algoritmo con 24 pares conocidos

1. **Entradas.** Dataset sintético de control: 24 pares de `lectura_ref`, `lectura_uut` y nominal, con transformación **solo para la validación** X = (I_ref+0.4)/1.003. Los números 0.4 y 1.003 son del certificado simulado, no se aplican al SO2 del cliente. Para hacer la verificación sin abrir otro archivo, estos son los datos completos, en orden de ciclo (los ceros se agrupan previo y posterior):

| Nominal | I_ref, valores (nmol/mol) | y, valores (nmol/mol) |
|---:|---|---|
| 0 | -0.270; -0.670; -0.190; -0.340; -0.510; 0.070 | 0.560; 0.530; 0.300; 0.470; 1.020; 0.390 |
| 20 | 19.730; 19.750; 19.470 | 20.440; 20.090; 20.570 |
| 40 | 39.630; 39.760; 39.980 | 40.270; 39.810; 41.120 |
| 70 | 70.260; 69.610; 69.500 | 69.990; 70.410; 70.300 |
| 100 | 99.790; 100.150; 99.580 | 99.680; 99.680; 100.310 |
| 140 | 139.220; 140.400; 139.860 | 139.200; 139.890; 139.880 |
| 180 | 179.580; 179.850; 180.360 | 178.080; 179.290; 179.260 |

2. **Fórmulas.** Aplicar B.1–B.4 a estos 24 pares con X corregido y t₀ = 120.000 nmol/mol. Agrupar los seis ceros en un solo nivel, conservar las tres observaciones por cada nivel positivo. Es un control de implementación, no un ensayo conforme EN.
3. **Sustitución.** Primera referencia: (−0.270+0.400)/1.003 = 0.129611166500; n = 24, X̄ = 68.717597208375, ȳ = 68.814166666667, Sxx = 92954.909312442, Sxy = 92338.653664008, ΣX² = 206285.505298660. b = 92338.653664008/92954.909312442 = 0.993370380833; a = 68.814166666667−0.993370380833×68.717597208375 = 0.552140957847; s_res = √[4.519227500365/22] = 0.453232205205.

u(a) = 0.453232205205√[206285.505298660/(24×92954.909312442)] = 0.137820344720; u(b) = 0.453232205205/√92954.909312442 = 0.001486567371; r = −68.717597208375√24/√206285.505298660 = -0.741206517929.

u_G[y(120)] = 0.453232205205√[1/24+(120−68.717597208375)²/92954.909312442] = 0.119878603577 nmol/mol. La forma con covarianza da 0.119878603577, diferencia 5.551e-17 nmol/mol.

| Nominal | X̄_c | ȳ_c | r_c | 100r_c/X̄_c (%) |
|---:|---:|---:|---:|---:|
| 0 | 0.081422399 | 0.545000000 | -0.088023558 | Excluido |
| 20 | 19.990029910 | 20.366666667 | -0.042977916 | -0.214996757 |
| 40 | 40.069790628 | 40.400000000 | +0.043715866 | +0.109099312 |
| 70 | 69.980059821 | 70.233333333 | +0.165073701 | +0.235886767 |
| 100 | 99.940179462 | 99.890000000 | +0.060244910 | +0.060280970 |
| 140 | 139.807244932 | 139.656666667 | +0.224149568 | +0.160327577 |
| 180 | 179.790628116 | 178.876666667 | -0.274159013 | -0.152487933 |

En 70: 100×0.165073700834/69.980059820538 = 0.235886767256 % = r_max; u_l = (0.235886767256/100)×120/√3 = 0.163427146288 nmol/mol.
4. **Resultado de validación ejecutada.** **u_G[y(120)] = 0.119878604 ≈ 0.120 nmol/mol; r_max = 0.235886767 %; u_l = 0.163427146 ≈ 0.163 nmol/mol**. Reproduce los valores de control 0.119879 y 0.163427 con error menor que 10⁻⁶ nmol/mol; la correlación y la igualdad de las dos formas también se verifican. La validación numérica no demuestra adecuación del modelo OLS para el SO2 inestable.
5. **Excel.** En **columnas nuevas de validación de la copia**, pegar la tabla anterior en rangos físicos `i_ref_valid`, `y_valid`, `nivel_valid`; calcular y volcar en otra columna `x_valid = (i_ref_valid+0.4)/1.003`, nombrando su rango físico. Repetir las fórmulas B.1–B.4 sustituyendo x/y/nivel por esos nombres y nivel_reporte por 120; por ejemplo `=STEYX(y_valid,x_valid)*SQRT(1/COUNT(x_valid)+(120-AVERAGE(x_valid))^2/DEVSQ(x_valid))`, y `=(r_max_valid/100)*120/SQRT(3)` con r_max_valid obtenido de las siete filas. Estas columnas no existen en el original y no se atribuyen a celdas del cliente.

### C. Discrepancias, comprobaciones y pendientes

| Id / asunto | Resolución o pendiente para SO2 |
|---|---|
| D1, rangos | La D1 original es de O3; en SO2 se verificaron exclusivamente los 30 pares L43:M52, L80:M89, L117:M126. Ningún rango continuo con filas intercaladas |
| D2, niveles | Cinco niveles reales: 0,100,200,300,400; n=150. Desviación frente al diseño EN de seis niveles declarada, no se inventa un sexto |
| D3–D5, t de otros gases | No aplican sus valores numéricos a SO2. Regla común aplicada: ν_eff=4.735883 → 4 → k=2.776445 |
| D6, MFC | Confirmados aire T15=0.54 %, gas T16=0.42 % por N15/N16 de H5. PENDIENTE: Q_g y Q_a usados, certificados y k reales |
| D7, convertidor | No aplica: SO2 por fluorescencia UV, sin eficiencia GPT/NOx |
| D8, solapamientos | s_E no se suma; interpretación predictiva de s_d²+s_m²/3 declarada (S6); referencia una sola vez; A no suma curva y B no suma s_r/s_d/u_sesgo. Independencia exacta de estimadores no demostrada |
| D9, curva | A adoptada para lectura individual; B calculada como sensibilidad de media ajustada, u_curva=u_l, sin sumar los dos métodos. Aprobación formal de la regla max: PENDIENTE |
| D10, U/k | Las celdas problemáticas específicas eran de otros gases; en SO2 se reconstruye desde T14/T16/T15, un k por U. T101 ya estándar no se divide otra vez |
| Celda de resolución | La referencia «T14 equivalente» no vale para SO2: H1!T14 es intervalo; q=H1!T15=H5!I18=0.01 ppb |
| T17 y cronología | 0.92 % excluido sin demostrar nulidad (S2); fechas no consecutivas; relación con mantenimiento/ajustes y datos H3/H4: PENDIENTE |
| Aplicabilidad normativa | EN 14212:2012 ya verificada: diseño de linealidad/falta de ajuste §8.4.6 y Annex A; presupuesto de aprobación de tipo Annex E. Los criterios y alcances, no aplicables automáticamente al presupuesto local, están en §2.6. El modelo del equipo y el certificado particular siguen pendientes |

**Lista de completitud de la memoria (documentación, no aprobación metrológica):** [x] A.1–A.9 con entradas, fórmulas, sustituciones, resultados y equivalentes Excel; [x] B.1–B.6, correlación y comprobación <10⁻⁹, residuos incluido cero y validación de 24 pares; [x] variante y exclusiones declaradas. **PENDIENTE de aprobación:** estabilidad, trazabilidad documental, cronología, independencia, representatividad, cobertura predictiva y diseño normativo. La memoria aritmética está cerrada; la estimación del método no.

---

## 6. Hoja de ruta

| # | Paso | Criterio de "terminado" |
|---:|---|---|
| 1 | **Diagnóstico del analizador** (lámpara, PMT, caudales, cámara, depurador de HC) y mantenimiento | Informe técnico; curva nueva con s(I) ≤ criterio interno y error por nivel dentro del criterio |
| 2 | Conciliar la cronología (feb/abr 2024) y el origen de los datos de H3/H4 | Registro que explique cada serie; copias identificadas y retiradas |
| 3 | Certificados del cilindro y MFC; confirmar Q_g/Q_a, sus U y k; origen del 0,92 % | Gas=T16 y aire=T15 ya confirmados; U/k aplicado una sola vez, correlaciones/caudales y vigencias documentados; S1/S2 cerrados |
| 4 | Aprobar el mensurando (etapas 1 y 2) | Ficha firmada |
| 5 | Corregir una copia de H1, H4, H5 y H6 (§4) y reproducir §5bis | Con datos actuales: A u_c=11,912808; ν_eff=4,735883→4; k=2,776445; U=33,075257→33 nmol/mol (8,3 %). Sin reutilizar H3/H4; revisión independiente y regla de truncamiento comprobada |
| 6 | Tras estabilizar: ensayo EN de falta de ajuste con seis niveles entre 0–95 % del rango en secuencia 80, 40, 0, 60, 20 y 95 %, ≥5 mediciones por nivel, ≥4 tiempos de respuesta tras cada cambio y U relativa de dilución <1,5 %; realizar por separado la campaña local de precisión intermedia en ocasiones independientes | Cerrar §8.4.6/Annex A.1 (p. 24/49): residuo relativo ≤4 % y residuo absoluto de cero ≤5 nmol/mol (Tabla 1, pp. 17–18). Para ν(s_d)≥8, usar el diseño local de ≥9 ocasiones independientes; no atribuir ese número a EN 14212. Registrar curva/span/QC y temperatura; no asumir que tres curvas en días consecutivos bastan |
| 7 | Presupuesto por nivel con los datos nuevos | Tabla u_c/U por nivel; modelo u(c) |
| 8 | Interferencias, humedad y línea | Cuantificadas o excluidas con justificación (etapa 2) |
| 9 | Regla de decisión, validación y mantenimiento | Procedimiento aprobado; comparación externa; disparadores |
| 10 | Validar numéricamente ambos métodos de curva con los 24 pares de control de §5bis B.6 | u_G(120)=0,119878604; r_max=0,235886767 %; u_l=0,163427146 nmol/mol; fórmulas con/sin covarianza difieren <10⁻⁹ |
| 11 | Aprobar alcance A/B y regla de curva frente al alcance distinto de EN 14212 Annex E.2–E.4 | A y B siguen siendo propuestas locales; EN combina los componentes de aprobación de tipo en RSS y usa k=2. B usa max(1,183175850;3,872483006) y queda como sensibilidad U_B=9,954164≈10 nmol/mol, no lectura nueva ni presupuesto EN. Mantener declarado el impacto pendiente de rehacer el presupuesto si se persigue conformidad de aprobación de tipo; no declarar conformidad EN a cinco niveles |
| 12 | Cerrar discrepancias y confirmar ν_eff y k con los nuevos datos | D6/D8/D9 y resolución trazables; una división por k; repetir cálculo sin redondeos y después floor(ν_eff); todo cambio se propaga a resumen, §5 y hoja de ruta |

---

## 7. Ejercicio de capacitación (datos anonimizados: "Analizador S", Ocasión 1–3)

1. **(15 min)** Comparar R² (todos ≥ 0,9989) con los residuos (hasta 6,7 nmol/mol) y explicar por qué R² no detecta el problema.
2. **(20 min)** Demostrar que H3 y H4 son copias de H1: comparar rangos celda a celda.
3. **(20 min)** Recalcular t de H4 (8,53) y corregir la decisión.
4. **(25 min)** Reproducir A.1–A.9 de §5bis desde los 30 pares con E=I−X: s_r=3,778769; s_E=3,798278; s_m=9,418639; s_d=9,341738; u_c=11,912808; ν_eff=4,735883→4; k=2,776445 y U=33,075257→33 nmol/mol. Explicar por qué no se suma s_E a s_r.
5. **(15 min)** Discutir qué hacer cuando U sale "inaceptable": diagnosticar el instrumento, no maquillar el presupuesto.
6. **(10 min)** Diseñar el ensayo de interferencia de aromáticos y de humedad.

7. **(25 min)** Apilar los 150 pares, incluir cero, obtener a, b, s_res, u(a), u(b), r y u_G[y(400)] por ambas formas. **Criterio de logro:** a=2,664956654; b=1,021819294338; u(a)=1,185341771; u(b)=0,004833858; r=−0,816724952; u_G=1,183175850 nmol/mol y discrepancia <10⁻⁹ usando datos completos.
8. **(20 min)** Recalcular los residuos de la curva 2 con sus 50 pares y contrastarlos con los globales: r₂,400=−6,747256676 frente a r_global,400=−4,084585883 nmol/mol. **Criterio de logro:** explica la compensación entre ocasiones, obtiene r_max global=1,676834330 % y u_l=3,872483006 nmol/mol, conserva cero solo absoluto y declara la desviación de cinco frente a seis niveles.
9. **(15 min)** Comparar A y B sin doble conteo y comprobar el control sintético. **Criterio de logro:** en B entra max(u_G;u_l)=u_l, no añade s_r/s_d/u_sesgo; reproduce U_B=9,954164≈10 nmol/mol y la validación 0,119878604/0,163427146. Justifica por qué B no permite declarar menor incertidumbre de una lectura nueva del analizador inestable.
10. **(10 min)** Auditar celdas de referencia y cobertura. **Criterio de logro:** identifica T16 gas/T15 aire, q en H5!I18 o H1!T15 y no H1!T14; aplica un solo k a cada U; confirma que floor(4,735883)=4 y distingue k de certificado de k de cobertura final.

**Criterio de logro global:** reproduce §5 a su precisión, identifica los supuestos y pendientes, detecta datos reutilizados y decisión t invertida, no duplica precisiones/curva/sesgo y propone el diagnóstico y la estabilidad como primer paso antes de aprobar una incertidumbre del método.
