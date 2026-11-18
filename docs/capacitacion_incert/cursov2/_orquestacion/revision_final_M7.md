# Revisión final — memoria_calculo_M7.xlsx

## Veredicto: APROBADA CON OBSERVACIONES

El libro reproduce el caso base de SOL_M7 y los valores obligatorios del BRIEF. Se corrigieron los defectos pendientes de caché y presentación indicados abajo, se regeneró con `python3 -I _orquestacion/generar_memoria_M7.py` y se verificó el resultado mediante un motor independiente. Las observaciones restantes no afectan el cálculo del escenario entregado.

### Alcance y fuentes

Lectura inicial de `_orquestacion/BRIEF.md`; comparación con `_orquestacion/diseno_memoria_M7.md`, `modulos/soluciones/SOL_M7.md` y `_orquestacion/revision_codigo_M7.md`. Inspección directa con `unzip -p` de workbook y Presupuesto originales, y de Reporte regenerado. Inspección programática ZIP/XML del libro completo. Comparación de las nueve columnas originales y de los 24 registros incrustados contra `datasets/dataset_verificacion_multipunto.csv`, conservando orden y tipos numéricos.

Se utilizó `/usr/bin/soffice` en modo headless, con perfil independiente, para exportar **las ocho hojas a CSV** y obtener además una copia XLSX recalculada en `/tmp/revision_M7_OGMEYT/`. El archivo entregable no se sobrescribió con la exportación de LibreOffice: conserva SpreadsheetML y cachés del generador de biblioteca estándar.

## Tabla de controles

| Control | Evidencia / resultado | Estado |
|---|---|---|
| Integridad ZIP y XML | `testzip()` sin fallos; todas las partes XML analizadas correctamente | CUMPLE |
| Estructura | Ocho hojas, en el orden Modelo, Presupuesto, Reporte, Datos_E02, Seguimiento, Rubrica, Auditoria, README, con sus nombres del diseño | CUMPLE |
| Fórmulas reales y cachés | 133 celdas con fórmula; todas con valor cacheado; entradas del modelo como valores | CUMPLE |
| Recálculo independiente | Comparadas las 133 fórmulas contra XLSX recalculado por LibreOffice; textos coincidentes y números con tolerancia absoluta/relativa de 1e-12. Diferencia absoluta máxima observada: 4.263256414560601e-13 | CUMPLE |
| Errores de fórmula | Sin celdas de fórmula de tipo error en la copia recalculada; ocho CSV sin errores de hoja detectados | CUMPLE |
| Controles de reproducción | 31 controles de comparación SOL/identidad, 1 de rúbrica y 4 técnicos: **36 OK**; sin controles REVISAR en el caso base | CUMPLE |
| Independencia de referencias | Valores SOL y tolerancias almacenados como valores separados; cambiar x=100 a x=101 en copia en memoria provoca REVISAR y modifica y/U; base entregada intacta | CUMPLE |
| Parámetros | a0=0.41; a1=0.9971; cov=-0.000347; sensibilidades conforme a SOL §1 | CUMPLE |
| Fotometría | u(x)=0.4045540754954769; expresión resumida sin duplicar L/P/T/D | CUMPLE |
| Contribuciones | 0.16271612521424 / 0.078400 / 0.211600 / -0.069400; covarianza firmada | CUMPLE |
| Combinación | Varianza=0.38331612521423997; u_c=0.6191252904010948 | CUMPLE |
| Expansión y reporte | U=1.2382505808021895; k=2 convencional; resultado `(100.1 ± 1.2) nmol/mol`; u_c declarado=0.619 | CUMPLE |
| Consistencia BRIEF/SOL | U=1.238 del BRIEF y U=1.23825 del SOL son presentaciones redondeadas compatibles; control contra referencia detallada del SOL | CUMPLE |
| Diagnóstico sin covarianza | Varianza=0.45271612521424; reducción relativa=0.1532969473246787, almacenada como fracción | CUMPLE TRAS CORRECCIÓN |
| Porcentajes | Cobertura=0.95 y reducción relativa como fracciones, con formato porcentual | CUMPLE |
| Dataset | 24 registros, nueve cabeceras originales, orden conservado; generador valida ciclos/secuencia, finitud y filas nominales 6/14/22 | CUMPLE |
| E02 nominal 100 | Diferencias reproducen -0.2103/-0.5693/+0.6290 dentro de 5e-5; tendencia no monótona | CUMPLE |
| Separación de casos | Certificado simulado m=1.003, b=-0.4 solo para E02; no interviene en presupuesto KRISS/BIPM | CUMPLE |
| Rúbrica | Siete criterios, suma 10; sin calificación automática inventada | CUMPLE |
| Auditoría y alcance | Riesgos transversales BRIEF identificados como tales; límites de QC, validación externa, cobertura y NOx conservados | CUMPLE |
| Welch–Satterthwaite | No calculado por falta de grados de libertad sustentados; no se atribuye k=2 a dicho cálculo | CUMPLE |
| Estilos y navegación | Paleta semántica, formatos numéricos/porcentuales, REVISAR con formato condicional; congelación fila 1 y cuadrícula oculta en ocho hojas; autofiltros previstos | CUMPLE |
| Alturas | Fila inicial de al menos 32 pt; restantes de al menos 24 pt, con ampliación estimada para textos; sin inspección visual en Excel | CUMPLE CON OBSERVACIÓN |
| Tolerancias visibles | El valor almacenado es exacto; formato de seis decimales puede mostrar 5e-7 como 0.000001 y tolerancias menores como 0.000000 | OBSERVACIÓN NO BLOQUEANTE |
| Dependencias y seguridad del paquete | Generador solo biblioteca estándar; sin macros ni vínculos externos en el paquete | CUMPLE |

## Defectos corregidos en esta revisión

1. **Cachés de controles fijadas en OK.** El generador recalcula ahora todas las cachés a partir de las fórmulas y entradas antes de producir XML. Se añadió un evaluador limitado al subconjunto de fórmulas realmente usado, con referencias entre hojas, rangos, detección de ciclos, validación AST y rechazo de expresiones no admitidas. No ejecuta textos procedentes del CSV como código. Los literales de caché presentes en la construcción de filas ya no determinan el valor final exportado.
2. **Cachés numéricas que no preservaban precisión completa.** La varianza diagnóstica sin covarianza estaba cacheada como 0.452716 en vez de 0.45271612521424; su raíz y porcentaje heredaban ese redondeo. El recálculo desde dependencias elimina la discrepancia. Se recalculan también las cachés textuales, incluida la tendencia.
3. **Alturas inferiores al contrato o no fijadas.** Se fija un mínimo de 24 pt y se estima altura adicional según longitud y ancho de columna, respetando las alturas especiales superiores. Esto reduce el riesgo de texto cortado; no sustituye una inspección visual del renderizado.
4. **Validación XML posterior a apertura destructiva del destino.** Todas las partes se construyen y validan antes de abrir el ZIP de salida; un fallo de evaluación o de XML no sobrescribe el libro existente. No se afirma atomicidad frente a interrupciones o fallos de escritura.

La primera ejecución de desarrollo del evaluador detectó una ambigüedad entre la función `LOG10` y una referencia de celda; falló antes de abrir el ZIP. Se corrigió y las ejecuciones y pruebas posteriores pasaron.

## Observaciones y límites

- **Visualización de tolerancias:** se conserva el formato `0.000000` del diseño. Los controles emplean el valor exacto, no el mostrado. Para inspeccionar tolerancias pequeñas debe consultarse la barra de fórmulas o cambiar temporalmente su formato. No confundirlas con incertidumbres ni con criterios QC.
- **Compatibilidad visual:** se verificó recálculo en LibreOffice, no en Microsoft Excel. No se realizó inspección visual completa ni prueba de impresión; las alturas estimadas no garantizan idéntico ajuste con todas las fuentes o configuraciones regionales. El texto de resultado recalculado en el entorno probado conserva el punto decimal.
- **Alcance metrológico:** APROBADA se refiere a la memoria didáctica y su reproducción numérica. No constituye validación independiente de instrumentos, completitud de un presupuesto real, vigencia normativa local ni aceptación automática de datos de estación.

## Artefactos y trazabilidad

Archivos modificados/creados en el directorio de trabajo:

- `_orquestacion/generar_memoria_M7.py` — correcciones descritas.
- `memoria_calculo_M7.xlsx` — regenerado con Python aislado; conserva caso base x=100.
- `_orquestacion/revision_final_M7.md` — este informe.

Auxiliares de recálculo y prueba únicamente en `/tmp/revision_M7_OGMEYT/`. No se modificaron el diseño, el solucionario, el BRIEF, la revisión de código ni otros entregables. No se hicieron commits.

SHA-256 del XLSX final: `75f8f085334593ac7fccae88ab42a22645dca597b691c69fa2014d93b899ed0f`.
