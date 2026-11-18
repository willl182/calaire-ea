# Revisión final — memoria_calculo_M5.xlsx

## Veredicto: APROBADA CON OBSERVACIONES

La memoria reproduce los cálculos de SOL_M5 y satisface las decisiones obligatorias del BRIEF. La decisión del ejercicio es **CONFORME**; no debe confundirse con la aprobación técnica del archivo ni con una certificación de un instrumento real. No quedan defectos numéricos bloqueantes en las pruebas realizadas.

Se leyeron primero `_orquestacion/BRIEF.md` y luego `_orquestacion/diseno_memoria_M5.md`, `modulos/soluciones/SOL_M5.md`, `_orquestacion/revision_codigo_M5.md` y el generador. Se inspeccionó el libro con `unzip -p` (workbook y Conformidad), se analizaron sus partes XML y se contrastaron las entradas con el CSV original.

## Tabla de controles

| Control | Evidencia / resultado | Estado |
|---|---|---|
| Integridad ZIP/XML | ZIP íntegro; todas las partes XML/relaciones se analizan correctamente | OK |
| Estructura | 12 hojas en el orden del diseño; encabezado congelado en A2 y cuadrícula desactivada en todas | OK |
| Datos originales | Las nueve columnas y los 24 registros incrustados coinciden exactamente con el CSV; se conserva su orden | OK |
| Entradas y fórmulas | Entradas numéricas como valores; 629 fórmulas reales con caché; sin funciones `_xlfn`, macros ni partes de vínculos externos | OK |
| Recálculo independiente | Copia sin cachés recalculada con LibreOffice; 629 resultados comparados, cero diferencias con tolerancia numérica absoluta/relativa 1e-11; textos iguales | OK |
| Errores de cálculo | Ninguna celda de tipo error tras recalcular el caso base ni los tres casos de sensibilidad | OK |
| Corrección de referencia | `Datos!J2:J25`: (lectura_ref + 0.4)/1.003; no se sobrescribe la referencia original | OK |
| Máximo absoluto bajo | 1.12967098703888 nmol/mol; BRIEF 1.1297; SOL 1.129671 | OK |
| Máximo relativo alto | Fracción 0.00873962804005695 = 0.873962804005695 %; BRIEF 0.8740 % | OK |
| Pendientes por ciclo | 0.991208631946 / 0.995916598793 / 0.992973448011 | OK |
| Interceptos por ciclo | 0.593922529023 / 0.206210532483 / 0.856650509417 nmol/mol | OK |
| Desviaciones residuales | 0.368145744078 / 0.360194735145 / 0.522569472196 nmol/mol | OK con observación de fuente |
| Estabilidad muestral | s_m=0.00237843310123; s_b=0.327215206334 nmol/mol; divisor n−1 | OK |
| Regresión global | n=24; m=0.993370380833; b=0.552140957847; s=0.453232205205 | OK |
| Cambio de cero ciclo 3 | Posterior − previo = −0.63 nmol/mol; no añade un rechazo no previsto | OK |
| GUM H.3 | u recta media a120=0.119878603576549 nmol/mol en ambos orígenes; Auditoria E10=OK | OK |
| Adaptación EN | Máximo relativo fraccionario 0.00235886767; u EN≈0.163427 nmol/mol; agrupación 6 ceros y 3 puntos por nivel positivo | OK |
| Regla de conformidad | Seis requisitos y 24 puntos OK; `Conformidad!E8=CONFORME`; U del certificado no modifica límites | OK |
| Reproducción frente a SOL | Auditoria E8=OK: Ciclos 12/12, Estabilidad 11/11, Global 7/7, Contrastes 17/17, Niveles_EN 7/7, Conformidad 9/9 | OK |
| Auditoría técnica | E7:E11=OK | OK |
| Advertencias documentales | E2:E6=REVISAR deliberadamente; independientes de la decisión binaria | Conforme al diseño |
| Formatos y alcance | Colores de entrada/fórmula/control/evidencia y formato condicional presentes; porcentajes fraccionarios; cobertura y exclusiones documentadas | OK con observaciones |
| Exportación CSV | LibreOffice exportó las 12 hojas; se inspeccionaron las tablas CSV de Conformidad y Auditoria | OK |

## Correcciones de esta revisión

Solo se modificó `_orquestacion/generar_memoria_M5.py`, se regeneró `memoria_calculo_M5.xlsx` y se creó este informe. No se modificaron SOL, diseño, CSV, revisión de código ni otros entregables. No se hicieron commits.

1. **Formato de vacíos en Datos O:** las fórmulas de cadena vacía de `abs(d) tramo bajo` recibían estilo porcentual 7. Se corrigió a estilo numérico 3, manteniendo estilo porcentual solo en L/N, como exige el diseño. No cambia resultados.
2. **Instrucción de edición ambigua:** el README decía editar las entradas amarillas sin exceptuar los límites congelados de Conformidad. Se añadió en README la excepción explícita `Conformidad C2:D7`, se identificó Parametros como configuración activa y Auditoria E9 como detector de discrepancias. Se conserva el amarillo que exige literalmente el diseño §9, sin decidir unilateralmente un cambio de convención.
3. **Texto de Auditoria D7:** se sustituyó la instrucción al implementador por una explicación al lector: el generador valida la secuencia nominal del CSV; el control de la hoja comprueba filas, ciclos y ceros.

Regeneración ejecutada con `python3 -I _orquestacion/generar_memoria_M5.py`, salida 0. El entregable conserva SpreadsheetML de biblioteca estándar y cachés Python; LibreOffice solo guardó copias temporales.

## Pruebas de sensibilidad independientes

Realizadas mediante modificaciones XML de copias en `/tmp`, eliminando cachés antes del recálculo:

| Caso | Modificación temporal | Resultado comprobado |
|---|---|---|
| Punto fuera de límite | Datos F3 +2 nmol/mol | Q3=REVISAR; Conformidad E8=NO CONFORME; Contrastes C3 permanece constante y E3=REVISAR |
| Igualdad en criterio estricto | Parametros B14 referencia temporalmente Estabilidad B3, sin redondeo | Conformidad E6=REVISAR y E8=NO CONFORME; se confirma `<`, no `<=` |
| Límite visible no activo | Conformidad D2 pasa a 9 | Auditoria E9=REVISAR; E8 sigue CONFORME, pues el límite activo permanece en Parametros |

La referencia por fórmula usada en el segundo caso es exclusivamente un dispositivo de prueba temporal, no una entrada del entregable. Las referencias SOL no se actualizan a partir de resultados alterados.

## Observaciones no bloqueantes y límites

- **Discrepancia publicada de s_res ciclo 3:** el cálculo sin redondear da 0.522569472196; redondeado a seis decimales es **0.522569**, como SOL, no 0.522570 como BRIEF. Se respeta la tolerancia ya diseñada de 1.5e-6, sin ampliarla y sin modificar fuentes. Auditoria mantiene la advertencia.
- **Convención visual contradictoria del diseño:** Conformidad C2:D7 es evidencia congelada pero tiene fondo amarillo por mandato de §9. Ahora está exceptuada expresamente en README. No es una segunda configuración; la prueba de sensibilidad confirma que Auditoria E9 avisa. Se recomienda resolver esa convención en una futura revisión del diseño.
- **24 observaciones frente a siete medias:** el SOL actual distingue explícitamente ajuste individual y agrupación posterior. No se afirma una contradicción vigente. La advertencia del BRIEF queda trazada y el libro ajusta con n=24.
- GUM trata X como fijo y no incluye automáticamente el patrón ni una lectura individual. EN es una adaptación demostrativa con tres réplicas positivas; no prueba EN conforme. No sumar ambas incertidumbres como dos contribuciones independientes del mismo efecto.
- La revisión de presentación se limita a XML, estilos y exportación CSV; no hubo inspección visual en Excel ni de un renderizado. El CSV no conserva los formatos visuales del libro. El fondo sin relleno del estilo 0 sigue siendo visualmente equivalente al blanco, pero no coincide literalmente con el ARGB blanco del diseño.

## Evidencia temporal e identificación del entregable

- Directorio: `/tmp/revision-final-M5-03hfsssc/`.
- Recálculo base: `base/recalculado/entrada.xlsx`; CSV de las doce hojas: `base/csv/entrada-*.csv`.
- Casos adicionales: `punto/`, `estricto/`, `limite_visible/` con entrada y salida recalculada separadas.
- SHA-256 de `memoria_calculo_M5.xlsx` revisado: `b67b0c5af7c7277efe7763031e9e38a5eeb877fbb1280b97016d587d380457f9`.

**Conclusión:** utilizable como memoria didáctica del solucionario M5, con las observaciones documentales y de presentación indicadas. La aprobación no elimina las advertencias deliberadas de Auditoria ni amplía el alcance metrológico del ejercicio.
