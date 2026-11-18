# Revisión final — memoria_calculo_M6.xlsx

## Veredicto: APROBADA CON OBSERVACIONES

El libro reproduce correctamente los cálculos del caso didáctico, preserva los datos y explicita las limitaciones metrológicas. Se aprueba para reproducción y docencia, **no para asignar incertidumbre a un equipo real ni certificar conformidad**. Permanece deliberadamente un control numérico `REVISAR`: Comparativa!L20 (Thermo 42i), por discrepancia de redondeo del SOL. No se alteraron su referencia ni su tolerancia para obtener un OK.

### Alcance y método

Se leyó primero `_orquestacion/BRIEF.md`, seguido del diseño `_orquestacion/diseno_memoria_M6.md`, la revisión `_orquestacion/revision_codigo_M6.md`, ambos solucionarios `modulos/soluciones/SOL_M6.md` y `modulos/soluciones/SOL_M6_TipoB_NOx.md`, y el generador. Se contrastaron íntegramente las cabeceras y los datos de los dos CSV con las celdas del libro.

Se inspeccionó el XLSX original mediante `unzip -p` (workbook y hoja Comparativa), y se analizaron con biblioteca estándar todas sus partes XML. Tras corregir el generador, se ejecutó `python3 -I _orquestacion/generar_memoria_M6.py`. Se creó una copia temporal **sin las cachés de ninguna fórmula** y se convirtió con LibreOffice (`soffice --headless`) a XLSX y a CSV, exportando las nueve hojas. Así se exige evaluación efectiva del motor, no mera lectura de cachés Python.

Resultado: **279 fórmulas, cero discrepancias de caché y cero celdas de error** en el libro recalculado. Comparación numérica con tolerancias de comprobación `rel_tol=1e-11`, `abs_tol=1e-11`; textos comparados exactamente. La última regeneración solo añadió validación completa de esquemas CSV: se comprobó que todas sus hojas son idénticas a las de la copia sometida a recálculo, excluyendo las cachés retiradas.

Evidencias temporales: `/tmp/revision_final_M6_5ds9wczr/`, subdirectorios `entrada/`, `recalculado/` y `csv/` (pueden desaparecer al limpiar /tmp).

SHA-256 del XLSX final: `7cd22004ab718035f2bcb0f0394f341eb8d0a52ef9dca49ace081fef02fee016`.

## Tabla de controles

| Control | Resultado observado | Estado |
|---|---|---|
| Integridad del paquete | ZIP sin corrupción; todas las partes XML bien formadas | OK |
| Estructura | Nueve hojas y orden exactos; dimensiones AE16/K8/W4/F30/F12/Q24/M22/G13/B19 desde A1 | OK |
| Presentación estructural | A2 congelada, sin cuadrícula, anchos y alturas explícitos; colores y formato condicional REVISAR | OK por XML; sin inspección visual |
| Entradas originales | 15 registros GPT y 3 de línea; todas las cabeceras y celdas contrastadas con CSV | OK |
| Porcentajes | Linea N/O divididos entre 100; W y participaciones almacenados como fracción | OK |
| Fórmulas y cachés | 279 fórmulas reales; cachés contrastadas con recálculo independiente; sin errores de fórmula | OK |
| Referencias de control | Referencias SOL independientes; controles con referencias de celda, no resultados incrustados | OK; excepción literal de diseño en Linea V |
| GPT ciclo 1 | b=0.442450550; m=0.970666422 | OK frente a 0.4425 / 0.97067 |
| GPT ciclo 2 | b=0.144508205; m=0.972025310 | OK frente a 0.1445 / 0.97203 |
| GPT ciclo 3 | b=0.072036500; m=0.971897146 | OK frente a 0.0720 / 0.97190 |
| Selección de regresión | Cuatro niveles por ciclo, sin ceros; dependiente U conservada; INTERCEPT/SLOPE/STEYX | OK |
| Identidad GPT | 15 controles de diferencia dentro de 0.011 nmol/mol | OK |
| Línea | Residencias 3.01/9.34/10.56 s; cambios 0.90/2.15/3.10 %; decisiones esperadas | OK didáctico; D6 vigente |
| Covarianza: resultado y sensibilidades | y=5.154639175; c_NOx=1.030927835; c_eta=−5.314061005 | OK |
| Sin correlación | uc=1.611237318; U=3.222474636 nmol/mol | OK |
| Correlación 0.70 | uc=0.900311722; U=1.800623445 nmol/mol; término cruzado negativo | OK |
| Anexo F | Total adoptado 30.4; raíz 5.513619501; uc publicado 5.5 usado para U=11 y W=10.576923 % | OK reproducción; no reconciliación de filas |
| Tipo B: u_i | 0.3000/0.5774/0.8660/1.1547/0.3464/0.6928/0.9000 | OK |
| Tipo B: total | Σu²=3.916666667; uc=1.979057015; U=3.958114029; W=3.958114029 % | OK |
| Tipo B: participaciones | Redondean a 2.30/8.51/19.15/34.04/3.06/12.26/20.68 %; suma 100 % | OK |
| Tipo B: ranking | 7/5/3/1/6/4/2 en orden de filas original | OK |
| Comparativa APNA | uc=2.478574859 frente a 2.479 | OK |
| Comparativa 42i | uc=1.889444363 frente a 1.890; diferencia 0.000555637 > 0.0005 | REVISAR documentado |
| Comparativa T200 | uc=1.603121954 frente a 1.603 | OK |
| Exclusiones | LDL excluido; cuatro aportes instrumentales más certificado; sin suma de modelos o presupuestos alternativos | OK |
| Auditoria | 12 riesgos permanecen REVISAR, incluidos D4/D6/F4/APNA_PERIODOS; acciones completas | OK documental, riesgos abiertos |
| README | Fuentes y CSV con rutas reales; unidades, colores, supuestos, recálculo y límites | OK |
| Compatibilidad | LibreOffice recalcula y exporta las nueve hojas a CSV | OK; Excel no probado |

Recuento de celdas de estado del libro: **65 OK y 13 REVISAR**. Doce REVISAR son riesgos documentales intencionales de Auditoria; el restante es Comparativa!L20. Las tres decisiones de Linea son textos de acción, no se incluyen en ese recuento.

## Correcciones realizadas en esta revisión final

Solo se modificó `_orquestacion/generar_memoria_M6.py`, se regeneró `memoria_calculo_M6.xlsx` y se escribió este informe. No se editaron el diseño, los solucionarios, los CSV ni otros documentos del proyecto. Sin commits.

1. **Tolerancias pequeñas visibles:** se añadieron estilos 12/13 de evidencia gris, sin cambiar los estilos 0–11 del diseño. Referencias/tolerancias menores de 0.0001 usan notación científica o porcentaje con siete decimales; dejan de mostrarse como cero. Los valores y controles no cambian.
2. **README con fuentes utilizables:** se sustituyeron los textos literales «rutas exactas...» por las rutas reales de ambos SOL, BRIEF, metadata y CSV.
3. **Acciones completas en Auditoria:** se separaron impacto, decisión y acción en DOBLE_CONTEO, DOCUMENTAL y ALCANCE, sin eliminar riesgos ni convertir estados en OK.
4. **Dimensiones explícitas:** se añadió `<dimension>` a las nueve hojas, conforme a sus rangos de diseño.
5. **Esquemas completos:** el generador valida ahora las 25 y 16 cabeceras, no solo las utilizadas en fórmulas, además del número de registros.

## Resolución de pendientes de la revisión de código

- **P1 — 42i:** se conserva `REVISAR` en L20 y la nota explicativa M20. El SOL usa contribuciones redondeadas: la suma exacta desde las entradas es 3.57, no 3.572. La referencia 1.890 se conserva. Se acepta como observación de fuente, no como fallo de fórmula. Constituye una excepción explícita al objetivo del diseño de que todos los controles numéricos de origen den OK; no se amplía la tolerancia silenciosamente.
- **P2 — tolerancias:** corregido en el formato del libro, sin alterar valores.
- **P3 — acciones vacías:** corregido en las tres filas.
- **P4 — Linea V:** se mantiene la tolerancia literal 0.000001 que prescribe expresamente el diseño. No es un control circular; compara U calculada con N importada. Es una excepción localizada a la convención general de tolerancia en celda propia, no un error de evaluación. No se añadieron columnas fuera del rango acordado.
- **P5/P6 — presentación visual:** las notas largas conservan ajuste de texto y altura estimada, incluida TipoB D2. No se realizó captura ni inspección visual en Excel/LibreOffice; no se certifica ausencia de recortes tipográficos. El CSV no permite validar presentación.

## Límites de la aprobación

D4 (NO residual ~6 %), D6 (formación de NO₂ subestimada), discrepancia del total F.4, contradicción de periodos APNA y supuestos de span/H₂O/convertidor/certificado siguen abiertos y visibles. Un OK solo acredita reproducción dentro de la tolerancia declarada. No sustituye trazabilidad, validación del equipo instalado, incertidumbre real, revisión de firmware, cinética física ni normativa aplicable.

Nota de ejecución: una primera aserción auxiliar de igualdad binaria entre un porcentaje del XLSX y el resultado de dividir el CSV por 100 falló por representación de coma flotante (`0.009` frente a `0.009000000000000001`). Se repitió la comparación de todos los datos numéricos con `rel_tol=abs_tol=1e-13`, y pasó íntegramente. No se cambió ninguna entrada para resolver esa aserción; el recálculo de las 279 fórmulas ya había pasado.
