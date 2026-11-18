> Antecedente de planificación. El plan vigente es [PLAN.md](PLAN.md), que incorpora la asignación de ambos módulos a Sol y la convención final `##` con notas del presentador.

# Plan de elaboración — slides M1 y M2

## Alcance

Se producirán dos fuentes Markdown autónomas y dos presentaciones PPTX derivadas: una para M1 y otra para M2. Cada fuente seguirá el orden **apertura del módulo → páginas del libreto enriquecidas con el handout donde corresponde → ejercicio → solucionario → cierre**.

## Fuentes y correspondencia

| Presentación | Módulo | Páginas internas | Handout integrado | Ejercicio | Solucionario |
|---|---|---|---|---|---|
| M1 | `modulos/M1_trazabilidad.md` | `paginas/M1_01...` a `M1_05...` | §§1.1, 1.3, 1.4 y 1.5 de `handout_teorico_gum_o3.md` | “Dibujar la cadena propia”, incluido en M1 | `modulos/soluciones/SOL_M1.md` |
| M2 | `modulos/M2_modelo_medicion.md` | `paginas/M2_01...` a `M2_04...` | §§1.1, 1.2 y 4.1 de `handout_teorico_gum_o3.md` | “Sensibilidad de la fracción molar a temperatura y presión”, incluido en M2 | `modulos/soluciones/SOL_M2.md` |

Los protocolos `practica/E*.md` no se incorporarán: el README del curso los define como práctica de laboratorio independiente y ninguno corresponde directamente a M1 o M2.

## Criterios editoriales

1. Cada diapositiva tendrá un título y una sola idea principal desarrollada en un único párrafo, ecuación, esquema o consigna breve.
2. Los separadores `---` marcarán cada diapositiva para Pandoc.
3. Las ecuaciones se conservarán en LaTeX compatible con Pandoc.
4. La exposición mantendrá el minutaje y el sentido pedagógico de las páginas fuente, pero dividirá sus párrafos cuando contengan ideas distintas.
5. El handout se integrará en el punto conceptual correspondiente, sin anexarlo completo ni duplicar contenido.
6. El ejercicio aparecerá antes de cualquier respuesta; el solucionario quedará claramente rotulado como material de revisión.
7. Se conservarán precisión metrológica, unidades, fronteras del mensurando, distinción entre corrección/falla/incertidumbre y advertencias contra doble conteo.

## Secuencia M1

1. Portada, propósito, resultados y ruta.
2. Trazabilidad como propiedad del resultado.
3. Evidencia y compatibilidad metrológica.
4. Inestabilidad y generación dinámica del ozono.
5. Cadena documentada e ininterrumpida.
6. Jerarquía SRP → Nivel 2 → Nivel 3 opcional → analizador.
7. Incertidumbre del patrón, del analizador y de la transferencia.
8. Correcciones, fallas y control de estabilidad.
9. Ejercicio “Dibujar la cadena propia”.
10. Solucionario, criterios de revisión y cierre hacia M2.

## Secuencia M2

1. Portada, propósito, resultados y ruta.
2. Mensurando, observaciones y Beer–Lambert.
3. Transmitancia, lectura física y coeficiente de absorción.
4. Modelo molecular, unidades y condiciones físicas.
5. Fronteras del sistema y extensiones del modelo.
6. Coeficientes de sensibilidad e interpretación de signos.
7. Fuentes físicas y componentes constantes/proporcionales.
8. Ejercicio de sensibilidad y especificación del mensurando.
9. Solucionario numérico, interpretación, criterios y cierre hacia M3.

## Validación y construcción

Se comprobará que cada bloque esté en el orden requerido, que no haya diapositivas con varias ideas independientes, que las cifras del ejercicio coincidan con los solucionarios y que Pandoc pueda generar ambos PPTX. Los artefactos finales quedarán junto a sus fuentes en `cursov2/slides/`.
