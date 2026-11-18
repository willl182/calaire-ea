# Registro de verificación EPA — CO

**Alcance:** `plan_incertidumbre_CO.md`; 40 CFR Part 50 Appendix C y QA Handbook Vol. II, Appendix D, revisión 1 (03/2017), plantilla CO. Se verificaron las páginas en los PDF con `pdftotext -f N -l N -layout`. Appendix D del QA Handbook (plantillas) no es 40 CFR Part 50 Appendix D. No se modificaron otros archivos ni se recalcularon incertidumbres.

## Afirmaciones revisadas

| Archivo | Afirmación original / asunto | Resultado | Cita y determinación |
|---|---|---|---|
| `plan_incertidumbre_CO.md` §2.2 | Appendix C describe medición NDIR por absorción IR y susceptibilidad a H₂O/CO₂; pueden existir filtros y compensaciones | Confirmada | 40 CFR Part 50 App. C §§2.1, 3.1, PDF pp. 1–2. Añadido que no fija la arquitectura concreta del APMA-370. |
| `plan_incertidumbre_CO.md` §2.2 | APMA-370 usa modulación con gas de referencia y el firmware linealiza la respuesta | No está | App. C §2.1 admite varias arquitecturas pero no identifica este instrumento ni su firmware (PDF p. 1). Se mantiene “verificar en el manual/datos del equipo”. |
| `plan_incertidumbre_CO.md` §2.3 | Concentración de referencia por dilución de cilindro con caudales de gas y aire cero | Confirmada | 40 CFR Part 50 App. C §§4.1.1, 4.4.6–4.4.7, PDF pp. 2, 4. Se especificó la alternativa de cilindros múltiples (§§4.1.2, 4.5, pp. 2, 4). |
| `plan_incertidumbre_CO.md` §2.3 / §5bis A.4 | Las U relativas de MFC y la ecuación de dilución no prueban por sí solas que se midieron/controlaron caudales ni conformidad integral. | **Corregida en el plan:** se añadió que las U MFC solo propagan incertidumbre bajo los supuestos declarados; no acreditan calibración ni exactitud de caudales ±2 %, trazabilidad, mezcla, flujo/manifold, aire cero o linealidad. Appendix C requiere evidencia operacional aparte; no se afirma que el procedimiento del cliente cumpla. | 40 CFR Part 50 App. C §§4.2.1–4.2.5, PDF p. 2; §§4.4.2–4.4.7, pp. 3–4. |
| `plan_incertidumbre_CO.md` §2.5 | El conjunto 0, 10, 20, 30, 40 frente a URL=50 es una curva multipunto | Confirmada | App. C §§4.4.6–4.4.7 recomienda span próximo a 80 % URL y al menos tres concentraciones adicionales equiespaciadas (PDF p. 4). El plan tiene cero y cuatro puntos ascendentes; la estructura es compatible, no prueba el resto del procedimiento. |
| `plan_incertidumbre_CO.md` §2.6, cita a 40 CFR Part 50 App. C | Appendix C es referencia regulatoria posible para CO | Corregida | App. C §§1.1, 2.3, 4 y 4.6, PDF pp. 1–5: es método FRM NDIR, sujeto a designación Part 53 para considerarse FRM; su alcance es ambient air/NAAQS. No equivale a EN ni se aplica automáticamente a toda medición local. |
| `plan_incertidumbre_CO.md` §2.6 | Part 53 contiene criterios de rango, ruido/LDL y clasificación del método. | Fuente localizada; cotejo parcial | El PDF de 40 CFR Part 53 está disponible en `docs_add/USEPA - 40 CFR Part 53.pdf`. Se verificaron §53.20 (rango, PDF p. 26), §53.23(b) (ruido, p. 29), §53.23(c) (LDL, p. 30) y tabla B-1 (p. 39). La aplicabilidad al APMA-370/alcance local y designación FRM/FEM no queda demostrada por estas citas. |
| `plan_incertidumbre_CO.md` §4, `H3!G51` | El límite de ±0,41 ppm es deriva de cero a 24 h, no aceptación genérica de lectura puntual ni QC unipunto. | Aclaración documentada; formato no modificado | En §4 se aclara que la plantilla asigna <+0,41 ppm a deriva de cero de 24 h, no a una medición puntual. El plan no acredita una prueba de deriva de 24 h; la duración/procedimiento local y cualquier cambio de la celda del Excel siguen pendientes. | QA Handbook Vol. II App. D, plantilla CO, p. 8 (“Zero/span check”); la definición de cero drift no valida la lectura local por sí sola. |
| `plan_incertidumbre_CO.md` §4 / criterios del formato del cliente | ±15,1 % puede usarse como tolerancia del QC de un punto de CO | Corregida | QA Handbook Vol. II App. D CO, p. 8: QC de un punto quincenal <±10,1 %; ±15,1 % se usa en auditoría anual en niveles 3–10. No son límites intercambiables. |
| `plan_incertidumbre_CO.md` §4 / criterios de otros gases | Aplicar a CO límites de QC ±7,1 % (O₃) o ±15,1 % (NO₂/SO₂) | Corregida | QA Handbook Vol. II App. D: O₃ p. 5, NO₂/NOx/NO p. 11 y CO p. 8. Para CO corresponde ±10,1 %; los valores de otras plantillas no se transfieren. SO₂ está en p. 14 (QC de un punto ±10,1 %) y fuera del alcance de este informe. |
| `plan_incertidumbre_CO.md` | Frecuencia y aceptación de QC de un punto y deriva cero/span | Añadida | QA Handbook Vol. II App. D CO p. 8: cada 14 días; QC <±10,1 % (rango 0,5–5 ppm); deriva cero <±0,41 ppm a 24 h y <±0,61 ppm para >24 h–14 días; span <±10,1 %. Clasificados allí como críticos. Umbral QC/rango de concentración se identifica como recomendación basada en DQO, no límite literal de CFR. |
| `plan_incertidumbre_CO.md` | Frecuencia/criterios de auditorías y calibración multipunto | Añadida | QA Handbook Vol. II App. D CO p. 8: evaluación de desempeño anual por sitio; niveles 3–10 <±15,1 %, niveles 1–2 <0,031 ppm o <±15,1 %; NPAP audita 20 % de sitios/año y fija límites por nivel. Verificación multipunto al recibir/ajustar/reparar/instalar/mover; cada 182 días (dos veces al año) si cero/span manual quincenal, o cada 365 días si cero/span continuo diario. Cuatro niveles ascendentes más cero; desviación indicada por la plantilla <±2,1 % o <0,03 ppm, lo mayor, pendiente como recomendación y no cita literal de CFR. |
| `plan_incertidumbre_CO.md` | Trazabilidad del gas, aire cero y exactitud del sistema de dilución | Añadida | QA Handbook Vol. II App. D CO p. 9; App. C §§4.2.1–4.2.2, 4.3.1–4.3.2, PDF pp. 2–3: cilindros trazables a SRM NIST, caudales dentro de ±2 %; aire cero limpio y <0,1 ppm CO. La fila App. D que pide exactitud del dilutor <±2,1 % cita un criterio recomendado de SO₂ App. A-1, por lo que no se atribuye a CO Appendix C. |
| `plan_incertidumbre_CO.md` | Ruido/LDL para rango estándar y bajo | Añadida | QA Handbook Vol. II App. D CO p. 9 presenta anualmente ruido <0,2 ppm estándar/<0,1 ppm bajo y LDL <0,4/<0,2 ppm, con carácter de recomendación y remisión a 40 CFR Part 53. La obligación/aplicabilidad exacta queda por verificar en Part 53. |
| `plan_incertidumbre_CO.md` | Precisión y sesgo anual derivados de QC de un punto | Añadida | QA Handbook Vol. II App. D CO pp. 9–10: precisión anual y según estimación de valor de diseño, 90 % CL CV <10,1 %; sesgo, 95 % CL <±10,1 %. Citas que ofrece la plantilla: 40 CFR Part 58 App. A §§3.1.1, 4(b), 4.1.2–4.1.3. |
| `plan_incertidumbre_CO.md` | Appendix C determina frecuencia mínima y aceptación de verificaciones | Corregida | App. C §4.6 delega frecuencia mínima, puntos y verificaciones a QA Handbook Vol. II, Appendix D (PDF p. 5). El texto dice “page 5 of 30”, referencia de paginación editorial anterior; la revisión 1 entregada ubica CO en p. 8 de 54. |
| `plan_incertidumbre_CO.md` §2.6 / §5 | EN 14626 es el marco del presupuesto actual y EPA solo aplica si se requiere | Confirmada | No se amplió la conclusión metrológica EN. Appendix C se limita a FRM/CO ambiente y App. D presenta validación/QC; su aplicabilidad depende del alcance contractual/regulatorio. Citas de contexto: App. C §§1.1, 2.3 y 4.6, PDF pp. 1, 5. |

## Criterios EPA aplicables al alcance CO

| Materia | Criterio/frecuencia | Clase QA Handbook | Referencia y cautela |
|---|---|---|---|
| QC de un punto | Cada 14 días; <±10,1 %; concentraciones QC 0,5–5 ppm | Crítico | QA Handbook Vol. II App. D CO p. 8; 40 CFR Part 58 App. A §3.1.1. El valor y rango del formato se identifican como recomendación basada en DQO. |
| Deriva cero/span | Cada 14 días; cero <±0,41 ppm (24 h), <±0,61 ppm (>24 h a 14 días); span <±10,1 % | Crítico | App. D CO p. 8, QA Handbook §12.3/recomendación. No confundir cero drift con QC de un punto. |
| Evaluación anual de desempeño | Anual por sitio; niveles 3–10 <±15,1 %; niveles 1–2 <0,031 ppm o <±15,1 % | Operativo | App. D CO p. 8; 40 CFR Part 58 App. A §3.1.2; recomendación AMTIC, tres concentraciones sin cero. |
| Auditoría federal NPAP | 20 % de sitios por año; niveles 1–2 <0,031 ppm; restantes <±15,1 % | Operativo | App. D CO p. 8; 40 CFR Part 58 App. A §3.1.3 y NPAP QAPP/SOP. |
| Verificación/calibración multipunto | Tras recibir/ajustar/reparar/instalar/mover; cada 182 días con ajuste manual quincenal; anual con cero/span continuo diario. Cero + 4 puntos ascendentes. | Operativo | App. D CO p. 8; remisión a 40 CFR Part 50 App. C §4. Los criterios de recta <±2,1 % o <0,03 ppm (lo mayor) y pendiente 1±0,05 son recomendación en la plantilla. Appendix C §4.4.7, p. 4, recomienda al menos tres puntos equiespaciados y desviación ≤2 % del máximo probado. |
| Cilindro, MFC y aire cero | Cilindros trazables a NIST; los caudales de gas y dilución se mantienen/miden dentro de ±2 %; aire cero limpio, <0,1 ppm CO | Operativo | App. D CO p. 9; App. C §§4.2.1–4.2.2, 4.3.1–4.3.2, PDF pp. 2–3. App. D sugiere revisar aire cero anualmente. |
| Exactitud del sistema de dilución | App. D indica <±2,1 % anual o tras fallo de QC/PE | Operativo (plantilla) | App. D CO p. 9 lo atribuye a recomendación basada en 40 CFR Part 50 App. A-1 §4.1.2 para SO₂; no es criterio CO confirmado. |
| Ruido/LDL | Anual recomendado; ruido <0,2 ppm (estándar)/<0,1 ppm (bajo); LDL <0,4/<0,2 ppm | Operativo (plantilla/recomendación) | App. D CO p. 9; remisión a 40 CFR Part 53 §§53.23(b)–(c), §53.20 Tabla B-1; revisar texto CFR y clase aplicable. |
| Precisión | Anual y según necesidad de estimaciones de valor de diseño; 90 % CL CV <10,1 % | Sistemático | App. D CO pp. 9–10; 40 CFR Part 58 App. A §§3.1.1, 4(b), 4.1.2. |
| Sesgo | Anual y según necesidad de estimaciones de valor de diseño; 95 % CL <±10,1 % | Sistemático | App. D CO p. 10; 40 CFR Part 58 App. A §§3.1.1, 4(b), 4.1.3. |

## Impactos pendientes

- Confirmar alcance FRM/FEM/NAAQS frente a la verificación de banco del plan y requisitos del contrato/QAPP; Appendix C no convierte automáticamente esta medición local en FRM.
- Conseguir manual y configuración del APMA-370 para verificar arquitectura, compensaciones, entradas aprobadas de cero/span, rango, y condiciones de muestreo.
- Confirmar certificado del cilindro, trazabilidad NIST/SRM, cero <0,1 ppm, calibración/uso de MFC dentro de ±2 %, caudales, presión/flujo del manifold, ausencia de fugas y estabilidad de gas/lectura. Ejecutar/registrar prueba de linealidad según alcance aplicable.
- Part 53 está disponible y se cotejaron §53.20 (rango, PDF p. 26), §53.23(b)–(c) (ruido/LDL, pp. 29–30) y tabla B-1 (p. 39); quedan por determinar la clase y aplicabilidad al monitor/alcance local. No se encontró en el repositorio el texto primario de Part 58 App. A; confirmar allí los requisitos vigentes aplicables. El QA Handbook es guía de validación, no reemplazo del CFR.
- Aclarar el formato del cliente: usar ±10,1 % para QC de un punto; reservar ±15,1 % para niveles de auditoría a los que aplica. Confirmar si el formato usa ±0,41 ppm correctamente como cero drift de 24 h.
- No se han aportado datos quincenales de QC, auditorías anuales/NPAP, evaluación anual de precisión/sesgo ni ruido/LDL. No se puede declarar cumplimiento.
- Si los criterios o verificaciones afectan aceptación de lecturas, validez temporal o mediciones cerca de cero, revisar la regla de decisión, el mensurando y el impacto sobre U de nivel bajo. **No se recalcularon U ni presupuestos**, y el U de 40 µmol/mol no se interpreta como MQO o tolerancia regulatoria.

## Revisión (Haiku)

Diff frente a `scratchpad/cfr/backup/plan_incertidumbre_CO.md`: un único cambio (§2.6, línea 93, sustituida; §2.7 nueva). Páginas del PDF verificadas con `pdftotext -f N -l N -layout` y los textos extraídos de App. C y App. D.

| Cambio | Veredicto | Evidencia |
|---|---|---|
| §2.6: referencias a App. C, Part 53 y Part 58 (línea 93) | correcto | App. C §§1.1, 2.3 (PDF pp. 1–2); Part 53/58 no suministrados, solo cita general |
| §2.7 principio NDIR (filtro CO, trayectoria diferencial, H₂O/CO₂) | correcto | App. C §§2.1–2.2, 3.1 (pp. 1–2) |
| §2.2 (línea 55, no cambiada): "el firmware linealiza" y "modulación con gas de referencia" | observación | App. C §2.1 no identifica el APMA-370. El texto del plan lo afirma como hecho, mientras esta tabla dice "verificar en el manual". No editado |
| §2.7 calibración: dilución, caudales ±2 %, trazabilidad NIST, manifold | correcto | App. C §§4.1, 4.2.1–4.2.5 (pp. 2–3) |
| §2.7 gas patrón SRM NIST y aire cero <0,1 ppm CO | correcto | App. C §§4.3.1–4.3.2 (p. 3) |
| §2.7 "§§4.4.5–4.4.7, pp. 3–4" | corregido a "p. 4" | 4.4.5–4.4.7 están entre los pies de p. 3 y p. 4 del texto extraído (p. 4) |
| §2.7 multicilindro §§4.5.1–4.5.3, p. 4 | correcto | App. C p. 4 |
| §2.7 80 % URL, al menos tres puntos, desviación ≤2 % | correcto | App. C §§4.4.6–4.4.7 (p. 4). URL 50 µmol/mol del libro no verificado con fuentes |
| §2.7 remisión a App. D y "page 5 of 30" | correcto | App. C §4.6 (p. 5); plantilla CO en p. 8 de 54 |
| Tabla: QC de un punto, crítico, 14 días, <±10,1 %, 0,5–5 ppm | correcto | App. D CO p. 8 |
| Tabla: deriva cero <±0,41 ppm (24 h), <±0,61 ppm, span <±10,1 % | correcto | App. D CO p. 8 |
| Tabla: evaluación anual (niveles 3–10 <±15,1 %; 1–2 <0,031 ppm) y NPAP 20 % | correcto | App. D CO p. 8 |
| Tabla: multipunto (±2,1 % o 0,03 ppm, pendiente 1±0,05 recomendación, 182/365 días) | correcto | App. D CO p. 8 |
| Tabla: cilindros NIST y aire cero <0,1 ppm | correcto | App. D CO p. 9; App. C §§4.3.1–4.3.2 |
| Tabla: dilutor <±2,1 % (atribuido a SO₂ App. A-1 §4.1.2) | correcto | App. D CO p. 9 |
| Tabla: ruido 0,2/0,1 ppm, LDL 0,4/0,2 ppm, clase operativa | correcto | App. D CO p. 9. Texto de Part 53 no suministrado |
| Tabla: precisión 90 % CL CV <10,1 %, "p. 10" | corregido a "pp. 9–10" | El criterio está en p. 9; la continuación en p. 10 |
| Tabla: sesgo 95 % CL <±10,1 % | correcto | App. D CO p. 10 |
| Discrepancia: ±10,1 % QC; ±15,1 % auditoría; ±0,41 ppm deriva 24 h | correcto | App. D CO p. 8 |
| "±7,1 % de O₃" como no transferible | correcto | App. D O₃ p. 5 |
| "±15,1 % de NO₂/SO₂" | corregido a "±15,1 % de NO₂ (p. 11)" | NO₂ ±15,1 % en p. 11. SO₂ QC es ±10,1 % (p. 14), no ±15,1 % |
| "El plan no contiene comprobaciones quincenales, auditorías…" | observación | Búsqueda textual sin resultados de QC/auditoría en el plan. No es contrastable con fuentes |
| Impacto pendiente y no recálculo de U | observación | Recomendación de gestión, no afirmación normativa |

**Registro previo:** las citas de página "NO₂/NOx/NO p. 10" y "SO₂ está en p. 13" de la fila §4/criterios de otros gases se corrigieron a p. 11 y p. 14.

**Estado de las correcciones relevantes:** §2.3/§5bis A.4 ahora aclara que la U de MFC no prueba el control/calibración de caudales ni conformidad integral; §4 distingue ±0,41 ppm como deriva de cero de 24 h y no como QC unipunto. La plantilla del cliente no se modificó y no se aportó evidencia de una prueba local de deriva de 24 h. §2.2 deja linealización por firmware y modulación como supuestos por verificar en el manual APMA-370; no se localizó ese manual en el repositorio. El PDF de Part 53 sí está disponible; las citas localizadas se consignan arriba. Part 58 App. A permanece pendiente de cotejo primario.

**Resumen actualizado:** las correcciones en planes se distinguen de cambios de Excel o evidencia operacional, que no se han ejecutado. Los criterios QC de un punto, auditoría y deriva se atribuyen a la plantilla QA Handbook; no se declara conformidad del equipo ni de la red.

## Cierre de pendientes

| Punto | Acción | Evidencia / estado |
|---|---|---|
| §2.2, APMA-370 | Se retiró el carácter factual de la modulación y linealización; quedan como supuesto a verificar. | 40 CFR Part 50 App. C §2.1, PDF p. 1, respalda el principio NDIR pero no la implementación del modelo; manual APMA-370 no localizado en el repositorio. |
| §2.3 y §5bis A.4 | Se aclaró el límite de inferencia de las U relativas MFC; no se declara que prueben caudales ±2 % ni conformidad. | App. C §§4.2.1–4.2.5 y 4.4.2–4.4.7, PDF pp. 2–4; evidencia de certificados/caudales reales pendiente. |
| §4, H3!G51 | Se distinguió cero drift 24 h de QC puntual; no se cambió el libro del cliente. | QA Handbook App. D CO p. 8; registro local de deriva 24 h no aportado. |
| Part 53 / Part 58 App. A | Se documentó disponibilidad y cotejo parcial de Part 53; Part 58 primario queda pendiente. | Part 53 §53.20 p. 26, §53.23(b)–(c) pp. 29–30, tabla B-1 p. 39; Part 58 App. A no localizado en el repositorio ni reproducido íntegramente por el Handbook. |

## Revisión final (Haiku)

Revisión de las filas «corregida»/«añadida» de `plan_incertidumbre_CO.md` (contenido actual; no hay copia previa) y de las citas contra App. C pp. 1–5 y App. D pp. 8–10. Sin recálculo de U.

| Cambio | Veredicto | Evidencia |
|---|---|---|
| `plan_incertidumbre_CO.md` §2.2, APMA-370 (firmware y modulación) | Correcto | Línea 55: ahora «SUPUESTO / verificar en el manual del APMA-370». La observación previa de esta tabla (no editado) queda resuelta |
| §2.3 y §5bis A.4: las U de MFC no prueban caudales ±2 % | Correcto | Líneas 67 y 101 del plan; A.4 (línea 314) «no acredita que Q_g/Q_a se midieran…» |
| §2.6: referencia a App. C (`H6!I16`) como método FRM | Correcto | App. C §§1.1, 2.3, 4 (PDF pp. 1–5); línea 93 del plan: FRM sujeto a designación Part 53 |
| §4 y `H3!G51`: ±0,41 ppm como deriva de cero a 24 h | Correcto | App. D p. 8: «Zero drift < +0.41 ppm (24 hr)»; línea 153 del plan |
| §4 / formato: ±15,1 % no es QC unipunto de CO; QC de 10,1 % | Correcto | App. D p. 8 (QC <10,1 %; 15,1 % en auditoría 3–10); línea 118 del plan |
| §4: O₃ ±7,1 % (p. 5), NO₂ ±15,1 % (p. 11), SO₂ en p. 14 | Correcto | Citas de página comprobadas en el PDF |
| §2.7 «Añadida»: frecuencia QC/deriva, auditorías, cilindros/aire cero, dilutor, ruido/LDL, precisión/sesgo | Correcto | Tabla de §2.7 del plan (líneas 107–116) con App. D pp. 8–10; dilutor atribuido a SO₂ App. A-1 §4.1.2 |
| §2.7: App. C §4.6 remite a App. D; «page 5 of 30» | Correcto | App. C p. 5 |
| §2.7: §§4.4.5–4.4.7 en p. 4; §§4.2.1–4.2.5 en pp. 2–3; §§4.3.1–4.3.2 en p. 3 | Correcto | Paginación comprobada |
| Fila 20 (multipunto): «semestral» | Corregido (redacción) | Plan §2.7 y App. D p. 8: cada 182 días (dos veces al año); el registro decía «semestral» |
| CO: ruido <0,2/<0,1 ppm; LDL <0,4/<0,2 ppm (App. D p. 9); Part 53 §§53.23(b)–(c), §53.20 | Correcto | App. D p. 9; Part 53 pp. 26, 29–30, 39 |
| Part 58 App. A | En observación | No hay PDF; el Handbook no reproduce las fórmulas |
