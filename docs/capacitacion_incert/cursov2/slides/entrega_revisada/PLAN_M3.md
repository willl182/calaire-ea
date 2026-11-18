# Plan de elaboración — M3 y objetivos de M1/M2

Fecha: 2026-09-09. Se repite la secuencia planificación, elaboración, revisión, conversión a PPTX y verificación. La entrega se conserva junto a M1 y M2 en esta carpeta.

## Formato de referencia

Se adopta [slides_test_a/M1_trazabilidad_slides.md](../../slides_test_a/M1_trazabilidad_slides.md): encabezado `##`, título breve, un párrafo visible centrado en una idea y notas `::: notes` con fuente y tiempo. Las fórmulas usarán delimitadores matemáticos válidos `$...$`. Las tablas originales se repartirán en consignas y explicaciones por componente para conservar un párrafo por diapositiva.

## Fuentes y secuencia

| Bloque | Integración prevista |
|---|---|
| Apertura | [Módulo M3](../../modulos/M3_conceptos_gum.md), ficha y cinco objetivos específicos explícitos, uno por diapositiva. |
| 0–9 min | Página M3-01: evidencia pertinente, evaluación Tipo A/B por método y correcciones; handout §§1.3, 3.1. |
| 9–18 min | Página M3-02: media, s, incertidumbre de la media, alcance de la precisión y autocorrelación; handout §§2.1–2.4, sin convertir la ampliación avanzada en otra clase. |
| 18–29 min | Página M3-03: significado de RMS, U/k, rectangular y triangular, semiancho, escala completa y setpoint; handout §§3.1–3.4, con remisión a PDFs avanzadas. |
| 29–38 min | Página M3-04: sensibilidades, contribuciones en unidad de salida, cuadratura, cobertura, doble conteo y dependencia; handout §§4.1–4.4. |
| Ejercicio 38–50 min | Caso Sabio Model 2030: todos los datos, cuatro filas, columnas por completar, supuestos, combinación base y pregunta de cobertura. Parejas: 9 min de trabajo y 3 de puesta en común. |
| Solucionario | [SOL_M3](../../modulos/soluciones/SOL_M3.md): conversiones por componente, combinación, cobertura hipotética y criterios de logro. Se presenta después de todas las consignas. |
| Errores y cierre | 50–52 y 52–54 min: errores frecuentes, secuencia de evaluación, transición a M4 y enlace a práctica E01 como actividad aparte. |

Los ejemplos teóricos independientes de las páginas se conservan. Los resultados numéricos del caso Sabio se reservan al solucionario. El conjunto completo de soluciones queda disponible para consulta; no se supone que todas puedan explicarse durante tres minutos de puesta en común.

## Criterios técnicos

Se distingue A/B de aleatorio/sistemático y del tipo de PDF. RMS se acepta como estándar únicamente bajo las condiciones didácticas declaradas; su valor no demuestra normalidad ni media cero. Se documentan semianchos, divisores, unidades, periodo de deriva, base FS/setpoint e independencia. Ruido y deriva no se conservan automáticamente si están cubiertos por precisión intermedia. No se calcula ese escenario hipotético sin datos.

Resultados de control: 0.600, 0.57735, 1.15470 y 0.69282 ppb; varianza combinada 2.5066667 ppb² e incertidumbre combinada aproximadamente 1.583 ppb. No se solicita incertidumbre expandida.

## Responsabilidades y ejecución

Sol planifica y redacta M3; el agente principal revisa el contenido, incorpora los objetivos pendientes en M1 y M2 y valida la entrega. Luna adapta y comprueba los mecanismos de conversión, sin asumir la redacción técnica.

En M1 se reemplaza el resumen de resultados de aprendizaje por los cinco objetivos del módulo. En M2 se hace lo mismo con sus seis objetivos. Se mantienen una idea por párrafo y las fuentes correspondientes. Las actualizaciones se aplican a los archivos de esta entrega, sin modificar el documento de referencia de `slides_test_a`.

Pandoc ya está instalado. Se actualizarán los PPTX y vistas previas PDF de los tres módulos, el índice y los registros de validación. Se verificará estructura, enlaces, correspondencia MD/PPTX, ecuaciones editables, cálculos, apertura en LibreOffice y muestras visuales de objetivos, fórmulas y solucionario.

## Resultado de ejecución

Completado el 2026-09-09: M3 contiene 82 diapositivas, con objetivos 2–6, ejercicio 49–57, solucionario 58–74 y errores/cierre 75–82. Sol (`gpt-5.6-sol`) completó contenido y revisión; Luna (`gpt-5.6-luna`) completó conversión y comprobaciones. M1 y M2 quedan en 62 y 73 diapositivas con sus objetivos incorporados. Los tres documentos tienen PPTX y PDF actualizados; los resultados se registran en [VALIDACION.md](VALIDACION.md).

Actualización solicitada: ocho separadores de sección elevan M3 de 82 a 90 diapositivas. Ejercicio 53–62 y solucionario 63–80, incluidos sus separadores; errores y cierre 81–90. Se regeneran PPTX, DOCX y vista previa PDF.
