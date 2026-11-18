# Revisión crítica de §8 (E4 y E5) del protocolo de diseño experimental

**Fecha:** 2026-10-21
**Archivo revisado:** `propuesta_diseno_experimental.md`, §8.1–8.4 (líneas 431–557), con lectura de §1, §3 y §9.
**Fuentes consultadas:**
- Manual APOA-370 (`APOA-370_Operation_Manual_GZ0000051248K (1).pdf`). Las páginas indicadas son las impresas; entre paréntesis, la página del PDF (offset de 12).
- EN 14625:2012 local (`docs_add/BS EN 14625_2012.pdf`).
- Curso: `cursov2/modulos/M2_modelo_medicion.md` y `cursov2/modulos/soluciones/SOL_M2.md`.

Solo se ha modificado este archivo de salida. El protocolo no se ha tocado.

---

## 0. Hallazgos previos al procedimiento

1. **El manual no documenta compensación T/P del cálculo de O3.** Solo muestra, en ANALOG INPUT (pág. 48; PDF 60), las lecturas CELL (°C, "ambiente + 5 a 15 °C" como valor estándar), PUMP (kPa, presión de succión de la bomba, valor estándar ≤ 65 kPa) y AMBIENT (kPa, presión atmosférica). Tampoco da la resolución mostrada ni la lista de variables por RS-232. La guía RS-232C (APXX-370) y el manual de mantenimiento no están en la carpeta. El estado de compensación es, por tanto, **desconocido** y debe pedirse al fabricante. No puede asumirse ni que compensa ni que no compensa.

2. **La presión de celda no se mide directamente.** El instrumento tiene dos sensores de presión: PS_1 (bomba, PUMP) y PS_3 (atmosférica, AMBIENT). La alarma PRE1 salta si la presión absoluta de la bomba es ≥ 65 kPa (pág. 84; PDF 96). Esto sugiere que, en operación normal, la celda trabaja por debajo de unos 65 kPa absolutos, lo que es **inferencia que hay que verificar**. Si es así:
   - Los 80 y 110 kPa de EN 14625 §8.4.7 y el P0 = 101,325 kPa del ejemplo del curso no representan el equipo.
   - Un ensayo a 80–110 kPa en la celda chocaría con la alarma PRE1.
   - El coeficiente c_P a 100 nmol/mol y 60 kPa es ≈ −1,67 nmol/mol/kPa, no −0,987.

3. **T_celda sigue a la caseta.** El valor estándar "ambiente + 5 a 15 °C" implica que la celda está regulada respecto del ambiente. Con 25 °C de ambiente, T_celda ≈ 303–318 K. Esto obliga a tratar E2 (b_st) y E5-T como posibles solapes (ver §9 del protocolo).

4. **EN 14625 ya define el ensayo como sensibilidades residuales con la compensación del analizador activa.** Son b_gp (§8.4.7, ec. 6) y b_gt (§8.4.8, ec. 7). Tiene criterios de referencia en Tabla 1: |b_gp| ≤ 2,0 nmol/mol/kPa y |b_gt| ≤ 1,0 nmol/mol/K. Exige sensores internos con repetibilidad de 2 K y 2 kPa, como incertidumbre expandida (§7.7 y §7.8). Y da fórmulas de incertidumbre con el rango del sitio (Anexo E, E.13–E.16; Tabla 5). El protocolo no usa estos elementos. En cambio plantea c_T·u(T) y c_P·u(P) sin separar el caso compensado del no compensado.

---

## 1. Cómo se va a hacer el ensayo T/P de la celda de O3 (procedimiento corregido)

### 1.1 Requisitos previos (bloqueantes; van en F-00)

**A. Del fabricante (no está en el manual disponible):**
- Algoritmo de compensación: si está activa; qué lectura usa (CELL, PUMP o AMBIENT); T y P de referencia (T0, P0); si la compensación se aplica a la concentración o a la señal.
- Diagrama de flujo V1016118A (GZ9100352116A), citado en §10.5 (pág. 95) pero no incluido en el PDF. Permite saber si la celda está aguas arriba o aguas abajo de la bomba y de la restricción.
- Guía RS-232C (APXX-370): lista de variables transmitidas, con resolución.
- Exactitud y resolución de TS_1, PS_1 y PS_3, y si el usuario puede ajustarlos.
- Si la celda tiene regulación térmica y cuál es su punto de consigna.
- Autorización escrita para cualquier restrictor en el escape o cualquier variación de presión.

**B. Del manual (ya disponible):**
- CELL estándar: ambiente + 5 a 15 °C (pág. 48).
- PUMP estándar: ≤ 65 kPa (pág. 48); alarma PRE1 si ≥ 65 kPa (pág. 84).
- Caudal de muestra: estándar 0,5–0,9 L/min (pág. 48); alarma FLO1 fuera de 0,4–1,0 L/min (pág. 85).
- Presión de la muestra estable dentro de ±980 Pa; presión de escape estable dentro de ±490 Pa (panel trasero, pág. 3).
- Ambiente de operación 5–40 °C (pág. 92).
- Respuesta T90 ≤ 120 s desde la entrada (pág. 92). Esto orienta el valor provisional de τ hasta que E0 lo mida.

### 1.2 Paso a paso

**Paso 0. Documentación.** No se inicia ningún ensayo T/P sin lo indicado en 1.1.A. Si el fabricante confirma que la compensación está activa y usa la lectura X, el objetivo del ensayo es verificar el **residuo de esa compensación** y el sensor, no reconstruir la corrección completa.

**Paso 1. Línea base de 72 h, sin intervenir.** Registrar CELL, PUMP, AMBIENT, caudal, SIGNAL, LAMP, la salida de O3 y la referencia, a 1 min como mínimo. Con esto se obtienen:
- las ventanas reales de T_celda, P_bomba y P_amb;
- la correlación entre T_celda y T_amb (confirma el offset de 5–15 K);
- el rango anual de P_amb y P_bomba del sitio (EN 14625 Tabla 5 exige estimarlo; el protocolo no lo pide).

De aquí sale la ventana de P de operación (P_min, P_0, P_max), que sustituye a los 80 y 110 kPa.

**Paso 2. Contraste de sensores externos.**
- **T_amb:** termómetro calibrado junto a la toma de aire del analizador, sin contacto con la carcasa. Registrar en paralelo durante la línea base y al menos en 5 puntos con variación.
- **P_amb (AMBIENT, PS_3):** barómetro trazable a la misma altitud, en paralelo durante la línea base y en al menos 5 puntos. Regresión AMBIENT frente a barómetro: offset, pendiente, residuo y u. El usuario no ajusta el sensor (si lo permite el fabricante, se documenta).
- **T_celda (CELL, TS_1) y P_bomba (PUMP, PS_1):** no son accesibles sin servicio autorizado. Sin servicio, se usa la especificación del fabricante o se declara "no determinada", y el resultado queda limitado. Esto no se puede resolver con un termómetro en la caseta.

**Paso 3. Ensayo de temperatura de gas (adaptación de EN 14625 §8.4.8).**
- **Montaje:** el calibrador entrega el gas a ~70–80 % del rango (≈ 350–400 nmol/mol; 375 propuesto). La referencia de O3 se mide **aguas arriba** del tramo termostatizado. El tramo termostatizado es corto y va hasta la entrada del APOA. T_gas se mide en la entrada.
- **Extremos:** EN usa 0 y 30 °C. El 0 °C exige control de humedad para evitar condensación. Si no es posible, los extremos los fija F-00 dentro de lo autorizado. Tg0 = 20–23 °C (condiciones de laboratorio de EN).
- **Secuencia:** Tg0 → Tg1 → Tg0 → Tg2 → Tg0, y una segunda serie con el orden invertido. Cada meseta: T_gas estable ≥ 30 min, además de ≥ 4τ. Tres presentaciones independientes por meseta extrema.
- **Registro en cada meseta:** CELL, PUMP, AMBIENT, T_gas de entrada, T_amb, caudal, salida, referencia, cero y span.
- **Cálculo:**
  - b_gt = (C_T2 − C_T1)/(T_2 − T_1), según EN ec. (7), con C como media de las tres presentaciones.
  - Si la referencia está aguas arriba, el error respecto a ella sirve. Si no, se usa solo la concentración del analizador.
  - Se registra ∂T_celda/∂T_gas, medido con CELL. Este cociente es necesario para interpretar el resultado.
- **Benchmark sin compensar:** b_raw,gt = −(x/T_celda)·(∂T_celda/∂T_gas). Con x = 375 nmol/mol y T_celda = 308 K, si ∂T_celda/∂T_gas = 0 (celda perfectamente regulada), b_raw,gt = 0 y el ensayo mide solo el efecto del gas en la óptica.
- **Índice de compensación:** κ_gt = 1 − b_gt/b_raw,gt. κ ≈ 1 indica compensación completa; κ ≈ 0, ninguna.

**Paso 4. Ensayo de presión (condicionado).** Árbol de decisión:
- **(a)** Si el fabricante autoriza un restrictor de escape, el ensayo se hace con ΔP_bomba acotado: PUMP ≤ 65 kPa, caudal 0,5–0,9 L/min, FLO1 dentro de 0,4–1,0. Secuencia P0 → P1 → P0 → P2 → P0, dos recorridos, ≥ 4τ tras cada cambio y PUMP estable (criterio SUPUESTO, a fijar en F-00). Tres presentaciones por meseta.
- **(b)** Si no hay autorización, no se hace ensayo de presión. Se usa la regresión sobre la variación natural de P_amb y P_bomba de la línea base y de E1, con el residuo como componente.
- **(c)** Los 80 y 110 kPa de EN solo se hacen con autorización escrita y si PRE1 no salta.
- **Límite de resolución:** σ(b_gp) ≈ √(2/3)·s_ind/ΔP, con s_ind de E0 (SUPUESTO). Con ΔP = 1 kPa y s_ind = 0,5 nmol/mol, σ(b) ≈ 0,4 nmol/mol/kPa. Esto basta para distinguir compensación completa (b ≈ 0) de ausencia (b ≈ +x/P ≈ +6,25 nmol/mol/kPa a 375 nmol/mol y 60 kPa), pero no para detectar un residuo de 0,1 nmol/mol/kPa.
- **Análisis:** b_gp = (C_P2 − C_P1)/(P2 − P1) con EN ec. (6). Se calcula κ_P = 1 − b_gp/(x/P) y se repite con PUMP y con AMBIENT, para ver cuál es la variable de compensación. Un mismatch de variable produce sesgo ≈ P_celda/P_amb − 1 (≈ −40 % si P_celda = 60 kPa y P_amb = 101 kPa). Esto debería verse ya en E1, pero hay que comprobarlo.

**Paso 5. Análisis y decisión.**
- Por mecanismo (T y P, y cada uno con su κ), se elige **una sola** vía de incertidumbre (ver 1.3).
- Si κ ≥ 0,9 con b dentro del criterio de referencia, la compensación es suficiente y la contribución es el sensor residual.
- Si κ < 0,9, se trata como residuo empírico y no se añade otra vez el efecto ideal.
- Si la variable de compensación no coincide con la que describe la celda, se informa como hallazgo de diseño, no se corrige por cálculo.

**Paso 6. Registro.** Datos de la tabla 1.4 más los de F-06 corregidos (ver §3, cambio 14).

### 1.3 Fórmula de contribución (una vía por mecanismo)

Con x en nmol/mol, T en K, P en kPa:

- **Vía A (lectura usada y sensor verificado):** el firmware usa la lectura del sensor y su error se propaga como
  u_A(x) = |x/T|·u(T_lectura) para T, y u_A(x) = |x/P|·u(P_lectura) para P.
  Esta vía aplica solo si el fabricante confirma que la compensación usa esa lectura, y el sensor es el que se ha verificado. Los coeficientes c_T = x/T y c_P = −x/P son sensibilidades de la **salida compensada** a un error de la lectura. No son el efecto sin compensar.

- **Vía B (residuo empírico):** si la compensación no está verificada por su lectura, se usa el residuo medido:
  u_B(x) = |b_gt|·ΔT_sitio/√3 y u_B(x) = |b_gp|·ΔP_sitio/√3 (EN 14625 Anexo E, E.13–E.16). ΔT_sitio y ΔP_sitio son los rangos anuales de la línea base (rectangular).

- **Regla:** para un mismo mecanismo, **nunca** se suman A y B. Para la combinación, si los dos mecanismos no son independientes, se usa la covarianza.

- **Offset de sensor:** el offset no aparece en b_gp ni b_gt. Si el sensor se ha verificado contra un patrón, su offset residual se añade una vez, como u(sensor), no como un término de la vía B.

**Ejemplo numérico** (SUPUESTOS, no datos del APOA; x = 375 nmol/mol, T_celda = 308,15 K, P_celda = 60 kPa):

| Magnitud | Valor | Comentario |
|---|---|---|
| c_T = x/T | +1,22 nmol/mol/K | Sensibilidad de la salida compensada a T |
| c_P = −x/P | −6,25 nmol/mol/kPa | Sensibilidad de la salida compensada a P |
| b_raw,gt (sin compensar, ∂T_celda/∂T_gas = 1) | −1,22 nmol/mol/K | Supera el criterio de referencia 1,0 |
| b_raw,P (sin compensar) | +6,25 nmol/mol/kPa | Supera el criterio de referencia 2,0 |
| u(T_celda) = 1 K (equivale a 2 K expandida / k = 2) | u_A = 1,22 nmol/mol | Vía A |
| u(P_lectura) = 1 kPa (equivale a 2 kPa expandida / k = 2) | u_A = 6,25 nmol/mol | El término de P domina. Con verificación a 0,2 kPa: 1,25 |
| ΔP_sitio = 6 kPa, sin compensar | u_B = 21,6 nmol/mol | Inaceptable; la compensación es decisiva |
| ΔP_sitio = 6 kPa, b_gp residual = 0,1 | u_B = 0,35 nmol/mol | Equivale a κ_P ≈ 0,98 |

Comparación con el curso: el ejemplo de M2 usa x = 100 nmol/mol, T = 298,15 K, P = 101,325 kPa, u(T) = 0,15 K y u(P) = 0,05 kPa. Son datos de ejercicio, no de este equipo. Con los datos del APOA, la contribución de P puede ser ~30–100 veces mayor. Por eso no se deben reutilizar esos valores.

### 1.4 Datos a registrar

| Variable | Fuente | Resolución | Frecuencia | Uso |
|---|---|---|---|---|
| CELL (T_celda) | Lectura interna TS_1 | **No documentada**; registrar la del export | ≥ 1 min | Vía A; ∂T_celda/∂T_gas; benchmark |
| PUMP (P_bomba) | Lectura interna PS_1 | **No documentada** | ≥ 1 min | Vía A/B; P de referencia del analizador |
| AMBIENT (P_amb) | Lectura interna PS_3 | **No documentada** | ≥ 1 min | Contraste con barómetro |
| SIGNAL, LAMP, caudal | Analizador | Según export | ≥ 1 s o 1 min | Diagnóstico de la respuesta |
| O3 salida (cruda y compensada si se puede) | Analizador | Según export | ≥ 1 s o 1 min | Respuesta |
| O3 referencia | Fotómetro (con su compensación) | Según certificado | ≥ 1 min | Error |
| T_gas (entrada) | Termómetro/termopar externo | Fijar (SUPUESTO 0,1 K) | ≥ 1 min | Eje de T_gas |
| T_amb | Termómetro calibrado | Certificado | ≥ 1 min | Covariable |
| P_amb (barómetro trazable) | Barómetro externo | Certificado | ≥ 1 min | Contraste con AMBIENT |
| HR / punto de rocío | Sensor externo | Certificado | ≥ 1 min | Condensación |

La resolución de CELL, PUMP y AMBIENT no está en el manual. Hay que obtenerla del export o del fabricante. Si es 0,1 K o 0,1 kPa, la contribución de cuantización es q/√12 ≈ 0,03 (verificar).

---

## 2. Tabla de observaciones (§8.1–8.4)

Severidad: **alta** = bloquea la ejecución o invalida el resultado; **media** = el ensayo se puede hacer pero la conclusión queda débil; **baja** = redacción o precisión.

### 2.1 §8.4 E5-O3 (foco principal)

| ID | Ubicación | Problema | Corrección propuesta | Severidad |
|---|---|---|---|---|
| O-1 | §8.4, Prerrequisitos ("manual y estado de compensación T/P") | El manual no documenta la compensación T/P ni la variable usada. El prerrequisito no puede cumplirse con el material disponible. | Añadir Paso 0 (documentación del fabricante, RS-232C, flow sheet V1016118A y estado de la compensación) como bloqueante. | Alta |
| O-2 | §8.4, Prerrequisitos ("ni cambiar su calefactor") | El manual no describe ningún calefactor de celda, solo el valor estándar de CELL. | "regulación térmica de la celda (no descrita en el manual de operación) no se modifica sin autorización". | Baja |
| O-3 | §8.4, párrafo F-00 ("No se inventan aquí esas condiciones faltantes") | El ensayo no es ejecutable: no hay valores, ni método, ni regla de decisión. EN propone 0/30 °C y 80/110 kPa, y ambos chocan con restricciones (condensación, PRE1). | Dar candidatos marcados SUPUESTO (Tg0 20–23 °C; extremos de EN si son posibles) y decir que, si F-00 no aprueba valores, el bloque no se ejecuta. | Alta |
| O-4 | §8.4, tabla, fila "Presión" ("presión absoluta segura") | No hay método para variar la P de celda. El texto no dice cómo se logra ni qué límites usar. Con PRE1 (≥ 65 kPa) y estabilidad ±980/±490 Pa, un cambio a 110 kPa no es viable. | Describir las opciones del Paso 4 (natural / restrictor autorizado / EN solo con autorización) con sus límites. | Alta |
| O-5 | §8.4, tabla, fila "Temperatura del gas" | No se describe cómo se cambia T_gas ni dónde está la referencia. Las pérdidas de O3 en la línea termostatizada se confunden con el efecto del analizador. | Montaje explícito: referencia aguas arriba del tramo termostatizado; tramo corto; registro de T_gas en la entrada; comprobación de pérdidas. | Alta |
| O-6 | §8.4, "Calcular b_gt y b_gp sobre errores respecto del fotómetro" | El fotómetro tiene su propia compensación T/P. Si ve el tramo termostatizado, su error cambia con T_gas y contamina b. | Medir la referencia aguas arriba o a T constante; verificar la compensación del fotómetro; si no es posible, incluir su efecto en el presupuesto. | Alta |
| O-7 | §8.4, "Modelo físico de revisión … c_T=x/T y c_P=−x/P" | Son sensibilidades de la salida **compensada** a errores de la lectura. El efecto sin compensar es distinto (+x/P en P; −x/T·∂T_celda/∂T_gas en T). El texto no los distingue, y sin esa distinción no se puede interpretar κ. | Presentar ambas, con las vías A y B del §1.3. | Alta |
| O-8 | §8.4, F-06 y §1.2 (P_celda) | El analizador no mide P_celda. PUMP es la succión de la bomba y AMBIENT la atmosférica. No hay relación conocida con la celda. | Definir qué P se usa (PUMP, AMBIENT o estimada) y justificarla con el diagrama de flujo. | Alta |
| O-9 | §8.4 (80–110 kPa implícitos; EN §8.4.7 citada) y §1.2 | Con PUMP ≤ 65 kPa en operación normal, 110 kPa es incompatible con PRE1, y 80 kPa también puede serlo. El c_P real es ≈ −1,7, no −0,99. | No usar 101,325 kPa ni 80–110 kPa; fijar la ventana tras la línea base de 72 h. | Alta |
| O-10 | §8.4, tabla, fila "Verificación de sensores" | No hay referencia para TS_1 ni PS_1 sin servicio. "Tres puntos pertinentes… sin confundir entrada y celda" es ambiguo. | Separar: PS_3 y T_amb se contrastan en sitio; TS_1 y PS_1 solo con servicio; sin servicio, u = especificación o "no determinada" y resultado limitado. | Alta |
| O-11 | §8.4, "EN 14625 §7.7–§7.8 … no tratarlos como incertidumbres estándar sin verificar su interpretación" | El texto ya está en el PDF local: repetibilidad de 2 K y 2 kPa, como incertidumbre expandida. La duda no está justificada. | Escribir la cláusula literal y usarla como referencia de diseño, con k a confirmar. | Media |
| O-12 | §8.4 (faltan criterios) | No se citan los criterios de EN ni las fórmulas de incertidumbre con rango de sitio. | Añadir |b_gp| ≤ 2,0 nmol/mol/kPa y |b_gt| ≤ 1,0 nmol/mol/K (EN Tabla 1, ítems 4–5), con "verificar en la edición aplicable"; y u = |b|·ΔX/√3 (Anexo E, E.13–E.16; Tabla 5). | Media |
| O-13 | §8.4, "60 presentaciones cero/span por factor" y §10.2 (4 d-a) | "Presentación" no está definida (par cero/span o cero y span por separado). Con ~10 mesetas × 3 presentaciones × 2 niveles hay 60 de cada tipo. Cada meseta lleva ≥ 30 min de estabilización más las presentaciones (≈ 1,5 h por meseta, estimación propia). El esfuerzo de 4 d-a parece corto. | Definir "presentación"; recalcular el esfuerzo (6–8 d-a, estimación propia a validar). | Media |
| O-14 | §8.4, Paso de cálculo y regla de E1 | No se dice qué fracción del uso cubre E1 (rango natural de T_amb/P_amb) ni cómo se evita contar dos veces la covariable. | Regla de canal único (ver §3, cambio 10). | Alta |
| O-15 | §8.4, "Si T_celda no cambia por regulación, documentar ese resultado" | Si la celda está regulada, el test de T_gas mide otro mecanismo. Falta registrar ∂T_celda/∂T_gas para interpretarlo. | Registrar ∂T_celda/∂T_gas y usarlo en b_raw,gt. | Media |
| O-16 | §8.4, "Tres lecturas internas comparten la calibración del sensor… no se reduce por √3" | Correcto y útil. | Mantener. | (Sin cambio) |
| O-17 | §1.3, fila E5-O3 ("Cero/span con T/P controladas") | P de celda no es controlable en el montaje. "Controladas" sobrevalora lo que se puede hacer. | "Cero/span con T_gas perturbada y, si está autorizado, P_bomba perturbada". | Media |
| O-18 | §11, F-06 (campos "T_celda", "P_celda, kPa; absoluta/manométrica") y F-00 (línea "E5-O3: Tg_min/0/max, P_min/0/max") | Campos sin sensor definido. La fuente de cada P no está asignada. | Renombrar campos: CELL, PUMP, AMBIENT, T_gas_entrada, T_amb; fijar la fuente de P en F-00. | Media |
| O-19 | §9, fila "T/P O3" | "T/P internas ya incluidas en certificado del fotómetro" mezcla el fotómetro de referencia con el sensor del APOA. | Reescribir la fila por mecanismo (ver §3, cambio 15). | Media |
| O-20 | §8.4 (no hay chequeo de la variable de compensación) | Un mismatch entre la variable usada y la celda da sesgo ≈ P_celda/P_amb − 1. Puede ser grande y debería verse en E1. | Añadir el chequeo κ_P con PUMP y con AMBIENT (Paso 4). | Media |
| O-21 | §8.4, "Acondicionar el gas… comprobar que la humedad no produzca condensación" | A 0 °C la condensación es un riesgo real; no se exige punto de rocío. | Exigir punto de rocío < T_gas mínima menos margen (valor a fijar en F-00). | Baja |
| O-22 | §8.4 / §3.2 / §1.3 (uso de los valores del curso) | El protocolo no los importa, pero el lector puede hacerlo. | Añadir nota: los valores de M2 (u(T) = 0,15 K; u(P) = 0,05 kPa; P = 101,325 kPa) son de ejercicio y no aplican. | Baja |

### 2.2 §8.1 E5-NO2

| ID | Ubicación | Problema | Corrección propuesta | Severidad |
|---|---|---|---|---|
| A-1 | §8.1, "Diagnóstico del sesgo" | No hay criterio de aceptación para el sesgo a 200 nmol/mol. | Criterio en F-00 (no fijado aquí). | Media |
| A-2 | §8.1, "Propagar la razón…" (ν = 2 entre días con Satterthwaite) | Con 2 grados de libertad, t(2; 95 %) ≈ 4,3 y el intervalo es poco fiable. | Simulación o más días; reportar la incertidumbre del cociente por Monte Carlo. | Media |
| A-3 | §8.1, "No usar ν = 14 ignorando día" | "ν = 14" no se deriva en el texto. | Derivarlo o eliminarlo. | Baja |
| A-4 | §8.1, "Si A se construye sobre la diferencia final…" | Frase no operativa. | Ver §3, cambio 17. | Baja |
| A-5 | §8.1, 250/475 nmol/mol "SUPUESTO de rango 500" | Marcado correctamente. Coherente con §1.2 (rango 0–500). | Mantener la marca. | Baja |
| A-6 | §8.1, η (criterio) | No repite los umbrales de EN 14211 (η ≥ 98 % homologación; 95 % acción operativa), que están en §2.3. | Referencia cruzada a §2.3. | Baja |

### 2.3 §8.2 E5-SO2

| ID | Ubicación | Problema | Corrección propuesta | Severidad |
|---|---|---|---|---|
| B-1 | §8.2, "Análisis" (ANOVA p=3, n=3, ν_B=2, ν_W=6) | No se dice si es por nivel. Hay tres niveles (cero, QC, span). | "por nivel (cero, QC y span)". | Baja |
| B-2 | §8.2, "Criterios" ("contra límites aprobados en F-00") | No hay ningún número, y los umbrales se dejan a "verificar". | Mantener la marca; el número sale de F-00 y EN 14212. | Media |
| B-3 | §8.2, "Un tiempo de estabilización largo no se acorta porque el equipo llegue nominalmente al 90 % de señal" | Frase poco clara, sin fuente. | "El tiempo de estabilización lo fija E0 y §3.2; no se acorta por alcanzar una fracción nominal de señal." | Baja |
| B-4 | §8.2 y §1.2 (QC 80, SUPUESTO) | Marcado correctamente, pero el QC depende del estudio de precisión intermedia. | Conciliar con el estudio antes de ejecutar (ya indicado en §1.2). | Baja |

### 2.4 §8.3 E5-CO

| ID | Ubicación | Problema | Corrección propuesta | Severidad |
|---|---|---|---|---|
| C-1 | §8.3, "Prerrequisitos" y nivel de 1 µmol/mol | Desde un cilindro de 2026 µmol/mol, 1 µmol/mol es una dilución 1:2026 (5 µmol/mol es 1:405). Con MFC pequeños, la incertidumbre relativa del caudal domina y el nivel puede no ser fiable. Esto no está en el texto. | Calcular el caudal mínimo; usar dilución en dos etapas o cilindro de rango bajo certificado; registrar u(1 µmol/mol) con el caudal real. | Alta |
| C-2 | §8.3, "Disponer de una fuente de cero independiente…" | Es un prerrequisito sin fuente identificada. Sin ella, la comparación de dos ceros no da exactitud absoluta (el texto ya lo dice). | Identificar la fuente en F-00. Si no existe, el bloque queda como diagnóstico. | Alta |
| C-3 | §8.3, "±0,41 µmol/mol del libro" | Marcado como pendiente. | Mantener la marca. | Baja |
| C-4 | §8.3, "Las seis diferencias tienen ν=5" | Solo con independencia entre días, que no está demostrada. El texto lo dice. | Mantener la condición. | Baja |
| C-5 | §8.3, "Criterios" (solo F-00) | Sin criterios numéricos. | Mantener; añadir plazo de decisión en F-00. | Media |

### 2.5 §9 (coherencia con E1–E4)

| ID | Ubicación | Problema | Corrección propuesta | Severidad |
|---|---|---|---|---|
| D-1 | §9, fila "T/P O3" | Mezcla fotómetro y sensor del APOA y no separa mecanismos. | Ver §3, cambio 15. | Media |
| D-2 | §9 (sin fila para T_celda ↔ E2) | T_celda sigue a T_caseta, por lo que E2 (b_st) ya incluye su efecto. Falta la regla. | Añadir fila (cambio 16). | Alta |
| D-3 | §9 (sin fila para P ↔ E1) | E1 s_d incluye la variación natural de P_amb; E5-P no debe volver a contarla. | Añadir fila (cambio 16). | Alta |
| D-4 | §9, fila "Deriva E4" | El offset de sensores también deriva; E4 y el offset de E5 pueden solaparse. | Añadir la deriva de sensor a la fila de E4. | Media |

---

## 3. Lista de cambios concretos (texto actual → texto propuesto)

Los cambios son de §8.4 salvo que se indique otra sección. El texto actual se copia del archivo.

**1. §8.4, Prerrequisitos.**
- Actual: "**Prerrequisitos:** asignación fotométrica confirmada; manual y estado de compensación T/P; acceso a diagnósticos y sensores;…"
- Propuesto: "**Prerrequisitos:** asignación fotométrica confirmada; documentación del fabricante sobre compensación T/P (variable usada, referencias, activa o no), guía RS-232C, flow sheet V1016118A (GZ9100352116A) y estado verificado de la compensación. Sin esto no se inicia el ensayo (el manual de operación no lo describe);…"

**2. §8.4, Prerrequisitos (calefactor).**
- Actual: "No forzar físicamente la celda ni cambiar su calefactor sin autorización del fabricante."
- Propuesto: "No forzar físicamente la celda ni modificar su regulación térmica (no descrita en el manual de operación) sin autorización escrita del fabricante."

**3. §8.4, párrafo de F-00.**
- Actual: "No se inventan aquí esas condiciones faltantes."
- Propuesto: "Candidatos a aprobar en F-00 (SUPUESTO): Tg0 = 20–23 °C; extremos de T_gas 0 y 30 °C según EN 14625 §8.4.8 si la condensación se controla, o extremos autorizados por el fabricante. P: ventana obtenida en la línea base de 72 h (PUMP y AMBIENT); no se usan 80 y 110 kPa salvo autorización escrita. Si F-00 no aprueba valores, el bloque no se ejecuta."

**4. §8.4, tabla, fila "Temperatura del gas".**
- Actual: "| Temperatura del gas | Caseta, P, caudal y referencia constantes | Tg0 → Tg_min → Tg0 → Tg_max → Tg0; segundo recorrido con extremos invertidos |…"
- Propuesto: "| Temperatura del gas | Caseta, P, caudal constantes; referencia O3 aguas arriba del tramo termostatizado; tramo corto; T_gas medida en la entrada; ∂T_celda/∂T_gas registrado | Tg0 → Tg_min → Tg0 → Tg_max → Tg0; segundo recorrido con extremos invertidos; cada meseta ≥ 30 min de T_gas estable y ≥ 4τ |…"

**5. §8.4, tabla, fila "Presión".**
- Actual: "| Presión | Caseta y T_gas constantes; presión absoluta segura | P0 → P_min → P0 → P_max → P0; segundo recorrido invertido |…"
- Propuesto: "| Presión | Caseta y T_gas constantes; solo con restrictor autorizado; PUMP ≤ 65 kPa, caudal 0,5–0,9 L/min, FLO1 en 0,4–1,0; si no hay autorización, sin ensayo de P y se usa la regresión de la línea base y E1 | P0 → P_min → P0 → P_max → P0; segundo recorrido invertido; ≥ 4τ y PUMP estable tras cada cambio (criterio a fijar en F-00) |…"

**6. §8.4, tabla, fila "Verificación de sensores".**
- Actual: "| Verificación de sensores | Lecturas internas y referencia externa en ubicación válida/servicio autorizado | Tres puntos pertinentes del intervalo, sin confundir entrada y celda | Tres lecturas comparables por punto como mínimo; registrar incertidumbre del método |"
- Propuesto: "| Verificación de sensores | PS_3 (AMBIENT) y T_amb contrastados con patrones trazables en sitio; TS_1 (CELL) y PS_1 (PUMP) solo con servicio autorizado | Línea base de 72 h y al menos 5 puntos con variación para T_amb y P_amb; sin servicio, TS_1/PS_1 quedan "no determinados" y el resultado se limita | Regresión AMBIENT frente a barómetro (offset, pendiente, residuo, u); registrar incertidumbre del método |"

**7. §8.4, "Calcular b_gt y b_gp…".**
- Actual: "Calcular b_gt y b_gp sobre **errores respecto del fotómetro**, con interpolación de retorno y propagación análoga a E2; entregar signo, incertidumbre, ν y covarianzas."
- Propuesto: "Calcular b_gt y b_gp según EN 14625 ecs. (6) y (7), con las medias de la salida del analizador. Usar errores respecto de la referencia solo si la referencia no cambia con T_gas ni con P (se verifica su compensación); si no, usar concentraciones. Reportar signo, incertidumbre, ν, covarianzas, ∂T_celda/∂T_gas y el índice κ = 1 − b/b_raw, con b_raw,gt = −(x/T)·∂T_celda/∂T_gas y b_raw,P = +x/P."

**8. §8.4, "Modelo físico de revisión…".**
- Actual: "Modelo físico de revisión: x = [k_B T/(σLP)]·ln(I0/I). En el modelo sin otras dependencias, c_T=x/T y c_P=−x/P. Son sensibilidades analíticas, **no coeficientes experimentales asignados al APOA**."
- Propuesto: "Modelo físico de revisión: x = [k_B T/(σLP)]·ln(I0/I). Los coeficientes c_T = x/T y c_P = −x/P son sensibilidades de la **salida compensada** a errores de la lectura de T y P usada por el analizador (vía A). Un instrumento sin compensar tendría dependencia b_raw,P = +x/P y b_raw,gt = −(x/T)·∂T_celda/∂T_gas (referencia para κ). No son coeficientes experimentales asignados al APOA."

**9. §8.4, incertidumbre EN.**
- Actual: "EN 14625 §7.7–§7.8 contiene requisitos de medida T/P expresados como incertidumbres expandidas/repetibilidad: no tratarlos como incertidumbres estándar sin verificar su interpretación."
- Propuesto: "EN 14625 §7.7 y §7.8 piden repetibilidad de 2 K y 2 kPa como incertidumbre expandida. Se usan como referencia de diseño para los sensores internos, con factor de cobertura a confirmar. Criterios de referencia (EN 14625 Tabla 1, ítems 4 y 5): |b_gp| ≤ 2,0 nmol/mol/kPa y |b_gt| ≤ 1,0 nmol/mol/K, a verificar en la edición aplicable y aprobar en F-00. Incertidumbre por rango de sitio: u = |b|·(X_max − X_min)/√3 (EN 14625 Anexo E, E.13–E.16; Tabla 5)."

**10. §8.4, "Si T/P de E1 cubren el uso…" (cierre).**
- Actual: "Si T/P de E1 cubren el uso, no sumar de nuevo esa dispersión; si no, residualizar/corregir o limitar alcance, como en E2."
- Propuesto: "Regla de canal único: T_celda debida a T_caseta se atribuye a E2 (b_st); E5 añade solo T_gas (b_gt) y el residuo de compensación no cubierto por E2. P se atribuye a E5 o a la covariable de E1, nunca a ambas. Para cada mecanismo se usa la vía A o la vía B (§1.3), no las dos."

**11. §8.4 / §9, Paso de cálculo — "Presupuesto" del §9.**
- Ver cambio 16 para la fila de §9.

**12. §1.3, fila E5-O3.**
- Actual: "| E5-O3 | Cero/span con T/P controladas y comprobación de sensores |…"
- Propuesto: "| E5-O3 | Cero/span con T_gas perturbada y, si está autorizado, P_bomba perturbada; comprobación de sensores |…"

**13. §10.2, fila E5 específico.**
- Actual: "| E5 específico | **4** | 3 | 4 | 2 | O3: dos factores T/P y sensores, 120 presentaciones; …"
- Propuesto: "| E5 específico | **6–8** (SUPUESTO, a validar) | 3 | 4 | 2 | O3: dos factores T/P (~10 mesetas × ~1,5 h cada uno), verificación de sensores y, si procede, restrictor; “presentación” definida como par cero/span; …"

**14. §11, F-06 y F-00.**
- Actual (F-06): "| T_caseta / T_gas / T_celda / P / HR |…"
- Propuesto: "| T_caseta / T_gas_entrada / T_celda (CELL) / P_bomba (PUMP) / P_amb (AMBIENT) / HR |…"
- Actual (F-00): "E2: consignas confirmadas; E5-O3: Tg_min/0/max, P_min/0/max"
- Propuesto: "E2: consignas confirmadas; E5-O3: Tg_min/0/max, P_min/0/max y variable de P usada por el analizador (PUMP o AMBIENT), con la fuente de cada una"

**15. §9, fila "T/P O3".**
- Actual: "| T/P O3 | Sensor/compensación e influencia residual realmente no cubierta | T/P internas ya incluidas en certificado del fotómetro o todo el efecto ideal sobre salida ya compensada |"
- Propuesto: "| T/P O3 | Vía A (u del sensor, una vez) o vía B (b_gt, b_gp con su rango de sitio), una vía por mecanismo; T/P del fotómetro de referencia, una vez | Efecto ideal c·u y residuo b sobre el mismo mecanismo; T_celda ya cubierta por E2 b_st; P natural ya en la covariable de E1 |"

**16. §9, filas nuevas.**
- Añadir: "| T_celda ← T_caseta | E2 b_st (vía regulación de la celda) | b_gt o T_celda adicional sobre el mismo efecto |" y "| P natural | Covariable de E1 y, si procede, E5-P | Otra vez la misma variación de P_amb/P_bomba en s_d y en b_gp |".

**17. §8.1, "Si A se construye…".**
- Actual: "Si A se construye sobre la diferencia final del instrumento, su sesgo/s_d ya contienen el comportamiento del convertidor durante E1; separar ese efecto antes de añadir u_EC o una η explícita."
- Propuesto: mantener el sentido y añadir "(el texto deja de ser ambiguo al indicar qué η se separa)". Redacción propuesta: "Si el presupuesto A se construye sobre la diferencia final del instrumento, su sesgo y s_d ya incluyen el efecto del convertidor en E1; separar ese efecto antes de añadir u_EC o una η explícita."

**18. §8.1, ν.**
- Actual: "No usar ν = 14 ignorando día."
- Propuesto: "No usar ν = 14 (origen no derivado) ignorando el efecto día. Con 2 grados de libertad entre días, el intervalo t no es fiable: usar simulación o más días."

**19. §8.2, ANOVA.**
- Actual: "ANOVA diagnóstico con p=3, n=3, ν_B=2 y ν_W=6"
- Propuesto: "ANOVA diagnóstico por nivel (cero, QC y span) con p=3, n=3, ν_B=2 y ν_W=6"

**20. §8.2, estabilización.**
- Actual: "Un tiempo de estabilización largo no se acorta porque el equipo llegue nominalmente al 90 % de señal."
- Propuesto: "El tiempo de estabilización lo fijan E0 y §3.2; no se acorta por alcanzar una fracción nominal de señal."

**21. §8.3, prerrequisito.**
- Actual: "Disponer de una fuente de cero independiente con composición y cota/incertidumbre de CO residual documentadas."
- Propuesto: "Disponer de una fuente de cero independiente con composición y cota/incertidumbre de CO residual documentadas, y de un calibrador capaz de generar 1 y 5 µmol/mol desde 2026 µmol/mol (dilución 1:2026 y 1:405): comprobar el caudal mínimo de los MFC; si no es fiable, usar dilución en dos etapas o cilindro de rango bajo certificado."

---

## 4. Ensayo T/P propuesto, en resumen

Primero se documenta al fabricante la compensación, la variable de P y los sensores (bloqueante). Después se hace una línea base de 72 h que fija la ventana real de T_celda, P_bomba y P_amb, y se contrastan los sensores externos. El ensayo de T_gas se hace según EN 14625 §8.4.8, con referencia aguas arriba, tramo corto y extremos fijados en F-00. El ensayo de P solo se hace con restrictor autorizado; si no, la P se trata por regresión natural con E1. Con b_gt y b_gp se calcula el índice κ frente al benchmark sin compensar, y para cada mecanismo se elige una sola vía de incertidumbre (A con sensor, o B con residuo y rango de sitio). El solape con E2, E1 y E4 se resuelve con la regla de canal único.

---

## 5. Respuesta resumida

- **Cómo quedaría el ensayo T/P:** (0) documentación del fabricante como bloqueante; (1) línea base de 72 h para fijar las ventanas reales de CELL, PUMP y AMBIENT; (2) contraste de T_amb y P_amb con patrones trazables, y CELL/PUMP solo con servicio; (3) ensayo de T_gas según EN 8.4.8, con referencia aguas arriba y extremos de F-00; (4) ensayo de P solo con restrictor autorizado, si no con regresión natural; (5) cálculo de b_gt, b_gp y κ frente al benchmark sin compensar; (6) una vía de incertidumbre por mecanismo, sin sumar A y B; (7) regla de canal único con E1, E2 y E4.
- **Hallazgo 1 (alta):** el analizador no documenta compensación T/P, y la P de celda no se mide. PUMP ≤ 65 kPa y la alarma PRE1 hacen inviable el 80–110 kPa de EN y el 101,325 kPa del curso. Hay que empezar por la línea base y por la documentación del fabricante.
- **Hallazgo 2 (alta):** §8.4 mezcla sensibilidades de la salida compensada con dependencias residuales. Sin distinguir ambas no se puede interpretar el ensayo ni evitar el doble conteo con E1, E2 y E4. Hay que usar la vía A o la B por mecanismo, y el criterio de EN (|b_gp| ≤ 2,0; |b_gt| ≤ 1,0).
- **Hallazgo 3 (alta):** la referencia fotométrica puede contaminar b_gt y b_gp si cambia con T_gas o P, y el montaje de T_gas no describe dónde está. Hay que medir la referencia aguas arriba del tramo termostatizado y verificar su propia compensación.
- **Otros altos fuera de §8.4:** dilución 1:2026 para 1 µmol/mol de CO (§8.3) y falta de fuente de cero independiente (§8.3).
