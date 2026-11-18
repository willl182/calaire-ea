# Revisión de fuentes normativas y GUM de `docs_add`

Alcance: revisión comparativa del lote asignado frente a páginas canónicas de exposición (`paginas/`), con consulta de `README.md`, control documental, módulos, handouts, práctica, soluciones y slides/global cuando existían temas coincidentes. Los PDF se extrajeron con `pdftotext -layout`; se comprobó índice/estructura de los 13 y se inspeccionaron cláusulas pertinentes para los hallazgos. Los números citados como “página física” son posiciones PDF (conteo desde 1), no paginación editorial. No se evaluó vigencia legal; los textos locales pueden ser históricos. Los informes EPA/estándares citados no se deben convertir automáticamente en obligación local. La página canónica gobierna la exposición aunque haya slides duplicadas.

## Inventario del lote (13 PDF)

| PDF | Extensión | Revisión y límites |
|---|---:|---|
| `USEPA - Quality Handbook.pdf` | 346 | Índice completo y secciones de DQO, aseguramiento/calidad de datos y evaluación; documento voluminoso, no auditoría línea por línea. |
| `USEPA - Appendix D Air Quality Handbook.pdf` | 54 | Índice y tablas de Measurement Quality Objectives and Validation Templates; inspección selectiva de plantillas O₃/NO₂. No es una guía de diseño de red. |
| `USEPA - 40 CFR Part 53.pdf` | 167 | Índice y subpartes de designación/equivalencia y pruebas de desempeño; lectura selectiva de partes relacionadas con métodos de referencia/equivalentes. |
| `USEPA - 40 CFR Part 50.pdf` | 251 | Índice y apéndices de métodos de referencia O3/NO2; inspección selectiva, no revisión jurídica integral. |
| `JCGM_GUM_6_2020.pdf` | 103 | Índice y capítulos de especificación/modelado, datos de entrada, correlación y modelos complejos; ejemplos de propagación implícita. |
| `JCGM_GUM-1.pdf` | 17 | Documento guía breve completo: mapa de la familia GUM y relación entre documentos. |
| `ISO_IEC Guide 98-3_2008 Uncertainty ... GUM_1995 ...pdf` | 130 | Índice, §5–7 y anexos F–H pertinentes a evaluación, combinación, cobertura y ejemplos; lectura selectiva. |
| `ISO_IEC Guide 98-3_2008 Suppl.1_2008 ...pdf` | 98 | Índice, capítulos de Monte Carlo y anexos sobre distribuciones/cobertura; lectura selectiva. |
| `ISO_IEC Guide 98-3_2008 Suppl.1_2008_Cor 1_2009 ...pdf` | 2 | Ambas páginas inspeccionadas; corrección editorial puntual, no guía independiente. |
| `ISO_IEC Guide 98-3_2008 Suppl.2_2011 ...pdf` | 84 | Índice y cláusulas/anexos de modelos multivariados, matrices de covarianza y modelos complejos; lectura selectiva. |
| `BS EN ISO_IEC 17025_2017.pdf` | 38 | Índice y cláusulas 6.2, 6.4, 6.5, 7.2, 7.6, 7.7, 7.8 y anexo A; inspección focalizada. |
| `BS EN 14625_2012.pdf` | 98 | Índice y cláusulas 5–8, anexos A, E, F–G; en especial ejemplo informativo de incertidumbre de campo O3. Lectura selectiva. |
| `BS EN 14211_2012.pdf` | 104 | Índice y cláusulas 5–8, anexos A, E, F–G; en especial ejemplo informativo de NO2. Lectura selectiva. |

## Hallazgos priorizados

### 1. Prioridad alta — separar incertidumbre de medición, desempeño/objetivo de calidad y aptitud para propósito

**Fuente:** `USEPA - Appendix D Air Quality Handbook.pdf`, plantillas O₃ en páginas físicas 5–7 y NO₂/NOx/NO en 11–13 (el índice anuncia p. 10, pero esa página física aún contiene CO); `USEPA - Quality Handbook.pdf`, Vol. II Secciones 2 (Quality Assurance and Quality Control) y 5 (Data Quality Assessment), verificadas en índice PDF físico p. 4; páginas exactas de desarrollo no se citan aquí porque el índice interno emplea numeración editorial distinta y no se contrastó cada subapartado por form-feed. **Destino:** `paginas/M7_06...` (cierre/revisión) y actividad M7; reflejarlo en `modulos/M7_taller.md`.

**Ya cubierto:** M7 comprueba mensurando, presupuesto, validación externa y reporte; M4/M5 muestran componentes instrumentales y comparaciones. La exposición no enseña cómo convertir una plantilla de objetivos de calidad y validación en revisión de datos, ni a distinguir en una tabla un criterio CFR de una recomendación QA del handbook. La Appendix D plantea criterios críticos, operacionales y sistemáticos y advierte que omitir un chequeo operacional/sistemático requerido por CFR puede invalidar datos asociados.

**Añadir:** un recuadro que distinga (a) incertidumbre del resultado, (b) objetivo/criterio de calidad, y (c) evidencia de validación. Usar filas concretas de las plantillas O₃/NO₂: identificar requisito referenciado en CFR frente a recomendación EPA, frecuencia, criterio de aceptación y acción. Pedir al grupo clasificar un incumplimiento y determinar periodo/datos potencialmente afectados; la plantilla es de QA/validación y no reemplaza el presupuesto GUM.

**Naturaleza:** Appendix D es guía EPA (Revision 1, 03/17); las filas identificadas explícitamente como requisitos CFR remiten a reglas regulatorias estadounidenses en su ámbito. Recomendaciones y criterios añadidos no son por sí mismos obligación normativa universal. **Didáctica:** comparar dos presupuestos iguales usados para decisiones distintas y pedir cuál evidencia adicional hace falta.

### 2. Prioridad alta — convertir evidencia del laboratorio en una evaluación de validez continua

**Fuente:** `BS EN ISO_IEC 17025_2017.pdf`, §7.6 (evaluación de incertidumbre), PDF físico p. 21; §7.7 (aseguramiento de validez), p. 21; §7.8 (reporte), p. 22. Son requisitos de la norma para laboratorios dentro de su alcance. **Destino:** `paginas/M7_06...` y `practica/E15_presupuesto_hibrido.md` (apartado de revisión del presupuesto).

**Ya cubierto:** se usan repetibilidad, estabilidad, verificaciones multipunto, deriva y comparación entre patrones; M7 exige revisión cruzada y propuesta de validación externa. Falta una pauta explícita de vigilancia periódica que alimente revisión del presupuesto y de acciones cuando los controles muestran tendencia o resultado no conforme.

**Añadir:** una matriz corta “control–frecuencia definida localmente–criterio–registro–acción”: materiales de referencia/QC, gráficos de control, repetición, comparación interlaboratorio cuando proceda, comprobación de resultados plausibles y revisión de tendencia. Vincular hallazgo de QC con investigar causa, evaluar resultados previos potencialmente afectados y actualizar incertidumbre/modelo. No prescribir frecuencia o límites sin datos de desempeño y riesgo.

**Naturaleza:** 17025 formula requisitos para laboratorios dentro de su alcance de acreditación; el ejemplo de herramientas enumeradas es orientación de la norma, no calendario universal. **Didáctica:** resolver una tarjeta con deriva sostenida aunque todos los puntos sigan dentro de tolerancia y pedir evidencia/acción.

### 3. Prioridad media-alta — hacer visible la validez del modelo físico cuando se calibra/usa el fotómetro

**Fuente:** `BS EN 14625_2012.pdf`, §8.4 (desempeño en laboratorio) y §8.5 (desempeño en campo), ubicados en índice PDF físico p. 5; Annex A “Test of lack of fit” (normative), índice p. 5; Annex E “Type approval” (normative), índice p. 5. Los procedimientos comienzan en posiciones PDF posteriores, pero no cito aquí su rango página a página. **Destino:** `paginas/M5_02...` o `M5_03...`; completar actividad `practica/E02_verificacion_multipunto.md`.

**Ya cubierto:** M5 separa nivel, ciclo y tiempo, examina pendientes/interceptos/residuos y advierte que R² no cuantifica incertidumbre. E02 propone verificación multipunto. No aparece un criterio didáctico completo que distinga falta de ajuste estadística, rango de aplicación y comprobación de desempeño del método/equipo; el estándar aporta pruebas de falta de ajuste y ensayos definidos de tipo.

**Añadir:** distinguir comprobación de ajuste (residuos/replicación), verificación de calibración en uso y ensayos de aprobación del tipo. Añadir ejemplo de residuos curvos y decisión: no “arreglar” con incertidumbre inflada, sino delimitar rango, revisar modelo/causa y documentar efecto. En práctica, registrar niveles replicados suficientes para separar error puro de falta de ajuste cuando el diseño lo permita.

**Naturaleza:** partes operativas de EN 14625 son requisitos del método dentro del ámbito declarado; Annex A/E contiene procedimientos normativos para sus fines; no implica que una red fuera de ámbito deba adoptar automáticamente el régimen de aprobación europeo. **Didáctica:** dos gráficos con igual R² y patrones residuales distintos.

### 4. Prioridad media — usar los anexos EN de campo como contraste completo del presupuesto O3, no solo como lista de fuentes

**Fuente:** `BS EN 14625_2012.pdf`, Annex F, título “Calculation of uncertainty in field operation at the hourly alert threshold value”, comienza en PDF físico p. 77; Annex G, “... at the 8-hour target value”, comienza en p. 85. Ambos están marcados informative en el texto; el TOC está en PDF físico p. 5. **Destino:** `paginas/M4_05...` y `handout/handout_teorico_gum_o3.md`.

**Ya cubierto:** M4 compara el presupuesto de laboratorio y campo de manera resumida, pero la página reconoce usar un “resumen local” y no coteja explícitamente la consecuencia de cambiar concentración/periodo y las contribuciones del ejemplo. El PDF real está ahora disponible, por lo que se puede corregir esa limitación documental; evitar afirmar ausencia total.

**Añadir/corregir:** cotejar el ejemplo de Annex F/G contra el resumen del guion; citar página física y conservar rótulo informativo. Crear una tabla de contraste solo con categorías y efectos: promediación y repetibilidad dependen del tiempo de promedio; la incertidumbre de campo agrega variabilidad operacional/deriva; la incertidumbre del gas y la diferencia de puertos dependen del sistema de calibración. Incluir advertencia de que el presupuesto ejemplifica el objetivo europeo y sus supuestos, no constituye incertidumbre automática del equipo local.

**Naturaleza:** anexos F/G explícitamente informativos; no requisitos generales de desempeño. **Didáctica:** pedir a grupos marcar qué filas pueden cambiar entre 1 h y 8 h y justificar causalmente, no solo copiar cifras.

### 5. Prioridad media — completar lectura crítica del ejemplo de campo NO2 con los anexos informativos ya disponibles

**Fuente:** `BS EN 14211_2012.pdf`, Annex F (cálculo en operación de campo al límite horario), comienza en PDF físico p. 83; Annex G (valor límite anual), comienza en p. 91; ambos marcados informative. Annex A “Test of lack of fit” está marcado normative en TOC PDF físico p. 5. **Destino:** `paginas/M6_04...` y solución `modulos/soluciones/SOL_M6.md`.

**Ya cubierto:** la página M6 reconstruye 18 términos del ejemplo horario, advierte que la suma de valores redondeados no reproduce exactamente el total publicado, y deja claro que es informativo. No se presenta comparación entre horizontes horario/anual ni se explota el anexo de falta de ajuste.

**Añadir:** un ejercicio de sensibilidad cualitativa F vs G: identificar filas cuya magnitud depende de promedio/deriva/reproducibilidad, mantener fija la advertencia del redondeo y requerir que cada fila conserve su procedencia. Añadir una pregunta de cuándo una falta de ajuste del procedimiento es problema del modelo antes de tratarla como término de presupuesto.

**Naturaleza:** Annex F/G son informativos; Annex A normativo para el test previsto por el estándar. Los criterios del método solo aplican dentro del contexto previsto. **Didáctica:** comparar dos columnas de fuentes y defender qué cambio tendría mayor efecto en varianza sin recalcular todo.

### 6. Prioridad media — reforzar comunicación de trazabilidad como cadena de evidencia y capacidad del laboratorio

**Fuente:** `BS EN ISO_IEC 17025_2017.pdf`, §6.5 (trazabilidad), PDF físico p. 16; Annex A informativo, p. 24; §6.4 (equipos), p. 15. §6.5 es requisito; Annex A es explicativo. **Destino:** `paginas/M1_03...` y `M1_04...`.

**Ya cubierto:** M1 define cadena documentada e ininterrumpida, distingue patrón primario, transferencia y analizador; el curso enfatiza certificado y alcance. Puede precisarse que trazabilidad es propiedad del resultado mediante cadena documentada de calibraciones, cada una contribuyendo a incertidumbre, y que el laboratorio demuestra competencia y adecuación del equipo/proceso; la etiqueta “trazable” de un instrumento por sí sola no prueba el resultado.

**Añadir:** checklist de certificado: valor y unidad, incertidumbre, cobertura, método, trazabilidad declarada, laboratorio/alcance pertinente, condiciones, correcciones y vínculo con equipo/fecha. Enlazar el presupuesto de calibración con la cadena y con la incertidumbre de cada etapa, evitando reducirlo a logo/acreditación.

**Naturaleza:** §6.5 es requisito para laboratorios cubiertos por el sistema; Annex A explicativo. **Didáctica:** presentar certificado sin alcance relevante y otro con alcance pertinente y pedir qué falta verificar.

### 7. Prioridad media-baja — presentar el GUM-6 como guía para construir y revisar modelos complejos, no solo calcular incertidumbre

**Fuente:** `JCGM_GUM_6_2020.pdf`, §6 (especificar mensurando), §7 (modelar principio de medición), §8 (elegir forma del modelo) y §9 (datos de entrada), según TOC en PDF físico p. 5; §10 trata variación aleatoria y §11 correlación, en el mismo índice. No se atribuyen páginas físicas de desarrollo por subcláusula. El anexo E, análisis causa-efecto, comienza en PDF físico p. 88. **Destino:** `paginas/M2_03...`, `M6_02...` y `handout/handout_teorico_gum_o3.md`.

**Ya cubierto:** M2 deriva Beer–Lambert y sensibilidades; M6 explicita modelo diferencial NO2 y covarianza NO/NOx; M7 hace revisión del mensurando. La oportunidad es insertar un paso reproducible para comprobar si el modelo representa el proceso y si las entradas observables/estimables corresponden al measurando, antes de propagar.

**Añadir:** plantilla de revisión “frontera del sistema → ecuación → entradas y datos → correcciones → dependencias → comprobaciones del modelo”. Para NOx, mapear punto de toma de muestra y conversión a la ecuación; para O3, mapear condiciones T/P/camino óptico. Incluir caso de variable de entrada estimada conjuntamente (parámetros correlacionados) para evitar tratarlas como independientes sin evidencia.

**Naturaleza:** guía JCGM para aplicación del marco de incertidumbre; orientaciones, no especificación de desempeño del analizador. **Didáctica:** entregar modelo con una entrada omitida y pedir que se localice la desconexión entre frontera y ecuación.

## Temas cubiertos suficientemente o que no justifican un hallazgo adicional

- GUM básico (Tipo A/B, distribuciones, sensibilidades, combinación, covarianza y cobertura) tiene tratamiento extenso en M3, M7, handout y slides; no propongo duplicarlo.
- Monte Carlo, elección frente al método lineal, propagación de PDFs y covarianza están en M8, práctica E16 y handout; Supplement 1 no revela una ausencia que justifique repetir la unidad.
- NOx (selectividad, convertidor, interferentes, presión/temperatura, deriva y presupuesto) aparece en M6, sus páginas, dataset y práctica. EN 14211 confirma varias fuentes ya recogidas.
- Part 50/53 y el resto de Appendix D EPA: los métodos de referencia/designación y plantillas adicionales de contaminantes no son objetivo central del curso; sí se incorpora arriba una oportunidad concreta de usar sus plantillas O₃/NO₂ para discriminar requisito y recomendación QA. Pueden servir de contexto local por jurisdicción, pero incorporar límites/reglas como universales sería improcedente.
- La corrección Suppl.1 Cor 1 se revisó como errata breve; no exige por sí sola ajuste didáctico material.

## Nota de control documental

El `README.md` y `control_documental_md.md` afirman que no hay PPTX independientes, pero actualmente existe `slides/entrega_revisada/` con PPTX/Markdown M1–M7 y existe `global/` con versiones completas; por tanto, esa descripción está desfasada. La revisión no los trató como inexistentes: se consultaron las diapositivas pertinentes para descartar falsas ausencias. Como la página `paginas/` es fuente canónica según el encargo, los destinos señalados actualizan primero esa exposición; las slides duplicadas deben regenerarse o sincronizarse según el flujo documental que se decida.
