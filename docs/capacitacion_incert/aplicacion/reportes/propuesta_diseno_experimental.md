# PROPUESTA DE DISEÑO EXPERIMENTAL
## Protocolo para completar la estimación de incertidumbre de O3, NO2, SO2 y CO

### Control documental

| Campo | Contenido |
|---|---|
| Código provisional | PE-INC-CA-001 |
| Versión | 0.2: propuesta revisada, pendiente de aprobación antes de ejecutar |
| Fecha | 2026-10-21 |
| Estado | No aprobado para declarar conformidad; no contiene resultados experimentales nuevos |
| Propietario | Responsable técnico del laboratorio |
| Ejecución | Analista 1 y Analista 2, identificados solo por esos códigos |
| Revisión | Responsable de calidad y un revisor técnico de cálculos distinto de quien los prepare |
| Aprobación | Responsable técnico; fecha y registro de aprobación por completar |
| Registros asociados | F-00 a F-08 de este protocolo; datos originales y memoria de cálculo versionada |
| Cambios de la v0.2 | Revisión técnica: E5-O3 rehecho con el manual del APOA-370; SO2 y CO alineados con EN 14212 y EN 14626 (PDF verificados); regla de factor de cobertura (§2.4); E2 con la secuencia de EN §8.4.9; correspondencia con el Anexo E (§9.2); texto condensado. Registro de cambios en `revision_planes.md`, sección «Revisión de la propuesta de diseño» |

**Convenciones.** ppb ≡ nmol/mol (O3, NO2, SO2); ppm ≡ µmol/mol (CO). Las temperaturas absolutas van en K; una diferencia de 1 °C equivale a 1 K. Las presiones van en kPa absolutos; una presión manométrica se identifica y se convierte. **Citas:** «p.» es la página impresa. En las cuatro EN la página impresa es la del PDF menos 2; en el manual del APOA-370, la del PDF menos 12. Para la GUM se indican páginas del PDF.

**Regla de lectura.** «SUPUESTO» identifica una decisión de diseño propuesta; no es un dato del cliente ni un requisito de norma. Un hueco de F-00 no se rellena con cifras de un ejemplo didáctico, en particular con los valores del módulo M2 del curso (T = 298,15 K, P = 101,325 kPa, u(T) = 0,15 K, u(P) = 0,05 kPa), que son de ejercicio.

---

## 1. Objetivo, alcance y decisiones previas

### 1.1 Objetivo y mensurando

El protocolo busca obtener datos originales, trazables e independientes con los que sustituir las estimaciones provisionales de los planes por los resultados de **E1** (precisión intermedia), **E2** (temperatura de caseta), **E3** (linealidad), **E4** (deriva) y **E5** (ensayos específicos de cada gas). Se añade **E0** (respuesta y ruido), que fija los tiempos de adquisición de todos los demás.

El mensurando es el error de una indicación de banco en una **ocasión nueva**, E_ij = Y_ij − X_ref,ij. Una indicación es la media sobre una ventana fija, no una lectura instantánea ni la media de todas las ocasiones. Referencia e indicación se adquieren en la misma ventana; solo se compensan desfases temporales conocidos y documentados.

**Fuera de alcance**, con sus pendientes abiertos (C06–C08 y F01–F04 de `informe_pendientes.md`): promedio horario de campo, reproducibilidad entre instrumentos, representatividad anual, interferentes y humedad, tensión y pérdidas del sistema instalado. Registrar humedad o tensión no equivale a ensayar su efecto.

### 1.2 Analizadores, patrones y niveles

Los datos se transcriben de los planes y se cotejan en F-00 con etiquetas y certificados. No se ha verificado aquí la vigencia de ningún certificado.

| Gas | Analizador; serie declarada | Generación y referencia declaradas, por confirmar | Rango configurado | Cero / QC / span (E1, E4) | Niveles E3 (nuevo sexto nivel en negrita) |
|---|---|---|---|---|---|
| O3 | HORIBA APOA-370; 1FXNS3SH | Environics 6103, 9197; asignación fotométrica. Aire cero Sabio 1001, 3071519 | 0–500 nmol/mol | 0 / 80 / 400 nmol/mol | 0, 100, 200, 300, 400, **475** nmol/mol |
| NO2 | HORIBA APNA-370; 1D1F3L0U | Sabio 4010M, serie «9197» **pendiente de conciliar**; ZNV-7, 905405. Cilindro NO EI0085279, 51,3 µmol/mol declarado; certificado 080822CA-5 | 0–500 nmol/mol | 0 / 80 / 400 nmol/mol de **NO2 generado por GPT** | 0, 100, 200, 300, 400, **475** nmol/mol; además NO y NOx con NO trazable |
| SO2 | HORIBA APSA-370; 12LN5R3M | Environics 6103, 9197; Sabio 1001, 3071519. Cilindro EI0085086, 20,2 µmol/mol declarado; certificado 110322CA-3 | 0–500 nmol/mol | 0 / **80, SUPUESTO** / 400 nmol/mol | 0, 100, 200, 300, 400, **475** nmol/mol |
| CO | HORIBA APMA-370; 9MJV3D5A | Sabio 4010M, 33400918; ZNV-7, 905405. Cilindro EI0081409, **2026 µmol/mol según el libro, pendiente de certificado**; 072722CA-1 | 0–50 µmol/mol | 0 / 5 / 40 µmol/mol | 0, 10, 20, 30, 40, **47,5** µmol/mol |

- **Sexto nivel (SUPUESTO):** 95 % del rango configurado. Las EN usan el 95 % del **rango de certificación** (§8.4.6), que según la cláusula 1 es de 250 nmol/mol (O3), 261 (NO2), 962 (NO), 376 (SO2) y 86 µmol/mol (CO), a 20 °C y 101,3 kPa. Usar el rango configurado es una adaptación declarada; los criterios absolutos de la Tabla 1 se definen para el rango de certificación (§8.2). Se confirma que el generador asigna el nivel. Los puntos 475 y 47,5 se generan de verdad (no se interpolan) y no llegan al fondo de escala; la linealidad no demuestra por sí sola una U predictiva.
- El QC = 80 de SO2 procede del estudio de precisión intermedia y se aprueba en F-00. En CO, E5 añade **1 µmol/mol (SUPUESTO)**; su dilución se trata en §8.3.

### 1.3 Qué aporta cada estudio

| Estudio | Niveles | Entrega (el uso sin doble conteo está en §9) |
|---|---|---|
| E0 | Cero, c_t/QC, span | τ, ruido, autocorrelación, ventana; 20 mediciones individuales en formato EN |
| E1 | Cero, QC y span | s_r, s_E, s_d, s_I, b̂ y u(b̂); sustituye las tres ocasiones provisionales |
| E2 | Cero y span (QC, §6.5) | b_st con signo, u, retorno, modelo térmico |
| E3 | Seis niveles con cero | Recta, residuos, falta de ajuste, r_max, r_z, candidato u_l |
| E4 | Cero y span a 24 h y en el intervalo; QC al inicio y al final | Deriva aditiva y de sensibilidad; frecuencia de verificación |
| E5-O3 | Span con T_gas perturbada; presión solo si el fabricante la autoriza; sensores | b_gt, b_gp condicionado, estado de compensación, u de sensores |
| E5-NO2 | GPT a 250 y 475 (SUPUESTO); 200 | η, u(η), sesgo a 200, dependencias |
| E5-SO2 | Cero, QC y span | Aptitud tras la intervención: puerta de entrada, no contribución |
| E5-CO | Dos ceros; 1 y 5 µmol/mol | Desplazamiento propio, contaminación del cero, recuperación baja |

**Sexto nivel:** en el diseño básico se mide en E3, no en doce ocasiones de E1, y por tanto no se declara caracterizado con la s_I del span. Si el contrato exige U predictiva en ese nivel, se añade como cuarto nivel de E1 (12 × 4 × 3 = 144 presentaciones por gas) con recursos adicionales, fuera de §10.

### 1.4 Responsabilidades y puerta F-00

El **responsable técnico** aprueba mensurando, referencias, niveles, límites, u_obj, criterios y correcciones, y autoriza el inicio, la suspensión y el reinicio. **Cada analista** prepara y ejecuta su ocasión, conserva los originales y registra condiciones, ajustes y desviaciones sin seleccionar datos. **Calidad** lleva el control documental, los certificados, las campañas y las exclusiones. El **revisor de cálculo** recalcula de forma independiente y vigila covarianzas, cobertura y doble conteo. El **servicio técnico autorizado** diagnostica, repara y autoriza las maniobras sobre convertidor, óptica, sensores o neumática.

**No se inicia ninguna corrida de aceptación sin F-00 completo:** certificados (U, k, ν, periodo); diagrama de conexiones; caudales reales y su base T/P; calidad del cero; configuración, filtros y autocero; intervalo térmico autorizado; límites de T, P y caudal; criterios de error y estabilidad; objetivo de incertidumbre estándar absoluto u_obj por nivel; intervalos rutinarios de calibración y verificación; método GPT y corrección de η en firmware; c_t y valor límite (§2.3). Sin un requisito se puede hacer diagnóstico, identificado como tal, pero no un ensayo de aceptación.

El «20–30 °C» de los documentos es un **intervalo declarado pendiente de identificar**: hay que confirmar que se refiere a la caseta y no al gas ni a la celda. Ninguna EN lo establece como intervalo general (Tabla 2: 20–23 °C, ±2 °C, en las condiciones de ensayo). Los ensayos antiguos a 18–19 °C requieren una disposición técnica aparte; E2 no los valida a posteriori.

---

## 2. Referencias, requisitos comprobados y regla de cobertura

### 2.1 Documentación de partida

`estudio_precision_intermedia.md` (2 analistas × 6 días × 3 presentaciones; ν(s_d) ≥ 8), `informe_pendientes.md` (A01–F04), `plan_incertidumbre_{O3,NO2,SO2,CO}.md` (§2, §5/§5bis, §6; cifras provisionales) y los manuales y certificados del equipo. Del manual del APOA-370 (GZ0000051248K) solo se usan los datos verificados de §3 y §8.4; los manuales del APNA, APSA y APMA y la guía RS-232C de la serie APXX-370 no se han revisado.

### 2.2 Normas verificadas en `docs_add/`

Se comprobó el contenido de las ediciones locales, no su vigencia contractual.

| Norma | Cláusulas verificadas y uso en el protocolo |
|---|---|
| EN 14625:2012 (O3) | §3.15–3.16: medición individual (media sobre un tiempo de respuesta) e independiente (≥4 tiempos de respuesta). §7.7–7.8 (p. 15): T y P **en la celda**, repetibilidad de 2 K y 2 kPa como incertidumbre expandida. §8.4.1: ≥2 analizadores. §8.4.2.1: calentamiento del fabricante (si no consta, se recomiendan ≥4 h), autocero y autoajuste desactivados, filtro instalado. Tabla 2 (p. 20). §8.4.3–8.4.9 (pp. 21–25). Tabla 1 (p. 17). Tabla 5 (§9.2.2): rango anual de presión y de temperatura del gas en el sitio. Anexo E, fórmulas (E.3), (E.4) y (E.13)–(E.17) |
| EN 14211:2012 (NO2/NO) | Mismas definiciones y estructura. Tabla 1 (p. 18), incluida E_c ≥98 %. §8.4.6 formulado para NO. §8.4.14 (p. 31): eficiencia a ≈50 y ≈95 % del rango de certificación de NO2, purga con cero ≥30 min entre niveles, ≥12 min por etapa, cuatro mediciones individuales por etapa, fórmula (17), se informa la menor. §7.2: corrección obligatoria si E_c <98 %; tabla 6 y §9.6.3: acción operativa si E_c <95 % |
| EN 14212:2012 (SO2) | §8.4.1–8.4.13 (pp. 19–29); Tabla 1 (pp. 17–18); Tabla 2 (p. 20); §7.2–7.3 (trampas selectivas, conjunto óptico); §10: 1 µg/m³ = 0,376 nmol/mol. Anexo E: E.1.1 (p. 56), Tabla E.2 (p. 59), fórmulas (E.3)–(E.5) (p. 60) y (E.11) (p. 62) |
| EN 14626:2012 (CO) | §8.4.1–8.4.13; Tabla 1 (pp. 16–17); Tabla 2 (p. 19); §7.2 (agua, CO2, hidrocarburos); §10: 1 mg/m³ = 0,86 µmol/mol. Anexo E: E.1.1, Tabla E.2, (E.4) (p. 60), (E.11) (p. 62); Anexo F (informativo, operación a 8 h): F.2 con k = 2 (p. 76) |
| GUM (JCGM 100) | H.5.2.5–H.5.2.6 (PDF pp. 110–111): riesgo de descartar el efecto entre días por falta de significación |

ISO 5725-3 no está en el repositorio, y las cláusulas de ISO/IEC 17025 no se citan por número. La Directiva 2008/50/CE tampoco está: las EN remiten a ella para los valores límite y **no los dan en cifras**. Por eso c_t y el valor límite l se fijan en F-00, con la Directiva como fuente.

### 2.3 Criterios de referencia de la Tabla 1 (aprobación de tipo)

Son criterios de **aprobación de tipo** (organismo designado, ≥2 analizadores, §8.4.1): aquí son referencia de diseño, no límites de aceptación mientras F-00 no los adopte, y cumplirlos no equivale a homologación.

| Característica (cláusula) | O3, EN 14625 | NO2, EN 14211 | SO2, EN 14212 | CO, EN 14626 |
|---|---|---|---|---|
| s_r a cero / a c_t (§8.4.5; 20 mediciones individuales) | ≤1,0 / ≤3,0 nmol/mol | ≤1,0 / ≤3,0 nmol/mol | ≤1,0 / ≤3,0 nmol/mol | ≤0,3 / ≤0,4 µmol/mol |
| r_max (>0) / r_z (§8.4.6) | ≤4,0 % / ≤5,0 nmol/mol | ≤4,0 % / ≤5,0 nmol/mol | ≤4,0 % / ≤5,0 nmol/mol | ≤4,0 % / ≤0,50 µmol/mol |
| b_gp (§8.4.7) | ≤2,0 nmol/mol/kPa | ≤8,0 nmol/mol/kPa | ≤2,0 nmol/mol/kPa | ≤0,70 µmol/mol/kPa |
| b_gt / b_st (§8.4.8 / §8.4.9) | ≤1,0 / ≤1,0 nmol/mol/K | ≤3,0 / ≤3,0 nmol/mol/K | ≤1,0 / ≤1,0 nmol/mol/°C | ≤0,30 / ≤0,30 µmol/mol/K |
| Deriva en 12 h, cero / span (§8.4.4) | ≤2,0 / ≤6,0 nmol/mol | ≤2,0 / ≤6,0 nmol/mol | ≤2,0 / ≤6,0 nmol/mol | ≤0,10 / ≤0,60 µmol/mol |
| t_r, t_f / t_d (§8.4.3) | ≤180 s / ≤10 s | ≤180 s / ≤10 s | ≤180 s / ≤10 s | ≤180 s / ≤10 s |

c_t es la concentración **al nivel del valor límite** (umbral de alerta horario en O3, límite horario en NO2 y SO2, de 8 h en CO); el span de §8.4.4 y §8.4.7–8.4.9 está al 70–80 % del rango de certificación. **Interferentes (§8.4.11), pendientes como ensayo aparte:** cada uno por separado, a cero y a c_t, mezclas con U ≤5 % y corrección por dilución; SO2: H2O 19 mmol/mol, H2S 200, NH3 200, NO 500 y NO2 200 nmol/mol, m-xileno 1 µmol/mol; CO: H2O 19 mmol/mol, CO2 500 µmol/mol, NO 1 µmol/mol, N2O 50 nmol/mol (límites en la Tabla 1).

**Diferencias que se mantienen:** E1 es precisión intermedia interna, no homologación. E3 pide cinco mediciones **independientes** (la norma, ≥5 individuales): la mayor exigencia es del protocolo. E2 a 20/25/30 °C no es el ensayo de 0 °C. E4 a 24 h es propuesta del laboratorio; los límites de 12 h no se escalan, y los controles recomendados cada 23 o 25 h (EN 14625 y EN 14211) son operativos. Un η antiguo de 97,37 % no se juzga sin demostrar un procedimiento equivalente.

### 2.4 Regla del factor de cobertura

1. **Presupuesto GUM de laboratorio** (resultado principal: indicación individual en banco, ocasión nueva, variante A de los planes): U = k·u_c con **k = t₀,₉₇₅(⌊ν_eff⌋)**. ν_eff se calcula por Welch–Satterthwaite sin redondear antes de truncar. Si la distribución no es aproximadamente t, se informa un intervalo por simulación. Motivo: s_d domina y su ν puede ser bajo; con ν_eff = 4, k = 2,78, y usar k = 2 dejaría una cobertura inferior al 95 %.
2. **Resultado en formato del Anexo E o F de la EN** (componentes de la Tabla E.2 al valor límite y W = U/l·100): **k = 2**, porque así lo fija la fórmula (E.4) (y F.2 en el Anexo F) y el criterio W ≤ W_req se definió con ese factor. Se informa ν_eff al lado. Si ⌊ν_eff⌋ < 30 (SUPUESTO; t₀,₉₇₅(30) = 2,04), se advierte que k = 2 cubre menos del 95 % y se acompaña de la U con t.
3. No se mezclan las dos reglas: una U con t no se compara con W_req, y una U con k = 2 no se presenta como cobertura del 95 % de la lectura individual. Cada certificado se divide por su propio k declarado. La regla no obliga a recalcular los planes: su k actual ya sigue el punto 1.

---

## 3. Condiciones comunes de ejecución

### 3.1 Equipos y montaje

1. Analizador sin alarmas relevantes; firmware, rango, salida, integración, filtros y compensaciones bloqueados durante la campaña. **Autocero y autoajuste desactivados** en los ensayos de banco (EN §8.4.2.1); si no se pueden desactivar, se registran sus instantes y magnitudes. Filtro de partículas instalado.
2. Calibrador y MFC calibrados para los **caudales reales**; cilindros con composición, U, k, estabilidad y presión mínima de uso. Una incertidumbre porcentual no es un caudal. Las EN piden una incertidumbre expandida ≤3 % para los gases de ensayo de laboratorio (§8.4.2.3).
3. Aire cero caracterizado para cada gas (el de CO se contrasta en E5). Líneas inertes, regulador adecuado, purgas, venteo y exceso sin sobrepresurizar la entrada. En el APOA-370, el cero y el span se alimentan a presión atmosférica + 0 a 0,5 kPa (manual, p. 26).
4. O3: fotómetro trazable con lectura sincronizada. Si la asignación es fotométrica, no se añade la u de los MFC como si también la definieran. El polinomio y el k del certificado se confirman, sin transcribirlos sin comprobar unidades y dominio. El fotómetro tiene su propia corrección T/P, que entra en u_ref una sola vez.
5. NO2: NO certificado, generador de O3, reactor GPT y NO en exceso verificado. Se conservan todos los canales. La trazabilidad fotométrica no se atribuye a un NO2 asignado por pérdida de NO.
6. Termómetro calibrado junto a la toma de refrigeración del analizador, sin contacto con la carcasa ni chorro del acondicionador. Termómetro en la entrada de gas cuando proceda, barómetro y sensor de humedad identificados con su u y ubicación. Los diagnósticos internos se registran como tales, no como sensores calibrados.
7. Relojes sincronizados, zona horaria y exportación a resolución nativa. Si NO/NOx se miden en ciclo, se registran los tiempos y se usan solo mesetas comunes estables.
8. E2 necesita cámara o caseta controlable, con patrón, cilindros y MFC fuera de la zona perturbada. E5-O3 necesita un montaje aprobado (§8.4).

### 3.2 Calentamiento, estabilización e independencia

**τ** es el mayor de los tiempos de respuesta de subida y bajada medidos en E0 con la configuración final; si el sistema patrón es más lento, se usa el del sistema completo. Hasta tener E0 se usa el dato del fabricante como provisional; en el APOA-370, T90 ≤120 s desde la entrada (manual, p. 92).

| Situación | Condición para empezar a adquirir |
|---|---|
| Arranque o intervención | Calentamiento del fabricante (APOA-370: unas 3 h, manual p. 4; otros modelos: verificar en su manual). Si no consta, ≥4 h, como recomienda EN §8.4.2.1. Después se demuestra estabilidad |
| Cambio de concentración | ≥4τ desde la llegada del gas a la entrada, más el transporte o purga medido, y seguir esperando hasta cumplir la estabilidad |
| Presentaciones independientes | Ventana de duración τ y ≥4τ entre el fin de una ventana y el inicio de la siguiente (coherente con EN §3.15–3.16) |
| Meseta térmica E2 (SUPUESTO) | T_caseta dentro de ±0,5 °C durante ≥30 min y analizador acondicionado ≥60 min en la meseta; más tiempo si los diagnósticos o la señal no son estables, o si el fabricante lo pide |
| T del gas, E5-O3 | T_gas en la entrada constante ≥30 min (EN 14625 §8.4.8), más ≥4τ y estabilidad |
| Convertidor, E5-NO2 | ≥12 min por etapa y purga con cero ≥30 min entre niveles (EN 14211 §8.4.14) |

**Estabilidad (SUPUESTO, criterio interno):** ε_estab = 0,10·u_obj, en unidades absolutas. En una meseta de duración ≥max(10 min, 5τ), la diferencia entre las medias del primer y del último tercio y la excursión de la recta de tendencia deben ser ≤ε_estab, tanto en el error como en la referencia. Si el propio control no puede discriminar esa tolerancia, se amplía la ventana; la meseta no se acepta por defecto. En cero se usa u_obj absoluto. Este criterio se aprueba en F-00.

En E1 cada presentación vuelve a generar el nivel desde otro nivel. En E3 se puede mantener el nivel durante las cinco mediciones, respetando la separación y comprobando la autocorrelación. Los puntos nativos de una misma ventana no son réplicas.

### 3.3 Corrida válida, suspensión y rechazo

Una **corrida** es una ocasión de E1, una meseta de E2, una jornada de E3, un par de E4 o una secuencia de E5. Es válida si tiene referencia trazable, configuración y condiciones dentro del alcance aprobado, estabilidad, tiempos y datos sincronizados completos, y ninguna modificación no prevista.

**Se suspende y se marca, sin borrar,** ante fuga o sobrepresión, cilindro bajo la presión autorizada, fallo de referencia, NO insuficiente, condensación, alarma relevante (APOA-370: también PRE1 o FLO1), saturación, cambio de filtro, firmware o ganancia, ajuste dentro de una serie, temperatura fuera de rango o pérdida de datos. Se registran causa, intervalo, acción y decisión; la unidad se repite con ID nuevo y se conserva la original. Una reparación que cambie el estado abre campaña nueva. Un error grande, una deriva alta o un atípico **no invalidan por sí solos** la medición: se investigan, nunca se descartan para reducir U y, sin causa técnica, se informa el análisis con y sin el dato (el principal lo incluye).

---

## 4. E0: respuesta temporal, ruido y repetibilidad en formato EN

**Prerrequisitos:** F-00, E5 cerrado cuando proceda, referencia estable y escala de CO conciliada.

| Bloque | Día / analista | Niveles y repeticiones | Producto |
|---|---|---|---|
| Respuesta | Día E0, un analista codificado | **Cuatro ciclos** cero → span (≈80 %) → cero (EN §8.4.3): span estable ±2 % durante 5 min y cero estable dentro de 3 nmol/mol durante 5 min (en CO, el criterio que apruebe F-00) | t_r, t_f (medias de cuatro), t_d y τ |
| Ruido | Mismo día, sin ajustes | Una serie a cero, una a c_t (o a QC si F-00 los iguala) y una a span; cada una ≥max(60 min, 30τ) tras estabilizar | Ruido nativo, autocorrelación y efecto del filtro; de cero y de c_t, **20 mediciones individuales consecutivas** (ventanas τ) tras esperar una lectura independiente (EN §8.4.5) |

**Procedimiento:** calentar; comprobar referencia y fugas; escalones con la llegada real del gas marcada; respuesta al 90 % de la lectura estable; τ; series sin corrección automática; tendencia, periodicidad y autocorrelación. Un cambio de configuración obliga a repetir.

**Análisis:** s = √[Σ(y_t − ȳ)²/(N − 1)] con cadencia y filtro; ν = N − 1 solo con independencia. Con correlación, N_eff ≈ N/[1 + 2Σ_k(1 − k/N)ρ(k)] (truncamiento justificado) o medias por bloques; la u de una varianza, por bootstrap de bloques, no con ν = N_eff − 1. El ruido sin tendencia se informa junto al original. s_r,z y s_r,ct (20 individuales) solo alimentan el formato del Anexo E (§9.2); en el presupuesto GUM, E1 ya contiene el ruido, que E0 verifica sin sumarlo. Un 2s_0 o un límite de detección no son filas de incertidumbre.

---

## 5. E1: precisión intermedia anidada y escalonada

### 5.1 Tamaño y matriz

**Prerrequisitos:** E5 del gas cerrado, E0 final, y referencia, cero, caudales y configuración aprobados. **2 analistas × 6 días distintos × 3 presentaciones independientes por nivel**, un solo analista por día y gas: 12 ocasiones, 36 presentaciones por nivel, **108 por gas**. Cero, QC y span se caracterizan por separado. Se programa en 4–6 semanas con mañanas y tardes alternadas. Las fechas se sortean antes de empezar; otra asignación equilibrada es admisible si se archiva en F-00.

| Semana | Lun | Mar | Mié | Jue | Vie |
|---|---|---|---|---|---|
| 1 | O01 A2 | | O02 A1 | O03 A1 | |
| 2 | | O04 A2 | | O05 A1 | O06 A2 |
| 3 | O07 A1 | | O08 A2 | | O09 A1 |
| 4 | O10 A2 | O11 A1 | | O12 A2 | |

(A1/A2 = Analista 1/2.) Cada analista tiene seis días, tres en cada mitad del calendario. Si el alcance incluye ajustes rutinarios, el periodo debe abarcar **al menos dos** y registrar los estados antes y después. Si solo se demuestra el estado recién calibrado, U se limita a ese estado. Diez ocasiones equilibradas son el mínimo admisible del estudio (≥9 ocasiones independientes, §6 de los planes), solo mediante desviación aprobada y el mismo examen de suficiencia.

### 5.2 Procedimiento

1. Cada analista prepara su ocasión completa: montaje, purga, fugas, estabilidad, patrón y estado de calibración. No hace falta apagar un equipo que funciona en continuo; se registra cómo se restablece el montaje diario.
2. Se sortean las nueve presentaciones (tres por nivel) **sin dos niveles iguales seguidos**, y se archivan la semilla y el orden. Ejemplo admisible: QC–cero–span–QC–span–cero–QC–cero–span.
3. Si la primera presentación coincide con el nivel de preparación, antes se intercala un nivel de transición que no cuenta como dato.
4. En cada presentación se cambia realmente la generación, se respeta §3.2 y se adquiere una ventana τ simultánea de X e Y. En NO2 se ejecutan los bloques GPT; el canal NO no sustituye al NO2.
5. Se completa F-01 por ventana y se guarda la serie nativa. Tres repeticiones son **tres presentaciones**, no tres puntos de una misma meseta.
6. No se ajusta durante la ocasión. Los controles finales de cero y span no se reutilizan como réplicas.
7. Otro día es otra ocasión con preparación propia. Una segunda persona el mismo día no crea un día independiente.

Los cambios rutinarios de cilindro o auxiliar se reparten sin confundirlos con analista o semana; la u certificada común no desaparece por cambiar de cilindro.

### 5.3 Análisis por nivel

Con p = 12, n = 3 y N = 36 (Ē_i, media de la ocasión; Ē, media general):

\[
MS_W=\frac{\sum_i\sum_j(E_{ij}-\bar E_i)^2}{p(n-1)}\ (\nu_W=24),\qquad
MS_B=\frac{n\sum_i(\bar E_i-\bar E)^2}{p-1}\ (\nu_B=11),
\]
\[
s_E^2=MS_W,\quad s_m^2=MS_B/n,\quad s_d^2=\max\{0,(MS_B-MS_W)/n\},\quad s_I=\sqrt{s_r^2+s_d^2},
\]
\[
\nu(s_d)=\frac{(MS_B-MS_W)^2}{MS_B^2/(p-1)+MS_W^2/[p(n-1)]}\quad(MS_B>MS_W).
\]

s_r(Y) se calcula igual sobre las indicaciones; si X fluctúa, contiene la fluctuación de la generación (comparar s_r(Y), s_E y cov(X, Y)), que no se suma otra vez. F = MS_B/MS_W con (11, 24) es solo diagnóstico. **Criterio de suficiencia** (del estudio): si s_d aporta >30 % de u_c² y ν(s_d) <8, se añaden bloques de dos días (uno por analista) y se recalcula. Una estimación negativa se informa con su signo y se trata por REML o truncando a cero con documentación, nunca con √|valor|. El cero no prueba ausencia de variación: se evalúa una cota superior y no se asigna ν = ∞ (GUM H.5.2.5–H.5.2.6).

**ANOVA anidado (diagnóstico)**, con a = 2, b = 6 y n = 3:

| Fuente | SS | ν | Estimador |
|---|---|---:|---|
| Analista | bn·Σ_a(Ē_a − Ē)² | 1 | (MS_A − MS_D)/(bn) |
| Día(analista) | n·Σ_aΣ_d(Ē_ad − Ē_a)² | 10 | (MS_D − MS_W)/n |
| Dentro del día | ΣΣΣ(E_adj − Ē_ad)² | 24 | MS_W |

Contraste: F_A = MS_A/MS_D con (1, 10), no frente a MS_W (α = 0,05, SUPUESTO de diagnóstico). Una diferencia persistente obliga a investigar, formar y repetir. Con dos analistas no se generaliza una componente de personal, y una F_A no significativa no prueba igualdad.

**Temperatura como covariable:** las **12 medias** se regresan frente a la T_caseta media, Ē_i = α + γ(T_i − T_0) (ν = 10; ν = 9 con indicador de analista). γ es un diagnóstico que puede estar confundido con el tiempo o el analista: no se adopta como b_st ni anula b_st. Se informa la distribución térmica, no solo el mínimo y el máximo. En O3 se registran además AMBIENT y PUMP como covariables de presión (§8.4).

### 5.4 Entrada al presupuesto

\[
\hat b=\bar E,\qquad u^2(\hat b)=u_{\rm ref}^2+MS_B/(pn),
\]
\[
u_{c,A}^2=s_r^2+s_d^2+u_{\rm ref}^2+MS_B/(pn)+u_q^2+u_{\rm extra}^2 .
\]

u_extra recoge solo mecanismos no representados (§9); MS_B/(pn) es la u del centro y s_d, la de una ocasión nueva; el certificado común entra **una vez**, sin dividir por √36. Si s_r² = s_E² es defendible y no hay truncamiento, el bloque predictivo se agrupa:

\[
V_{\rm pred}=A_B MS_B+A_W MS_W,\ A_B=\frac{1+1/p}{n},\ A_W=1-\frac1n,\qquad
\nu_{\rm pred}=\frac{V_{\rm pred}^2}{(A_BMS_B)^2/(p-1)+(A_WMS_W)^2/[p(n-1)]}.
\]

Si s_r(Y) y s_E difieren mucho, o hay truncamiento, heterocedasticidad o dependencia temporal, se usa un modelo mixto o simulación que conserve los pares X/Y; la suma por filas de los planes es una aproximación declarada. ν_eff = u_c⁴/Σ(V_k²/ν_k), con el ν de los certificados (ν = ∞ se justifica). Cobertura: §2.4.

**Sesgo:** se aplica la regla de los planes. Si |b̂| > 2u(b̂), se investiga y se ajusta o corrige. Si la corrección es nula, se conserva u(b̂) y se documenta. Esa regla no es una regla de conformidad, y ninguna corrección se aplica dos veces.

---

## 6. E2: sensibilidad a la temperatura de caseta (b_st)

### 6.1 Diseño

**Prerrequisitos:** E0, equipo apto, cámara o caseta mapeada, sensor calibrado junto al analizador y referencia que no cambie con la temperatura (o cuyo cambio se mida). Presión, caudal, humedad, tensión y configuración fijas; T del gas y CELL (O3) registradas. **SUPUESTO:** con el alcance 20–30 °C confirmado, T− = 20 °C, T0 = 25 °C y T+ = 30 °C. Son consignas internas, no los puntos de 0 °C y 30 °C de EN §8.4.9, y el análisis usa las temperaturas **medidas**.

La secuencia es la de **EN §8.4.9** (verificada en las cuatro normas): ajuste a cero y span en T0, y medidas en T0 → extremo → T0 → otro extremo → T0.

| Circuito | Mesetas | Analista | Por meseta | Total |
|---|---|---|---|---:|
| C1 | T0 → T− → T0 → T+ → T0 | Analista 1 | Cero y span × 3 independientes | 30 |
| C2 (otra jornada) | T0 → T+ → T0 → T− → T0 | Analista 2 | Cero y span × 3 independientes | 30 |

En total, **60 presentaciones por gas** y diez mesetas. La T0 central es compartida por los dos extremos de cada circuito, igual que en la EN, y por eso las dos pendientes del circuito están correlacionadas. La inversión entre circuitos sirve para estudiar deriva e histéresis.

### 6.2 Procedimiento

1. Comprobar cero, span y referencia a T0; registrar compensaciones, T de gas y celda, P y caudales. Empezar el registro térmico continuo.
2. Cambiar la consigna y esperar la meseta según §3.2. Hacer tres mediciones independientes por nivel, con la referencia estable.
3. Volver a T0 y repetir sin ajustar para borrar la diferencia de retorno. Completar el otro extremo y su retorno.
4. Si el retorno no cumple el criterio aprobado, investigar memoria térmica, deriva y acondicionamiento; prolongar mesetas o añadir un circuito, conservando el resultado original.

### 6.3 Análisis

Por extremo e y nivel l, la referencia es la media interpolada en el tiempo de las dos T0 que lo rodean (la EN usa la media simple de x₁ y x₂):

\[
\Delta E_{e,l}=\bar E_{e,l}-\bar E_{0,{\rm int},l},\qquad
b_{e,l}=\frac{\Delta E_{e,l}}{\bar T_e-\bar T_{0,{\rm int}}},
\]
\[
u^2(b)\simeq\frac{u^2(\Delta E)}{\Delta T^2}+\frac{\Delta E^2u^2(\Delta T)}{\Delta T^4}-\frac{2\Delta E\,{\rm cov}(\Delta E,\Delta T)}{\Delta T^3},
\]

con u²(ΔE) = u²(Ē_e) + Σw_h²u²(Ē_0,h) + covarianzas. Se informan las pendientes **con signo** y b_st,l = max(|b−|, |b+|) (el mayor, como en la EN), propagado por simulación porque es un estadístico seleccionado. Cada media de tres tiene ν = 2 y la dispersión entre dos circuitos, ν = 1: si domina, se añaden circuitos. Se admite una regresión frente a T, tiempo y circuito si se informan N efectivo, rango, ν residual y autocorrelación. Una pendiente alta es un resultado, no un motivo de rechazo; la referencia es la Tabla 1 (§2.3) y la aceptación, F-00.

### 6.4 Uso sin doble conteo (se elige en F-08)

- **Vía A (alcance restringido, básica):** s_r y s_d de E1 sin añadir la variación térmica que ya contienen, declarando solo las condiciones representadas (doce días no son una distribución anual); E2 sustenta la limitación.
- **Vía B (ampliación con corrección):** con las pendientes de E2 se construye f_l(T) referida a T0; se corrige E1 (E* = E − f_l(T)), se recalcula s_d residual y se aplica la misma corrección en la rutina, con
  u²[f(T)] = (T − T0)²u²(b) + b²u²(T − T0) + 2b(T − T0)cov(b, T − T0) + u²_modelo.
  La pendiente común que corrige E1 y el resultado nuevo es una dependencia que no se cuenta dos veces. Nunca s_d bruto más el efecto térmico completo.
- No se adopta la resta de cuadrados de anchos de intervalo para «quitar» la temperatura de s_d (aproximación interna, no EN): un ancho máximo–mínimo de doce días no es una varianza.

### 6.5 QC y niveles no ensayados

Si la respuesta es aditiva más proporcional, f_l(T) se interpola entre cero y span y se valida con QC. **SUPUESTO de extensión**, fuera del esfuerzo básico: tres presentaciones de QC por meseta en las tres temperaturas y en los dos circuitos (18 presentaciones) cuando se quiera aplicar la vía B al QC. La sensibilidad del span no se extrapola al sexto nivel sin validarla.

---

## 7. E3: linealidad con seis niveles, cero incluido, y cinco repeticiones

### 7.1 Matriz

La estructura sigue **EN §8.4.6**, verificada en las cuatro normas: ≥6 niveles con el cero, de 0 a 95 %, ajuste previo hacia el 80 %, secuencia 80 → 40 → 0 → 60 → 20 → 95 %, ≥4 tiempos de respuesta tras cada cambio y ≥5 mediciones por nivel. La incertidumbre de las razones de dilución debe ser <1,5 % entre niveles, cosa que se demuestra en F-00 sin darla por cumplida. Si los errores de X no son despreciables frente a los residuos, se usa una regresión con incertidumbre en X (GLS o Monte Carlo).

| Jornada | Analista | Secuencia | Por nivel | Total |
|---|---|---|---|---:|
| L1 | Analista 1 | 400, 200, 0, 300, 100, 475 nmol/mol (CO: 40, 20, 0, 30, 10, 47,5 µmol/mol) | 5 independientes | 30 |
| L2, otro día | Analista 2 | Igual | 5 | 30 |
| L3, otro día | Analista 1 | Igual | 5 | 30 |

En total, **90 presentaciones por gas** en tres jornadas. En SO2, las jornadas son tres días consecutivos tras la intervención, y no se confunden con las doce ocasiones de E1. En NO2 se valida además la matriz de los canales NO y NOx con NO trazable (la EN formula §8.4.6 para NO), y por separado la de NO2 por GPT. Si las matrices no caben en tres jornadas, se amplía el plazo y no se recortan niveles ni repeticiones.

### 7.2 Procedimiento

1. Comprobar cero y span y hacer solo el ajuste previo autorizado (≈80 %), con su ID. No se ajusta entre niveles.
2. Seguir la secuencia de la tabla sin aleatorizarla. Una secuencia inversa se puede añadir como diagnóstico, identificada como adicional.
3. En cada nivel: ≥4τ y estabilidad, y luego cinco ventanas τ separadas según §3.2. Se registra la referencia real, no la consigna.
4. En cero no se impone Y = 0 ni X = 0: se registran el valor asignado y su u, y no se calculan cocientes relativos.
5. En GPT se conservan NO antes, durante y después, NOx y NO2, la escala diaria de NO, la impureza y la η vigente (§8.1).
6. Repetir en los otros dos días con preparación propia, conservando por separado el efecto de cada jornada.

### 7.3 Análisis

Por jornada (N = 30): y = a + bx, S_xx = Σ(x − x̄)², s_res² = SS_res/28; u²(b) = s_res²/S_xx; u²(a) = s_res²(1/N + x̄²/S_xx); cov(a, b) = −x̄·s_res²/S_xx. Esto vale con errores independientes y homocedásticos y u(X) despreciable.

\[
SS_{PE}=\sum_l\sum_j(y_{lj}-\bar y_l)^2\ (\nu_{PE}=24),\quad
SS_{LOF}=\sum_l 5[\bar y_l-(a+bx_l)]^2\ (\nu_{LOF}=4),\quad
F_{LOF}=\frac{SS_{LOF}/4}{SS_{PE}/24}.
\]

F_LOF solo es exacto con réplicas al mismo X y supuestos comprobados; si no, se simula. Con una recta por día (6 parámetros): ν_res = 84, ν_PE = 72, ν_LOF = 12, que no convierten la variación entre días en ruido puro.

Se entregan, por jornada y nivel, el error medio con signo, el residuo d_l = ȳ_l − (a + bx_l) y su u. Se entregan además **r_z** (residuo a cero, absoluto) y **r_max** (mayor residuo relativo de los niveles >0), calculados como en el Anexo A para comparar con §2.3. R² es solo un descriptor.

**u_l:** la magnitud que pide la definición de los planes. Con una cota D_l, u_l = D_l/√3 exige justificar que es una cota y no el máximo de cinco datos (en concentración, dividir por |b| y propagar); en formato del Anexo E, u_l = r_max·l/(100√3) (E.11). Al máximo empírico no se le asigna ν = ∞ por defecto.

### 7.4 Aceptación y presupuesto

Los criterios numéricos se fijan en F-00, con la Tabla 1 como referencia. Un rechazo obliga a ampliar el modelo, corregir o restringir el intervalo, y el sexto nivel no se elimina para mejorar la recta. Una prueba no significativa con poca potencia no demuestra linealidad. En la variante A, E3 valida el modelo por nivel, y **sus residuos, s_res, u_G y u_l no se añaden** a s_r, s_d ni u(b̂). La variante B de los planes queda como estudio de la respuesta media (max(u_G, u_l), decisión local): no se suma a A ni sustituye la lectura individual. Una corrección por la curva inversa necesita un modelo de predicción propio.

---

## 8. E5 y E4: ensayos específicos y deriva

### 8.1 E5-NO2: referencia GPT, eficiencia del convertidor y sesgo a 200

**Prerrequisitos:** cilindro de NO y MFC confirmados, impureza de NO2 documentada, reactor y purgas aptos, canal NO calibrado, ganancias NO/NOx conciliadas, y tipo, temperatura y corrección en firmware del convertidor conocidos. **Viabilidad:** NO_inicial debe superar el NO2 que se va a generar más un NO residual suficiente. Con el rango de 0–500 configurado, 475 nmol/mol de NO2 exige más de 500 nmol/mol de NO en el canal NO. La EN usa NO al 50 % de su rango de certificación (≈480 nmol/mol, §8.4.14). Antes de ejecutar se elige en F-00 un rango NO/NOx que lo admita (verificar en el manual del APNA-370) o se reduce el nivel alto. Una impureza inventada o una pendiente sin u impiden el GPT de aceptación.

**Referencia de trabajo:** X_GPT = (NO_ORG − NO_REM)/b_NO,día + NO2,imp. b_NO,día es la pendiente diaria del canal NO frente a NO diluido trazable, no η. La impureza es la que llega tras la dilución, y la lectura de cero del APNA no es una impureza certificada. Si el GPT cambia el caudal total, se corrige la dilución. Como el canal NO del propio APNA interviene en X, en Y y en η, sus dependencias se modelan, y conviene contrastar con una referencia independiente cuando sea posible.

| Bloque | Días / analista | Niveles | Repeticiones |
|---|---|---|---|
| Escala NO/NOx y cero | Cada día con GPT | Matriz de E3 o verificación aprobada | Pendiente diaria con su u; no se impone u(b_NO) = 0 |
| Eficiencia | Tres días: A1, A2, A1 | ≈50 y ≈95 % del rango de NO2: **250 y 475 nmol/mol (SUPUESTO con el rango 500; la EN usa su rango de certificación, ≈131 y ≈248)** | Cinco secuencias por nivel y día (30) |
| Sesgo a 200 | Los mismos tres días | 200 nmol/mol de NO2 por GPT | Tres secuencias por día (9); criterio en F-00 |
| Seguimiento | Antes de E1, al final y tras intervenciones | Procedimiento aprobado | Se repite si cambian convertidor, firmware o estado |

**Secuencia** (EN §8.4.14 a–f): NO estable sin O3 (≥12 min); se añade O3 con caudal total controlado y se confirma NO residual y meseta (≥12 min); se retira el O3 y se recupera NO (≥12 min). En cada etapa, cuatro mediciones individuales de NO y NOx. Se registran T del convertidor, alarmas, η y corrección activa, y la hora. Entre niveles de eficiencia, purga con cero ≥30 min. Al cero no se calcula eficiencia.

\[
\eta=1-\frac{NOx_{\rm init}-NOx_{\rm fin}}{NO_{\rm init}-NO_{\rm fin}}\quad\text{(EN 14211, fórmula 17)} .
\]

Se informa la **menor** de las dos eficiencias (como la EN), además de medias y dispersiones. El sesgo a 200 se evalúa aunque η sea aceptable. Los umbrales son E_c ≥98 % para la aprobación de tipo, corrección obligatoria por debajo del 98 % (§7.2) y acción operativa por debajo del 95 % (tabla 6). La aplicación concreta se aprueba en F-00 (§2.2).

**Incertidumbre:** c_ΔNOx = −1/ΔNO, c_ΔNO = ΔNOx/ΔNO² y u²(D) = u²(NOx) + u²(NO) − 2cov. Cinco ciclos por día dan ν = 4 dentro del día y tres días, ν = 2 entre días; no se agrupan los 15 ciclos con ν = 14 ignorando el día. Con ν = 2 (t₀,₉₇₅ = 4,30), si la componente entre días domina u(η), se usa simulación o se añaden días. Si la rutina calcula C = (NOx − NO)/η sin corrección previa, c_η = −(NOx − NO)/η² y u(η) entra **una vez**; si el firmware ya corrige, no se divide otra vez. Si el presupuesto A se construye sobre la diferencia final del instrumento, su sesgo y s_d ya incluyen el convertidor en E1: ese efecto se separa antes de añadir u_EC o una η explícita. La selectividad frente a otras especies NOy sigue pendiente. **Suspensión:** NO residual insuficiente, O3 sin consumir, inestabilidad, pérdida de caudal, retorno fallido o convertidor sin documentar; si η o el error incumplen el criterio, se interviene y se repite la campaña, sin seleccionar ciclos.

### 8.2 E5-SO2: diagnóstico y estabilización antes de E1

**Bloqueante:** la campaña histórica no se vuelve estable aumentando U, y su curva más favorable no sirve como aceptación.

| Etapa | Día / analista | Matriz | Finalidad |
|---|---|---|---|
| Diagnóstico | S0, con servicio técnico si procede | Cero → QC → span → cero, conservando transitorios y diagnósticos | Fugas, adsorción y memoria, lámpara, PMT y ganancia, presión y caudal, trampas selectivas (EN 14212 §7.2) y alarmas |
| Verificación tras intervención | S1–S3: A1, A2, A1 | Cero, QC = 80 (SUPUESTO) y span = 400; tres presentaciones independientes por nivel y día (27) | Estabilidad del estado final, sin ajustes |
| Linealidad posterior | Tres días de E3 tras la aptitud | §7 | Error por nivel y falta de ajuste |

**Procedimiento:** historial de mantenimiento; causa plausible; purga y acondicionamiento de líneas (sobre todo tras el span); intervención solo con registro; estado final fijado; S1–S3 según §3.2 y sin cambios. Antes y después se conservan por separado. El tiempo de estabilización lo fijan E0 y §3.2; no se acorta por alcanzar una fracción nominal de la señal.

**Análisis:** ANOVA diagnóstico **por nivel** (cero, QC y span) con p = 3, n = 3, ν_B = 2 y ν_W = 6, más retorno y diferencias entre días; no sustituye a E1 ni demuestra ν(s_d) ≥ 8. Referencias: Tabla 1 de EN 14212 (§2.3) y umbrales de lámpara, ganancia y caudal del manual del APSA-370 (pendiente). Con un cambio sistemático por encima de F-00, el equipo no se libera. Se entregan informe de causa y acción y acta de aptitud; el dato previo a la reparación no entra, y el 0,92 % sin origen del libro sigue pendiente.

### 8.3 E5-CO: cero alto, aire cero y nivel bajo

**Prerrequisitos:** certificado del cilindro, en particular el valor de 2026 µmol/mol; escala de adquisición; fugas, reguladores y oxidador revisados. Una **fuente de cero independiente**, identificada en F-00, con composición y cota de CO residual documentadas. Sin ella, el bloque queda como diagnóstico: dos ceros desconocidos solo dan una diferencia. **Dilución:** desde 2026 µmol/mol, 5 µmol/mol requiere una razón 1:405 y 1 µmol/mol, 1:2026 (por ejemplo, ≈2,5 mL/min de gas para 5 L/min totales). En F-00 se comprueba que el caudal de gas del Sabio 4010M queda dentro del intervalo calibrado de su MFC y se calcula u(X) con el caudal real. Si no queda, se usa dilución en dos etapas o un cilindro de bajo contenido certificado. Lo mismo se comprueba para la exigencia de <1,5 % de E3.

| Día / analista | Secuencia | Repeticiones |
|---|---|---|
| C1 / A1 | Cero A (generador habitual) → cero B (independiente) → cero A | Tres ciclos, sin ajustar el cero entre fuentes |
| C2 / A2 | Igual, con preparación propia | Tres ciclos |
| C1 y C2 | 0 → 1 (SUPUESTO) → 5 → 0 µmol/mol; orden de los niveles no nulos alternado entre días | Tres presentaciones de 1 y de 5 por día, con controles de cero |

Líneas equivalentes (o diferencia cuantificada), purga y ≥4τ, más si hay memoria; se registran humedad, presión, caudales y oxidador. El cero **bruto** se registra antes de ajustar; un ajuste abre un estado nuevo y obliga a repetir.

**Análisis:** d_k = E_B − (E_A,pre + E_A,post)/2 (pesos temporales si no hay simetría); seis diferencias dan ν = 5 solo con homogeneidad entre días defendible (si no, modelo con día y Satterthwaite). La u del residual de B se incluye y puede dominar. Desplazamiento propio y contribución del cero habitual se estiman por separado; la recuperación a 1 y 5, en absoluto y en relativo.

El ±0,41 µmol/mol del libro es un **criterio interno histórico**; el r_z ≤0,50 µmol/mol de EN 14626 es el residuo de la recta a cero, no el cero bruto. La aceptación la fija F-00, y sin resolver el cero no se aprueba el intervalo bajo. El cero corregido no se suma otra vez como sesgo; la u común del aire cero, invisible en la dispersión de E1, se trata aparte. H2O y CO2 (§7.2, Tabla 1) quedan para el ensayo de interferentes.

### 8.4 E5-O3: temperatura del gas, presión y sensores internos

**Hechos verificados en el manual del APOA-370** (páginas impresas): ANALOG INPUT muestra **CELL** (temperatura de celda; estándar: ambiente + 5 a 15 °C), **PUMP** (succión de la bomba; estándar ≤65 kPa), **AMBIENT** (presión atmosférica) y SAMPLE (0,5–0,9 L/min) (p. 48). **PRE1** salta si la presión absoluta de la bomba es ≥65 kPa (p. 84) y **FLO1** fuera de 0,4–1,0 L/min (p. 85). Presión de muestra estable ±980 Pa y contrapresión de escape ±490 Pa (p. 3); cero y span a presión atmosférica + 0–0,5 kPa (p. 26). Sensores: TS_1 (celda), PS_1 (bomba) y PS_3 (atmosférico); ninguno de presión de celda (§8.2 del manual). El diagrama V1016118A se cita en §10.5 (p. 95), pero no está en el PDF. **El manual no describe ninguna compensación T/P** de la concentración.

**Consecuencias.** (a) El estado de la compensación es **desconocido** y bloqueante. (b) La presión de celda no se mide y su relación con PUMP y AMBIENT depende del diagrama; no se supone ni la de la bomba ni la atmosférica. (c) EN 14625 §8.4.7 lleva el **gas de muestra** a ≈80 y ≈110 kPa absolutos, lo que contradice la alimentación especificada, puede alterar PUMP y activar PRE1, y depende de la presión local: **solo con autorización escrita del fabricante**; sin ella no es viable. (d) Que CELL siga al ambiente indica que el efecto de T_celda por la caseta ya está en E2 (b_st).

**Paso 0, documentación (bloqueante, F-00).** Se pide por escrito al fabricante: si hay compensación T/P y qué lectura usa (CELL, PUMP o AMBIENT); T0 y P0 de referencia; si se aplica a la señal o a la concentración; el diagrama V1016118A; la guía RS-232C de la serie APXX-370 (variables y resolución); la exactitud y resolución de TS_1, PS_1 y PS_3; si la celda tiene regulación térmica; y la autorización (o no) para variar la presión. La regulación térmica de la celda, que el manual de operación no describe, no se modifica sin autorización escrita.

**Paso 1, línea base (SUPUESTO ≥72 h, sin intervenir).** Registro a ≥1 min de CELL, PUMP, AMBIENT, SAMPLE, SIGNAL, LAMP, la salida de O3, la referencia en los controles, T_caseta y el barómetro externo. Da las ventanas de corto plazo, la relación CELL–T_caseta y la regresión exploratoria de la salida frente a PUMP y AMBIENT, para ver cuál acompaña a la respuesta (solo diagnóstico). **No da el rango anual:** el rango anual de presión y de temperatura del gas que pide EN 14625 (Tabla 5, §9.2.2) sale de los registros de la estación o meteorológicos y se fija en F-00.

**Paso 2, sensores.** AMBIENT (PS_3) frente a un barómetro trazable a la misma altura, durante la línea base y en ≥5 puntos de su variación natural (desplazamiento, pendiente, residuo, u); CELL frente a T_caseta. TS_1 y PS_1 solo los verifica el servicio autorizado; sin él, su u es «no determinada» y el resultado se limita. Referencia de diseño: EN 14625 §7.7–7.8 (2 K y 2 kPa como expandida; k de la fuente o, si no consta, 2 como SUPUESTO). Tres lecturas internas comparten la calibración del sensor, que no se reduce por √3.

**Paso 3, temperatura del gas (adaptación de EN 14625 §8.4.8).**

| Elemento | Especificación |
|---|---|
| Montaje | Tramo termostatado corto que termina en la entrada del APOA. **Referencia fotométrica aguas arriba del tramo** (o a T constante), de modo que la referencia no cambie con T_gas. T_gas se mide en la entrada. Las pérdidas de O3 en el tramo se comprueban una vez a Tg0 comparando la referencia aguas arriba y en la entrada |
| Nivel | Span al 70–80 % (EN): 375 nmol/mol (SUPUESTO, rango 500). El cero es opcional |
| Puntos | Tg0 = 20–23 °C (EN, Tabla 2); extremos 0 y 30 °C (EN §8.4.8) solo si el punto de rocío del gas queda por debajo de la T_gas mínima con el margen de F-00 y el fabricante lo admite; si no, los extremos que autorice F-00 |
| Secuencia | Tg0 → Tg− → Tg0 → Tg+ → Tg0, y un segundo recorrido invertido. Cada meseta: T_gas constante ≥30 min, ≥4τ y estabilidad; **tres mediciones independientes** |
| Registro | CELL, PUMP, AMBIENT, T_gas, T_caseta, caudal, salida y referencia. Con CELL se obtiene ∂T_celda/∂T_gas |

Total: 2 recorridos × 5 mesetas × 3 = **30 presentaciones**.

**Paso 4, presión (condicionado).** (a) **Con autorización escrita:** el método y los límites son los del fabricante; PRE1 y FLO1 no deben activarse y el caudal debe quedar en 0,5–0,9 L/min. Secuencia P0 → P− → P0 → P+ → P0 en dos recorridos, ≥4τ entre presiones (EN) con PUMP estable, y tres mediciones independientes por meseta (30). Los 80 y 110 kPa de la EN solo se usan si la autorización los cubre expresamente. Para planificar, u(b_gp) ≈ s·√(2/3)/ΔP, con s de E0: se elige ΔP de modo que u(b_gp) quede muy por debajo del criterio. (b) **Sin autorización:** no se hace el ensayo. Se informa la regresión diagnóstica del error de E1 y de la línea base frente a AMBIENT y PUMP (rango natural pequeño, u(b) grande) y el resultado queda limitado en presión.

**Paso 5, cálculo.** b_gt = (C_T2 − C_T1)/(T_2 − T_1) (EN 14625, fórmula 7) y b_gp = (C_P2 − C_P1)/(P_2 − P_1) (fórmula 6), con la referencia interpolada entre los retornos, como en E2, para eliminar la deriva. Se usa el error frente a la referencia solo si se ha demostrado que esta no cambia con T_gas ni con P; si no, se usa la concentración con la referencia constante comprobada. Se informan el signo, u, ν, las covarianzas y ∂T_celda/∂T_gas. La Tabla 1 (|b_gp| ≤2,0 nmol/mol/kPa; |b_gt| ≤1,0 nmol/mol/K) es la referencia, y la aceptación la fija F-00.

**Interpretación.** Con x = [k_B·T/(σ·L·P)]·ln(I0/I) (T y P de celda): la **salida compensada** tiene sensibilidades c_T = +x/T y c_P = −x/P al error de la lectura que use; la **salida sin compensar** tendría b_raw,gt = −(x/T_celda)·∂T_celda/∂T_gas y b_raw,P = +(x/P_celda)·∂P_celda/∂P_gas. κ = 1 − b/b_raw es solo diagnóstico, sin umbral, e indefinido si b_raw ≈ 0; b_raw,P no se calcula mientras P_celda sea desconocida (ni con 60 ni con 101,325 kPa supuestos). Nada de esto es un coeficiente experimental del APOA.

**Paso 6, incertidumbre (una vía por mecanismo; se registra en F-08).**
- **Vía B, empírica (preferente):** u = |b|·|q_max − q_min|/√3 al nivel del ensayo, con el rango de uso de F-00 (forma E.13). Para escalar a otro nivel C se usa |b|·(C/c_ens), con c_ens la concentración del ensayo, solo si el efecto proporcional está justificado. En formato del Anexo E: u_gt y u_gp por las fórmulas (E.16) y (E.15), con el factor l/c_t (allí c_t es la concentración del ensayo de influencia, 70–80 %).
- **Vía A, sensor:** solo si el fabricante confirma qué lectura usa la compensación. La calibración de span absorbe un error constante del sensor, de modo que la vía A cuantifica solo la **deriva o inestabilidad del sensor entre calibraciones** (|c|·u), que b no ve.
- Las vías A y B solo se combinan si representan mecanismos distintos documentados (variación de la condición en uso frente a deriva del sensor), y nunca se añade además el efecto ideal completo c·Δq a una salida compensada. **Canal único:** el efecto de T_celda por la caseta corresponde a E2 (b_st); E5 añade solo T_gas (b_gt). La presión se asigna a E5 o a la covariable de E1, nunca a las dos. La corrección T/P del fotómetro de referencia entra una sola vez, en u_ref.

### 8.5 E4: deriva a 24 h y durante el intervalo de uso

**Prerrequisitos:** estado estable, E0, referencia y cero válidos, configuración final e intervalo rutinario τ_ver aprobado. El seguimiento empieza al liberar el equipo, sin esperar al final de E1. Un cambio de cilindro no debe leerse como deriva: las referencias se solapan, o se estima su diferencia con su u.

| Bloque | Momento | Analista | Niveles / repeticiones |
|---|---|---|---|
| D24-1, D24-2, D24-3 | t0 y t0 + 24 h, tres pares en días distintos con preparación propia | Preferentemente el mismo en los dos extremos de un par; se reparte la participación | Cero y span, tres independientes por nivel y extremo (36) |
| Intervalo real | Justo después de calibrar, en los controles previstos y justo antes del siguiente ajuste (≥5 momentos si cabe) | El de control | Cero y span × 3; QC al inicio y al final |
| Ajustes | Inmediatamente antes y después de cada ajuste o mantenimiento | Codificado | «As found» y «as left» por separado |

Los extremos de los pares no se ajustan ni se reutilizan, y entre ellos el analizador funciona en uso representativo. **SUPUESTO:** 24 h es el intervalo objetivo; se registra la duración real y no se normaliza por regla de tres. Si se quiere además el formato EN (§8.4.4: 20 mediciones individuales a cero y luego a span, a t0 y a t0 + 12 h), se añade como bloque opcional. En O3, en cada extremo se registran CELL, PUMP y AMBIENT para seguir la deriva de los sensores.

**Procedimiento:** comprobar trazabilidad y montaje; cero y span iniciales estabilizados; operar registrando condiciones; a 24 h, cero y span **antes de cualquier ajuste**; repetir hasta tres pares; seguir los controles hasta cubrir al menos un intervalo rutinario completo. Si τ_ver es mayor que el periodo de E1, E4 continúa y no se afirma la cobertura del intervalo largo.

\[
D_0(t)=\bar E_0(t)-\bar E_0(t_0),\qquad
D_{s}(t)=[\bar E_s(t)-\bar E_0(t)]-[\bar E_s(t_0)-\bar E_0(t_0)],
\]

Es la estructura de D_s,s = (C_s,2 − C_s,1) − D_s,z de la EN, escrita con errores para absorber los cambios de referencia. El cambio de sensibilidad con X_span variable se evalúa con (Ȳ_s − Ȳ_0)/(X_s − X_0). Cero y cambio proporcional se mantienen separados y con su covarianza; el span total y el corregido de cero no son dos fuentes. Cada media de tres tiene ν = 2, y tres derivas, ν = 2 entre pares si son independientes; con K controles, una deriva lineal tiene ν = K − 2 (o GLS). Una cota ±D_lim (u = D_lim/√3) debe estar sustentada para todo el intervalo: el máximo de tres pares no lo está ni tiene ν infinito.

**Aceptación y presupuesto:** límites y τ_ver se fijan antes, con su fuente (los de 12 h no se duplican para 24 h); si se exceden, se investiga y se reduce el intervalo o se corrige, y no hay conformidad sin el «as found» final. Si E1 ya representa la edad desde la calibración, E4 lo verifica y no se añade la deriva; si E1 se limita al estado recién calibrado, E4 aporta un modelo temporal y se retira de E1 la parte solapada o se restringe el alcance (F-08, por nivel).

---

## 9. Incorporación al presupuesto sin doble conteo

### 9.1 Mapa del presupuesto GUM de laboratorio

| Fuente | Sustituye o añade | No se suma otra vez |
|---|---|---|
| s_r y s_d de E1 | Sustituyen las tres ocasiones provisionales, en el mismo nivel y estado | s_r histórico, s_E, s_I adicional, especificación de repetibilidad del manual |
| s_I en una sola fila | Repetibilidad y ocasión conjuntas, con su ν | Filas separadas de s_r y s_d |
| Centro del sesgo | MS_B/(pn), con la referencia común una vez | Otro u(b̂) que vuelva a incluir u_ref |
| Fotómetro, cilindro, MFC, GPT | Cadena real con covarianzas, sin dividir las fuentes comunes por √N; la corrección T/P del fotómetro va dentro de u_ref | Componentes ajenas a la cadena; U ya convertidas que se dividen por k otra vez |
| b_st de E2 | Vía A o B; alcance térmico explícito; incluye T_celda por la caseta (O3) | El efecto térmico completo sobre s_d bruto; b_gt o T_celda adicional para el mismo efecto |
| T_gas y P en O3 (E5) | Vía B (b_gt, b_gp con el rango de F-00) y, si es otro mecanismo, la vía A de deriva del sensor | c·Δq ideal más b para el mismo mecanismo; la P natural ya incluida en la covariable de E1 |
| u_l de E3 | Evidencia de falta de ajuste; componente solo en un modelo que no la contenga | Residuos de curva añadidos a s_r, s_d y u(b̂) de A |
| Deriva de E4 | Modelo temporal fuera del alcance de E1 o validación de cobertura; deriva de sensores internos | Deriva total, deriva corregida de cero y desplazamiento de cero como independientes |
| Ruido de E0 | Diagnóstico y configuración | Ruido más una repetibilidad que ya lo contiene; límite de detección |
| Resolución | q/√12 si el modelo lo requiere y q está confirmado | Cuantización ya representada en la dispersión |
| η del convertidor | η explícita o efecto empírico, según la configuración | η corregida dos veces; u_EC + u(η) para lo mismo; precisiones de NO y NOx además de la diferencia emparejada |
| Cero de CO | Corrección y u del cero de referencia, por separado | El mismo cero como sesgo, intercepto y término independiente |

Las fuentes correlacionadas se combinan con u_c² = Σc_i²u_i² + 2Σ_{i<j}c_ic_j·cov(x_i, x_j) o por propagación conjunta. Un coeficiente desconocido, una impureza no certificada o una influencia pendiente no se sustituyen por cero: se informa un subtotal limitado, no una U completa.

### 9.2 Correspondencia con el Anexo E (formato de la norma)

La fórmula (E.3) suma en cuadratura las componentes de la Tabla E.2 más u_cg, al nivel del valor límite, y U = 2u_c (E.4). Es un presupuesto distinto de la variante A: no se mezclan filas de uno y otro.

| Componente de la Tabla E.2 | Fuente en este protocolo | Estado |
|---|---|---|
| u_r,z, u_r,l (E.6–E.10) | E0: 20 mediciones individuales a cero y a c_t; t_r y t_f | Ejecutable |
| u_l (E.11) | E3: r_max | Ejecutable |
| u_gp (E.15) | E5-O3 (paso 4a) | O3 condicionado a la autorización; NO2, SO2 y CO no ensayados |
| u_gt (E.16) | E5-O3 (paso 3) | O3 ejecutable; NO2, SO2 y CO no ensayados |
| u_st (E.17) | E2 a 20/25/30 °C con el rango de uso | Ejecutable, con el alcance térmico declarado |
| u_V, u_H2O, u_int, u_av, u_Δsc | Ninguna | Pendientes; no se ponen a cero |
| u_EC (solo NO2; EN 14211, Tabla E.2, nº 21, fórmula E.28) | E5-NO2 (η) | Ejecutable |
| u_cg (E.26) | Certificados y dilución (F-00) | Ejecutable |

Mientras haya componentes pendientes, el resultado en formato EN se informa como **parcial**, y no se declara W ≤ W_req.

---

## 10. Orden de ejecución, esfuerzo y consumibles

### 10.1 Dependencias y Gantt

Las semanas C1–C7 son semanas de campaña **tras liberar cada gas**; los cuatro no se liberan necesariamente a la vez. «●» indica actividad programada y «→» continuación según el intervalo real.

| Actividad | Mes 0–1 | C1 | C2 | C3 | C4 | C5 | C6–C7 | Después | Puerta de salida |
|---|---|---|---|---|---|---|---|---|---|
| F-00, certificados, montaje y criterios; consulta HORIBA (APOA) | ● | | | | | | | | Sin trazabilidad ni límites seguros no hay aceptación |
| E5-SO2, E5-CO, E5-NO2; línea base y sensores de O3 | ● | ● si hace falta | | | | | | | Estado final apto |
| E0 final | | ● | | | | | | | τ y ventana aprobados |
| E2 | | ● | ● si hace falta | | | | | | Modelo térmico y vía A/B |
| E1 (12 ocasiones) | | | ● | ● | ● | ● | ● si se amplía | | ν y condiciones representadas |
| E3 (tres jornadas; SO2 consecutivas) | | | | ● | | ● si hace falta | ● si hace falta | | Sexto nivel real |
| E5-O3, T_gas (y P si está autorizada) | | ● | ● | | | | | | No perturbar T o P durante E1 |
| E4 | | ● | ● | ● | ● | ● | → | → | «As found» antes de ajustar |
| Cálculo, revisión y presupuesto | | | | | | ● | ● | Actualizar con E4 | Sin solapamientos |
| Campo e interferentes | Preparar | | | | | | | ●, fuera del protocolo | F01–F04 del informe |

Los cambios térmicos y de presión de E2 y E5 se hacen fuera de las ocasiones de E1, y el equipo se reequilibra antes de volver. Si una intervención cambia el estado, se revisa qué parte de E0–E4 debe repetirse.

### 10.2 Esfuerzo estimado

**SUPUESTO:** 1 día-analista (d-a) = 8 h; un analizador por montaje. Las doce ocasiones de E1 se reservan como jornadas completas aunque las horas activas sean menos.

| Actividad | O3 | NO2 | SO2 | CO | Base |
|---|---:|---:|---:|---:|---|
| E0 | 1 | 1 | 1 | 1 | Cuatro ciclos de respuesta y tres series |
| E1 | 12 | 12 | 12 | 12 | 12 ocasiones × 9 presentaciones |
| E2 | 4 | 6 | 4 | 4 | Dos circuitos, diez mesetas; más GPT en NO2 |
| E3 | 3 | 3 | 3 | 3 | Tres jornadas de 30; NO2, comprobar capacidad |
| E4 | 2 | 2 | 2 | 2 | Seis extremos y controles del intervalo |
| E5 | **5** (+1,5 si se autoriza P) | 3 | 4 | 2 | O3: consulta, línea base y sensores (1); T_gas, diez mesetas de ≈1,5–2 h (2,5); análisis (1,5). NO2: GPT. SO2: S0–S3. CO: dos días |
| Análisis y entrega | 2 | 2 | 2 | 2 | ANOVA, ajustes, propagación, mapa F-08 |
| **Total básico** | **29** | **29** | **28** | **26** | **112 d-a** (113,5 con P en O3) |

**Exclusiones:** reparación y espera de servicio o certificados; recalibración de auxiliares; repeticiones por fallo; ampliación de E1 por ν insuficiente; cuarto nivel de E1; QC térmico y sexto nivel térmico; interferentes y campo; más controles de E4; matrices de NO/NOx que no quepan en E3. 112 d-a equivalen a unas 56 jornadas de dos analistas a tiempo completo, antes de las restricciones de montaje: no se promete completar los cuatro gases en un mes.

### 10.3 Consumibles y recursos limitantes

**Por gas:** O3, aire cero, horas de fotómetro y generador, equipo para termostatar el tramo de E5 y depuradores. NO2, consumo alto de NO y de cero (GPT, NO en exceso, purgas ≥30 min), con autonomía para no agotar el cilindro durante un par de E4 y cambios de botella solapados. SO2, purgas por adsorción y retorno desde span, con líneas compatibles. CO, cero habitual, fuente independiente, gas para los niveles bajos y oxidador. Hay que confirmar si Environics 6103, Sabio y ZNV-7 son físicamente los mismos en varios planes, reservar turnos y comprobar el cero tras cada cambio de gas.

Antes de empezar: V ≈ ΣQ·t por fase (transporte, purga, espera y referencias incluidos), en la misma base T/P y con una reserva aprobada. Se registran la presión inicial y la final, y se prevé un cilindro alterno certificado. Sin caudales ni volúmenes no se estima un número de botellas.

---

## 11. Plantillas de registro

Cada tabla define columnas; se crean tantas filas como pida la matriz. Una ausencia se escribe «no disponible», nunca 0, y se conservan unidad y precisión originales.

### F-00: autorización y configuración (una ficha por gas y campaña)

Cada campo se completa con su valor, la evidencia y la aprobación, antes de la aceptación:

1. Gas, campaña, analizador, modelo y serie.
2. Mensurando, punto, base seca o húmeda, unidad, ventana.
3. Rango, resolución, firmware, filtro, integración, compensaciones, autocero desactivado.
4. Patrón o cilindro: certificado, concentración, U, k, ν, estabilidad, fechas, presión mínima.
5. Calibrador, MFC, fotómetro y cero: ID, certificado, intervalo calibrado de cada MFC frente al caudal requerido.
6. Diagrama, caudales, bases T/P, puerto y venteo.
7. Sensores T_caseta, T_gas, P y HR: ID, U, k, ubicación.
8. Límites autorizados de T_caseta, T_gas, P, caudal y tensión.
9. E2: consignas. E5-O3: Tg−/Tg0/Tg+, margen de punto de rocío, autorización de P (sí/no), P−/P0/P+, variable de P usada por el analizador (PUMP o AMBIENT) y fuente de cada una; rango anual de P y T_gas del sitio.
10. Respuesta escrita del fabricante (compensación T/P, diagrama V1016118A, RS-232C, sensores).
11. Cero, QC, span y sexto nivel; QC de SO2 conciliado; c_t y valor límite l con su fuente (Directiva).
12. u_obj por nivel; ε_estab; límites de error, deriva y retorno con su fuente; criterios EN adoptados o no.
13. Calentamiento del fabricante; τ provisional y final.
14. Calibración: ID, fecha y hora; intervalo de uso, verificación y ajuste.
15. GPT: método, impureza, rango NO/NOx, η corregida o no; CO: fuente de cero independiente.
16. Calendario, sorteo y semilla; vía térmica A/B; regla de k (§2.4).
17. Decisión del responsable técnico, fecha y registro.

### F-01: presentación (una fila por ventana; tres bloques enlazados por ID_presentación, todos obligatorios)

Bloque 1, identificación y datos: ID_presentación · Gas / estudio / campaña · Ocasión / circuito / meseta · Fecha · Analista · Orden / repetición · Nivel / unidad · Inicio y fin de ventana · Llegada del gas / fin de estabilización · X_ref · Y · E = Y − X · s_ventana / N / cadencia · Archivo / filas.

Bloque 2, condiciones: ID_presentación · T_caseta media/mín/máx · Consigna · T_gas en la entrada · CELL (O3) / T interna · PUMP / AMBIENT (O3) o P interna · Barómetro externo · HR / punto de rocío · Tensión · ID de sensores · Caudales y base · t de estabilización.

Bloque 3, estado y validez: ID_presentación · ID_calibración · Cilindro / certificado / presión · Aire cero / fuente / oxidador · Calibrador / MFC / fotómetro · Rango / filtro / compensaciones · Alarmas / mantenimiento · η vigente / corrección · Incidencia / validez / motivo · Revisión.

Una variable interna no exportable se anota como «no disponible», con referencia a la consulta al fabricante; la consigna no se copia como si fuera una medida. En O3, la columna de cilindro lleva «no aplica: generación fotométrica».

### F-02: eventos, transiciones, ajustes e incidencias

Columnas: ID_evento · Gas / campaña · Inicio-fin · Analista · Estado antes / después · Cambio de nivel, T o P · Purga / estabilización · As found / as left · Calibración anterior / nueva · Mantenimiento / alarma / causa · Datos afectados · Acción / autorización / repetición.

### F-03: GPT y convertidor (una fila por secuencia)

Columnas: ID_secuencia · Día / analista · Inicio-fin · Nivel NO2 · NO init / fin / retorno · NOx init / fin / retorno · NO2 de salida · b_NO,día / u / ν · NO2,imp / u / fuente · ΔNO / ΔNOx / cov · η / u / ν · T del convertidor / firmware · Caudal / exceso de NO / purga · Validez / IDs.

### F-04: linealidad (una fila por nivel y jornada)

Columnas: Gas / jornada / analista · Nivel / X medio · n válidas · Ȳ / s_Y · Error medio / u / ν · a / b / cov / método · Residuo absoluto · Residuo relativo (no en cero) · r_z / r_max · SS_PE / SS_LOF / ν · u_l y origen · Decisión / IDs.

### F-05: deriva (una fila por par y nivel)

Columnas: Gas / par / nivel · Analistas · t0 / t1 / Δt · Calibración / cilindro en t0 y t1 · X, Y, E inicial y final · D_0 · D_s total / corregida · Cambio de sensibilidad · u(D) / ν / cov · Condiciones (O3: CELL, PUMP, AMBIENT) · Uso entre controles · As found / as left / acción · IDs.

### F-06: temperatura y presión (una fila por meseta y nivel, y una por contraste de sensor)

Columnas: Gas / estudio / factor · Circuito / meseta / analista · Inicio-fin / estabilización · Consigna / medido / u · Nivel / n / error medio / s · T_caseta / T_gas en la entrada / CELL / PUMP / AMBIENT / HR · Retornos y pesos · ΔE / ΔT o ΔP · ∂T_celda/∂T_gas · b con signo / u / ν · κ (diagnóstico) / histéresis / cov · Vía A/B / IDs / decisión.

### F-07: serie temporal y ruido

Columnas: Archivo / suma de verificación · Gas / nivel / configuración · Marca temporal y zona · X / Y / unidad · Condiciones · Cadencia / integración / filtro · τ / estabilidad / huecos · s / tendencia / autocorrelación · N / N_eff / ν · 20 individuales EN (s_r,z, s_r,ct) · Versión del cálculo.

### F-08: resultados y mapa de fuentes

Columnas: Gas / equipo / campaña · Nivel / dominio térmico y temporal · Estudio / mecanismo · Estimador y signo · u / distribución / divisor · Sensibilidad · Contribución · ν / método · Correlaciones · ¿Sustituye, añade, valida o excluye? · Fuente solapada retirada · Presupuesto (GUM-A o Anexo E) y k (§2.4) · Archivo / revisión.

---

## 12. Aceptación del estudio y entregables

### 12.1 Aceptación de la evidencia

Se distingue entre un **estudio bien ejecutado** y un **equipo con buen desempeño**: una campaña válida puede demostrar que el instrumento no es apto, y se informan ambos resultados.

Condiciones de cierre: F-00 aprobado antes de medir; E5 cerrado y sin mezclar estados; E1 con 12 días (6 por analista) y presentaciones independientes; ν(s_d) evaluado y ampliado si procede (§5.3); E2 con retornos y vía A/B; E3 con seis niveles reales, r_z y r_max; E4 con tres pares y un intervalo real «as found»; E5 completo (O3: respuesta del fabricante, sensores, b_gt, y b_gp o limitación); variante A o alternativa aprobada, nunca A + B; mapa F-08; recálculo independiente y k según §2.4. La conformidad requiere un criterio y una regla de decisión aprobados antes; un sesgo o un R² no la sustituyen.

Si una influencia esencial queda pendiente, se entregan la evidencia obtenida y un alcance reducido, sin forzar un «cumple» ni rellenar con ceros.

### 12.2 Tabla de resultados para actualizar §5 de los planes

Una fila por gas y nivel (cero, QC y span), y una para el sexto nivel con el alcance obtenido. Los niveles intermedios de E3 se entregan sin atribuirles un s_d no medido.

| Gas / serie | Campaña / estado / fechas | Nivel / X real | p / n / N | τ / ventana | b̂ / corrección / u(b̂) | s_r / ν | s_E / ν | MS_B / MS_W | s_d / ν | s_I | u_ref y covarianzas | u_q | Extras (F-08) | u_c / ν_eff / k / U | % (solo si C ≠ 0) | Dominio T/P/tiempo y limitaciones |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | | | | | | | | |

**Se entregan además:** las tablas auxiliares de E0–E5 (las que derivan de F-01 a F-08 y, si se pide, el formato del Anexo E marcado como parcial); exportaciones originales inmutables con diccionario de datos; certificados y configuración; memoria de cálculo reproducible con la versión del software; revisión independiente; propuesta de actualización de §5 y §5bis de cada plan. Los planes y el Excel se actualizan después, con control de cambios.

---

## 13. Riesgos y mitigaciones

| Riesgo | Mitigación y parada |
|---|---|
| Certificado ausente, cilindro de CO mal asignado, serie de NO2 errónea | F-00 bloqueante; cotejar etiqueta, certificado y diagrama |
| SO2 inestable o mantenimiento a mitad de campaña | E5-SO2 previo; campaña nueva si cambia el estado |
| Cero de CO contaminado, autocero no registrado, dilución 1:2026 fuera del MFC | Fuente independiente, datos brutos, autocero desactivado; dos etapas o cilindro bajo |
| Sin respuesta de HORIBA, P no autorizada o PRE1 | b_gt empírico; sin ensayo de P; limitación declarada |
| Referencia de O3 afectada por T_gas o pérdidas | Referencia aguas arriba y comprobación a Tg0 |
| NO2 asignado y medido por el mismo sistema; NO insuficiente a 475 | Modelo conjunto con covarianzas; rango NO/NOx en F-00 o nivel reducido |
| T de caseta, gas y celda confundidas; E2 calienta el patrón | Sensores separados, canal único, patrón fuera de la cámara |
| Autocorrelación, copias, analista confundido con semana | τ verificado, control de duplicados, diseño escalonado y sorteo |
| Memoria o adsorción; agotamiento de gas | Purga demostrada, retornos; autonomía y solapamiento |
| Aceptar por R² o eliminar atípicos; sumar fuentes o mezclar k | Criterios previos, registro de exclusiones, F-08, §2.4 |
| Extrapolar del banco al promedio horario | C06–C08 y F01–F04 abiertos |
| Riesgo químico | Procedimiento local, extracción y venteo, detección, personal autorizado, parada ante fuga |

**Resultado esperado:** evidencia suficiente para recalcular una incertidumbre de banco por analizador, nivel y estado real, con las componentes identificadas y la cobertura justificada; o, si el desempeño o los datos no lo permiten, una limitación de alcance y un plan de acción. Nunca una cifra completa aparente obtenida rellenando faltantes con valores no verificados.

---

## 14. Alineación EPA: criterios que afectan E0–E5 y la aceptación

La matriz siguiente resume *QA Handbook Volume II*, Appendix D, rev. 1 (03/2017), PDF pp. 5–15. Es una plantilla de MQO para redes: “critical”, “operational” y “systematic” son categorías distintas; la columna de fuente señala criterios CFR y también recomendaciones. No sustituye F-00 ni implica aplicabilidad contractual. Citas de página corresponden al PDF; véase el registro detallado `verificacion_EPA_TRANSV.md`.

| Gas | QC unipunto crítico y cero/span | Frecuencia | Verificación multipunto / auditoría | Precisión y sesgo sistemáticos |
|---|---|---|---|---|
| O3 | QC ±7,1 % o ±1,5 ppb, lo que sea mayor; deriva cero ≤3,1 ppb/24 h y ≤5,1 ppb (>24 h–14 d); span ≤7,1 % (p. 5) | QC y cero/span cada 14 d | 0+4 puntos ascendentes; <2,1 % o <1,5 ppb de la recta, lo mayor; slope 1±0,05 es recomendación. Calibración/verificación tras eventos indicados y 182 d (manual quincenal) o 365 d (cero/span continuo diario) (p. 5). Evaluación anual de desempeño por sitio; NPAP 20 % de sitios/año (p. 5). LDL anual <0,005 ppm rango estándar/<0,002 ppm bajo (p. 6). La fuente remite a 40 CFR Part 50 Appendix D, no suministrado: **verificar en esa fuente**, no afirmar que se revisó el método O3. | CV <7,1 % (90 % CL), sesgo <±7,1 % (95 % CL), anual/cuando proceda (p. 7) |
| NO2 | QC ±15,1 % o ±1,5 ppb, lo mayor; deriva cero ≤3,1 ppb/24 h y ≤5,1 ppb (>24 h–14 d); span ≤10,1 % (p. 11) | QC y cero/span cada 14 d; Appendix D también lista eficiencia convertidor durante multipunto/auditoría cada 14 d (p. 11) | 0+4 ascendentes; <2,1 % o <1,5 ppb de recta, lo mayor; 182 d/365 d según tipo de chequeo (p. 12). Evaluación anual por sitio y NPAP 20 %/año (p. 11); LDL anual <0,01 ppm (p. 12). | CV <15,1 % (90 % CL), sesgo <±15,1 % (95 % CL), anual/cuando proceda (p. 13) |
| SO2 | QC ±10,1 % o ±1,5 ppb, lo mayor; deriva cero ≤3,1 ppb/24 h y ≤5,1 ppb (>24 h–14 d); span ≤10,1 % (p. 14) | QC y cero/span cada 14 d | 0+4 ascendentes; <2,1 % o <1,5 ppb de recta, lo mayor; 182 d/365 d según tipo de chequeo (p. 14). Evaluación anual por sitio y NPAP 20 %/año (p. 14); LDL anual <0,002 ppm estándar/<0,001 ppm bajo (p. 15). | CV <10,1 % (90 % CL), sesgo <±10,1 % (95 % CL), anual/cuando proceda (pp. 15–16) |
| CO | QC ±10,1 %; deriva cero ≤0,41 ppm/24 h y ≤0,61 ppm (>24 h–14 d); span ≤10,1 % (p. 8) | QC y cero/span cada 14 d | 0+4 ascendentes; <2,1 % o <0,03 ppm de recta, lo mayor; 182 d/365 d según tipo de chequeo (p. 8). Evaluación anual por sitio; NPAP 20 %/año (p. 8). LDL anual <0,4 ppm estándar/<0,2 ppm bajo (p. 9). | CV <10,1 % (90 % CL), sesgo <±10,1 % (95 % CL), anual/cuando proceda (pp. 9–10) |

**Rangos de QC de la plantilla:** 0,005–0,08 ppm (5–80 ppb) para O3, NO2 y SO2; 0,5–5 ppm (= 0,5–5 µmol/mol) para CO (O3 p. 5; NO2 p. 11; SO2 p. 14; CO p. 8). El QC de diseño actual para CO es 5 µmol/mol (= 5 ppm), en el límite superior del intervalo de QC mostrado; confirmar rango, propósito y criterio antes de adoptar ese MQO. Para NO2, se documentan en el material cliente ±10,1 % y ±15,1 %: el primero es más estricto en porcentaje que el QC EPA ±15,1 % o ±1,5 ppb, el segundo coincide con el porcentaje EPA; resolver cuál rige y su fuente antes de aceptación.

**Criterios complementarios de auditoría:** evaluación anual de desempeño, niveles 3–10 <15,1 % para los cuatro gases; niveles 1–2 <15,1 % o límite absoluto <1,5 ppb para O3/NO2/SO2, y <0,031 ppm para CO. Auditoría federal NPAP: 20 % de sitios por año; niveles 1–2 <1,5 ppb (O3/NO2/SO2) o <0,031 ppm (CO), otros niveles <10,1 % para O3 y <15,1 % para NO2/SO2/CO (O3 p. 5; CO pp. 8–9; NO2 p. 11; SO2 p. 14). Ruido/LDL anual: O3 ruido <0,0025/<0,001 ppm y LDL <0,005/<0,002 ppm (estándar/bajo, p. 6); CO <0,2/<0,1 y <0,4/<0,2 ppm (p. 9); NO2 ruido <0,005 y LDL <0,01 ppm (p. 12); SO2 ruido <0,001/<0,0005 ppm y LDL <0,002/<0,001 ppm (p. 15). La prueba de LDL se recomienda para confirmar el límite y obtener ruido; verificar la categoría de rango y aplicabilidad FRM/FEM.

### 14.1 Consecuencias por estudio y criterio de aceptación

- **E0 — ruido/detección:** el ruido y LDL de Appendix D se verifican anualmente en el programa de monitoreo (O3 p. 6; CO p. 9; NO2 p. 12; SO2 p. 15). Son distintos del ruido de ventana, s_r y el criterio interno de estabilidad de E0; no se añaden como contribuciones automáticas. Si se declara LDL del equipo o del método, F-00 debe indicar rango y evidencia. El test de LDL se recomienda en la plantilla para confirmar el límite y obtener ruido.
- **E1 — precisión:** el ANOVA de las 12 ocasiones sigue siendo estudio GUM de precisión intermedia de banco. Los criterios sistemáticos EPA son CV de QC de red con 90 % CL y sesgo con 95 % CL, calculados anualmente/cuando se requiera para valores de diseño (O3 p. 7; CO pp. 9–10; NO2 p. 13; SO2 pp. 15–16). No validar ni rechazar E1/H4 con esos porcentajes ni con una prueba t; establecer un análisis longitudinal separado si aplica monitoreo regulatorio.
- **E2 — ambiente:** Appendix D clasifica como operativos los datos horarios de temperatura de shelter: rango general 20–30 °C (o rango más restrictivo aplicable al instrumento), control diario SD <2,1 °C en 24 h y verificación del dispositivo cada 182 d (O3 p. 5; CO p. 8; NO2 p. 11) o 180 d (SO2 p. 14). No equivale al ensayo de sensibilidad E2 ni al criterio EN de aprobación de tipo. El intervalo del cliente 20–30 °C sigue pendiente de identificar como variable y alcance.
- **E3 — linealidad:** los criterios de verificación del Handbook (0+4 ascendentes, desviación <2,1 % o límite absoluto alternativo) no son iguales al r_max/r_z de EN ni a los residuos del modelo GUM. EPA es más exigente que el criterio EN de 4 % en el componente relativo; en el cero y niveles bajos, la comparación depende de la alternativa absoluta EPA (1,5 ppb para O3/NO2/SO2; 0,03 ppm CO) frente a r_z EN (5 ppb para los tres primeros; 0,50 µmol/mol CO). Las métricas no tienen definición idéntica y no se comparan como equivalentes. La matriz de seis niveles de E3 es mayor que los cuatro puntos ascendentes de verificación EPA; no cambia el criterio de aceptación hasta aprobación de F-00.
- **E4 — deriva/frecuencia:** E4 a 24 h, tres pares, es estudio local y no reemplaza el zero/span check quincenal. Si se adopta el criterio EPA, registrar cero y span antes/después y seguirlos en intervalos reales; no extrapolar los límites de 24 h a >24 h–14 d. La frecuencia de calibración de Appendix D es 182 d con chequeo manual quincenal o 365 d cuando cero/span se hace continuo diariamente. El esquema actual de E4 cubre un intervalo de uso real, pero aún no hay evidencia del historial requerido.
- **E5-SO2:** 40 CFR Part 50 App. A-1 es el método UVF de fluorescencia ultravioleta (§§1.1–2.1, PDF p. 1). §§4.1–4.2.9 (PDF pp. 2–4) prescriben dilución de patrón de transferencia SO2 ≥10 ppm en N2 trazable NIST; flujos de patrón/aire con control y medición ±2 %; cero limpio, <0,1 ppm de aromáticos y O2/N2 aproximadamente ambiente; ajuste estable de cero; span ≈80 % URL; varias concentraciones adicionales y al menos cinco concentraciones uniformes sugeridas; desviación máxima ≤2 % de la mayor concentración. Las seis concentraciones del protocolo (0,100,200,300,400,475 nmol/mol) incluyen un span de 400 (=80 % de la escala configurada 500) y más puntos que los sugeridos; 475 es adaptación del diseño. No puede declararse el SOP del cliente consistente hasta revisar certificados, MFC, dilución, cero, caudales y curva.
- **E5-CO:** 40 CFR Part 50 App. C establece el método NDIR por absorción infrarroja no dispersiva (§§1.1–2.1, PDF p. 1), con H2O y CO2 como potenciales interferentes (§3.1, PDF p. 2). §§4.1–4.4.7 (PDF pp. 2–4) permiten dilución dinámica de cilindro certificado o varios cilindros certificados; flujos de dilución ±2 % trazables, aire cero <0,1 ppm CO y CO2 en patrón cuando el analizador sea sensible (con excepción indicada para dilución ≥100:1 y aire cero con CO2 ambiental); span ≈80 % URL, ≥3 puntos adicionales uniformes sugeridos y desviación ≤2 % de la concentración máxima. E3 propuesto (0,10,20,30,40,47,5 µmol/mol) tiene seis puntos, el 40 equivale a 80 % del rango configurado y el diseño supera el mínimo sugerido. La dilución a 1/5 µmol/mol del cilindro declarado debe probarse con caudales efectivamente calibrados; la consistencia del procedimiento ejecutado sigue pendiente.
- **E5-NO2:** App. D p. 11 resume eficiencia del convertidor >96 % y recomienda rango 96–104,1 %, citando 40 CFR Part 50 Appendix F. Ese procedimiento CFR no se proporcionó; mantenerlo como “verificar en 40 CFR Part 50 Appendix F / certificado de aprobación de tipo”. No reemplazar la secuencia EN 14211 ni declarar que el 97,37 % histórico cumple o incumple por esa fila de resumen.

### 14.2 Discrepancia del formato y regla de decisión

El formato del cliente emplea ±7,1 % en O3 y ±10,1 % en NO2, SO2 y CO; el material revisado también deja en conflicto para NO2 los límites ±10,1 % y ±15,1 % entre campos/texto. Comparación con la fila **QC unipunto**, no con la tabla de sesgo/precisión:

- **O3:** el porcentaje coincide con Appendix D, pero el formato omite el límite alternativo ±1,5 ppb; aplicar el mayor de ambos límites según la tabla EPA.
- **NO2:** Appendix D fija ±15,1 % o ±1,5 ppb, lo mayor. El ±10,1 % del formato es más estricto en porcentaje; verificar su procedencia y si se mantiene como criterio interno/contractual más estricto, no atribuirlo a EPA.
- **SO2:** Appendix D fija ±10,1 % o ±1,5 ppb, lo mayor. El porcentaje coincide; falta considerar el límite absoluto alternativo.
- **CO:** Appendix D fija ±10,1 %; coincide con el formato para el QC unipunto.

La tabla de sesgo de red no debe usarse como banda de aceptación de E1 ni como sustituto de una regla con incertidumbre. Incorporar a F-00 la fuente y el alcance del criterio escogido, la magnitud que se compara y el tratamiento de incertidumbre/riesgo. Si el propósito es declarar cumplimiento regulatorio, obtener y verificar el texto primario de 40 CFR Part 58 Appendix A; el Handbook solo resume métodos y umbrales. Para O3, también verificar 40 CFR Part 50 Appendix D, que no está disponible aquí. Los presupuestos y U existentes no se recalculan en esta actualización; cualquier cambio de tolerancia, frecuencia, corrección, intervalo de deriva o aceptación de linealidad es un impacto pendiente que puede requerir revisar la decisión y el alcance.
