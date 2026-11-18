# Validación de la entrega — M3 a M7

Estado: completa. Se revisaron las fuentes locales y se generaron los cinco Markdown, PPTX y DOCX. La comprobación integral también confirma que M1/M2 conservan 62 y 73 diapositivas respectivamente.

| Módulo | MD/PPTX/PDF | Objetivos | Párrafo máximo (palabras) | Notas | Ecuaciones PPTX y DOCX |
|---|---:|---:|---:|---:|---:|
| M3 | 88 | 5 | 48 | 88 | 74 |
| M4 | 95 | 8 | 52 | 95 | 63 |
| M5 | 150 | 8 | 38 | 150 | 170 |
| M6 | 118 | 10 | 41 | 118 | 58 |
| M7 | 85 | 7 | 42 | 85 | 107 |

## Verificación documental y técnica

La [matriz de cobertura](COBERTURA_M3_M7.md) rastrea las 24 páginas de M3–M7. Los documentos incluyen los objetivos de cada módulo, los apartados pertinentes del handout, datos y consignas del ejercicio, desarrollo del solucionario, criterios y cierre. M5 ubica su quinta página después del ejercicio; M7 ubica trabajo de equipos y revisión cruzada en sus bloques correspondientes.

Pandoc convirtió sin advertencias. `verificar.py` comprobó un encabezado y un párrafo por diapositiva, longitudes, fuentes locales, objetivos contra el módulo, orden ejercicio/solucionario, correspondencia de títulos y texto con PPTX/DOCX, notas, cantidad de ecuaciones, integridad ZIP/XML y formato 16:9.

Los recálculos independientes confirman M4 (varianza 3.0632 ppb², uc 1.750199989 ppb, U 3.500399977 ppb); las tres regresiones de M5 y sus 24 diferencias; M6 histórico, ejemplo E04 y propagación con correlaciones 0 y 0.70; y M7 (uc 0.6191252904 y U 1.2382505808 nmol/mol). Se conservan datos y script reproducible.

## Decisiones editoriales y discrepancias

- M3: FS y setpoint se explican en las consignas de linealidad y generador; se retiraron sus dos diapositivas teóricas aisladas.
- M4: se conserva el cálculo didáctico y se auditan los supuestos de periodo, presión, resolución y certificado; el resultado no se presenta como un presupuesto validado del equipo real.
- M5: se explicita la regla binaria; el certificado no modifica los límites. Se conservan originales, 24 resultados, regresiones por ciclo y límites de la interpretación de deriva.
- M6: el módulo contiene correcciones posteriores D4/D6 que SOL_M6 no integra. Los resultados del CSV se rotulan históricos; la interpretación corregida remite a E04 y la predicción de línea a E07. La tabla E04 produce intercepto 0.398, que se informa aproximadamente 0.40. Para Anexo F se adopta el total publicado: Σu²=30.4 (nmol/mol)², u_c=5.5 nmol/mol, U=11.0 nmol/mol y W=10.6 % (BS EN 14211:2012, F.4, p. física 90).
- M7: el reporte (100.1 ± 1.2) nmol/mol cumple dos cifras significativas en U. Se explica que la solución fuente (100.12 ± 1.24) usa tres cifras. La covarianza mantiene el signo negativo y k=2 se identifica como convención didáctica.

## Apertura y legibilidad

LibreOffice abrió los cinco PPTX y exportó 536 páginas: 88, 95, 150, 118 y 85. La extracción de coordenadas no detectó páginas vacías, texto fuera del lienzo ni solapamiento entre título y cuerpo según las cajas extraídas. Se revisaron muestras del mensurando M4, regresión M5, covarianza M6, propagación y reporte M7, además de M3. Una fórmula larga de M6 se repartió en tres diapositivas por contribución antes de la exportación final.

Los cinco DOCX abrieron y se exportaron a PDF de lectura de 14, 14, 22, 18 y 13 páginas; no se detectó texto fuera de página. Esos PDF de comprobación son temporales y las vistas previas entregadas corresponden a los PPTX. Las notas se conservan como texto en Word.

La inspección visual es por muestras y corresponde al renderizado de LibreOffice. Las ecuaciones nativas editables se verificaron mediante XML; no se ejecutó Microsoft PowerPoint ni Microsoft Word.

## Responsabilidades y alcance

Sol redactó M4–M7 y completó una segunda revisión de M4. Luna amplió conversión y validación y convirtió/verificó M3. Ambos modelos alcanzaron después su límite de uso; el agente principal completó revisión, correcciones, conversiones y comprobaciones de entrega.

El trabajo adapta las fuentes del curso y no actualiza normas ni modifica módulos, páginas, handout o datasets. Los tiempos docentes son de bloque; los datos desglosados y solucionarios extensos incluyen material de consulta.

El [registro anterior](VALIDACION_ANTERIOR_M1_M3.md) conserva los antecedentes de M1/M2 y versiones anteriores de M3. Para los conteos actuales prevalecen este documento y [validacion.json](validacion.json).
