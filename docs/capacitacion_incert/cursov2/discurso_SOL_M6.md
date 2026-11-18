# Discurso — Solución M6 — NO/NO₂/NOₓ por quimioluminiscencia

Guion del presentador para `presentacion_SOL_M6.md` (una sección por diapositiva).

## 1. Propósito del solucionario

**Discurso:** Voy a recorrer la solución en una secuencia que conecta el modelo de medición con las decisiones prácticas y, al final, con la valoración de la respuesta. La idea central es que NO₂ no se lee directamente: se calcula a partir de dos canales y, cuando corresponde, se corrige por eficiencia. Después veremos qué nos dice un ensayo sintético, cómo diagnosticar la línea y cómo propagar incertidumbre. Cerramos comparando ese cálculo con el presupuesto de referencia de la norma y separando lo que sí podemos concluir de lo que requiere evidencia adicional.
Fuente: [SOL_M6](global/SOL_M6.md), §§1–8.

## 2. Hoja de ruta

**Discurso:** Esta es la ruta que seguiré. Primero fijamos qué representa cada canal y cuándo se divide por la eficiencia. Segundo, interpretamos las pendientes del GPT sin sobreinterpretar tres ajustes ruidosos. Tercero, usamos los tiempos de residencia para tomar decisiones sobre la línea. En el cuarto paso hacemos el cálculo diferencial y comparamos dos supuestos de correlación. Luego leemos el Anexo F como un presupuesto del analizador, no como una suma para agregar al caso anterior. Finalmente, revisamos qué distingue una respuesta completa y qué errores debemos evitar.
Fuente: [SOL_M6](global/SOL_M6.md), §§1–8.

## 3. Paso 1 — NO₂ no es una lectura directa

**Discurso:** Empezamos con el paso uno de la hoja de ruta: definir el mensurando. El canal NOₓ combina el NO presente y la parte del NO₂ que el convertidor transforma; el canal NO representa NO. Por eso, NO₂ se recupera restando el canal NO al canal NOₓ. Esta distinción importa porque evita tratar la salida del instrumento como una lectura directa de NO₂. Con esa interpretación clara, ya podemos escribir el modelo mínimo y verificar que las señales sean comparables.
Fuente: [SOL_M6](global/SOL_M6.md), §1.

## 4. Modelo mínimo de medición

**Discurso:** El modelo mínimo es concentración de NO₂ igual a concentración de NOₓ menos concentración de NO. Antes de restar, compruebo que ambas estén en las mismas unidades y correspondan a condiciones compatibles. La resta no es solo una operación algebraica: expresa cómo se separa la contribución de NO de la señal total del canal NOₓ. Ahora añadimos una condición instrumental importante: en algunos equipos la eficiencia ya está corregida por el software y en otros no.
**Pregunta al grupo:** ¿Qué error aparecería si las dos señales no estuvieran expresadas en las mismas unidades?
Fuente: [SOL_M6](global/SOL_M6.md), §1.

## 5. Corrección explícita por eficiencia

**Discurso:** Si el software no incorpora la eficiencia del convertidor, dividimos la diferencia entre la eficiencia, eta con subíndice c. Si el software ya lo hace, no volvemos a dividir: eso corregiría dos veces el mismo efecto y sesgaría el resultado. En la práctica, antes de calcular hay que conocer la arquitectura y la configuración del instrumento. Una vez definida esa corrección, conviene separar tres conceptos que suelen confundirse: eficiencia, selectividad y estabilidad.
**Ojo:** No apliquen la corrección manual sin confirmar si el equipo ya la aplica.
Fuente: [SOL_M6](global/SOL_M6.md), §1.

## 6. Tres conceptos que no deben confundirse

**Discurso:** La eficiencia nos dice qué fracción de NO₂ se convierte; la selectividad pregunta si también se convierten especies distintas de NO₂; y la estabilidad describe cuánto cambia el comportamiento con el tiempo o el ambiente. Son preguntas diferentes. Por eso, una eficiencia cercana a cien por ciento no demuestra por sí sola que el convertidor sea selectivo ni que permanezca estable. Con este marco pasamos al paso dos: leer los ciclos GPT como evidencia sobre eficiencia, pero sin confundir el ajuste sintético con una aprobación del equipo.
Fuente: [SOL_M6](global/SOL_M6.md), §1.

## 7. Paso 2 — Ensayo GPT sintético

**Discurso:** En el paso dos analizamos el ensayo GPT. Para cada ciclo se ajusta una recta entre la lectura de NO₂ y el nivel de NO₂ suministrado por el generador de prueba. El conjunto es sintético, tiene una semilla concreta y solo cuatro niveles por ciclo; por eso las estimaciones reflejan tanto los parámetros simulados como el ruido. La pendiente puede interpretarse como eficiencia dentro de este modelo generado, pero no basta para declarar aprobado el instrumento. Veamos primero los valores obtenidos.
Fuente: [SOL_M6](global/SOL_M6.md), §2.

## 8. Rectas ajustadas por ciclo

**Discurso:** Las rectas dan, para el ciclo uno, intercepto 0,442 y pendiente 0,9707; para el ciclo dos, 0,145 y 0,9720; y para el ciclo tres, 0,072 y 0,9719. Dicho en porcentaje, las pendientes están cerca de 97 por ciento. Los interceptos y las pendientes son estimaciones del ajuste con cuatro niveles y ruido. Nos sirven para describir el conjunto, no para emitir una decisión completa de conformidad. La siguiente diapositiva aclara por qué la pequeña deriva programada no puede detectarse de forma fiable aquí.
Fuente: [SOL_M6](global/SOL_M6.md), §2.

## 9. No inferir deriva con tres pendientes

**Discurso:** Aunque la simulación programa una deriva de eta de menos 0,0015 por ciclo, las tres pendientes ajustadas no permiten observarla por encima de la dispersión. Tenemos muy pocos niveles y ruido sintético, así que no es defendible afirmar que la eficiencia sube o baja a partir de esta secuencia. Esta cautela es importante: una diferencia numérica entre estimaciones no siempre es evidencia de una tendencia. Antes de cerrar el análisis GPT, repasemos los chequeos de consistencia del conjunto y el requisito de evidencia para cuantificar incertidumbre de eficiencia.
**Ojo:** No describan una tendencia por comparar solo estas tres pendientes.
Fuente: [SOL_M6](global/SOL_M6.md), §2.

## 10. Chequeos del conjunto

**Discurso:** Hay tres comprobaciones prácticas. Primero, la lectura de NO₂ debe coincidir con NOₓ menos NO, salvo diferencias de redondeo. Segundo, el punto cero no se incluye como un nivel GPT al estimar la pendiente. Tercero, si el caudal de NO está en mililitros por minuto, lo convertimos a litros por minuto antes de combinarlo con los caudales de dilución. Estos controles evitan errores de construcción de datos y unidades. Aun con ellos, para asignar incertidumbre a eta necesitamos más que una pendiente.
Fuente: [SOL_M6](global/SOL_M6.md), §2.

## 11. La incertidumbre de eficiencia requiere evidencia

**Discurso:** La incertidumbre de eficiencia se estima con un procedimiento respaldado por regresión, repetición y trazabilidad del GPT. No se obtiene restando eta de uno: uno menos eta representa la fracción no convertida, no la dispersión o incertidumbre de la estimación. Esta distinción evita asignar a la eficiencia una incertidumbre sin base metrológica. Con el bloque GPT terminado, seguimos al paso tres de la ruta: evaluar qué ocurre durante el transporte de la muestra por la línea.
**Pregunta al grupo:** ¿Qué información adicional pedirían antes de reportar una incertidumbre de eficiencia?
Fuente: [SOL_M6](global/SOL_M6.md), §2.

## 12. Paso 3 — Diagnóstico de residencia

**Discurso:** En el paso tres comparamos residencia y cambio observado. La configuración A, corta, da 3,01 segundos y 0,90 por ciento, así que se acepta y se vigila. La B, larga, llega a 9,34 segundos y 2,15 por ciento: se reduce la residencia y se repite. La C, larga y caliente, alcanza 10,56 segundos y 3,10 por ciento, por lo que se invalida hasta corregir. El umbral del ejercicio orienta estas decisiones; enseguida veremos cómo actuar sobre la línea y qué alcance tiene ese criterio.
**Ojo:** El 2 % es un criterio didáctico del ejercicio, no un requisito universal.
Fuente: [SOL_M6](global/SOL_M6.md), §3.

## 13. Acciones para controlar la línea

**Discurso:** Para corregir una línea, empiezo por reducir longitud o volumen y, si el diseño lo permite, aumentar el caudal. Mido la residencia tanto fuera como dentro del sistema de muestreo y controlo la temperatura. También reviso filtro, depósitos y caída de presión, porque todos pueden afectar el transporte y la respuesta. Después de intervenir, repito la prueba; no doy por resuelto el problema solo porque cambié una pieza. Con la parte operativa cubierta, pasamos al paso cuatro y cuantificamos la incertidumbre de un resultado diferencial concreto.
Fuente: [SOL_M6](global/SOL_M6.md), §3.

## 14. Paso 4 — Caso diferencial

**Discurso:** En el paso cuatro trabajamos con NOₓ igual a 205 nanomoles por mol y NO igual a 200. La diferencia es pequeña: cinco nanomoles por mol. Usamos eficiencia 0,97, incertidumbres estándar de 1,2 para NOₓ y 1,0 para NO, y una incertidumbre de eficiencia de 0,01, adimensional e independiente de los canales en este caso. Es un ejemplo deliberadamente sensible: al restar dos señales grandes para obtener una diferencia pequeña, las incertidumbres de los canales pueden dominar la incertidumbre relativa.
Fuente: [SOL_M6](global/SOL_M6.md), §4.

## 15. Resultado y sensibilidades

**Discurso:** Calculo primero cinco dividido por 0,97 y obtengo 5,1546 nanomoles por mol. Después, las sensibilidades respecto a NOₓ y a NO son 1,03093 y menos 1,03093; tienen igual magnitud y signo contrario porque una señal se suma y la otra se resta. La sensibilidad respecto a eta es menos 5,3141: al aumentar la eficiencia, para una misma diferencia de canales, el resultado corregido disminuye. Estos signos determinan cómo entra la covarianza. Primero propagamos suponiendo canales no correlacionados y luego comparamos con una correlación positiva, que solo se usa si se justifica.
Fuente: [SOL_M6](global/SOL_M6.md), §4.

## 16. Propagación sin covarianza

**Discurso:** Con correlación igual a cero, sumamos las contribuciones de varianza independientes. Los canales aportan 2,5933 unidades cuadradas de nanomoles por mol y la eficiencia aporta 0,00282. Al sumar y tomar la raíz cuadrada obtenemos incertidumbre estándar combinada de 1,611 nanomoles por mol. Con factor de cobertura dos, la incertidumbre expandida es 3,222. Este es el escenario sin covarianza. Ahora introducimos una correlación positiva entre canales y observamos el efecto de sus sensibilidades opuestas.
Fuente: [SOL_M6](global/SOL_M6.md), §4.

## 17. Propagación con correlación positiva

**Discurso:** Con una correlación de 0,70, la covarianza es 0,70 por 1,2 por 1,0, es decir, 0,84 en unidades cuadradas. Al propagarla con los coeficientes de signos opuestos, la varianza de los canales baja a 0,8077. Sumando la contribución de eficiencia y tomando la raíz, obtenemos u combinada de 0,900; con factor dos, U es 1,800 nanomoles por mol. La reducción es importante, pero depende de que el supuesto de correlación tenga sustento, no de que sea conveniente.
Fuente: [SOL_M6](global/SOL_M6.md), §4.

## 18. La correlación debe justificarse

**Discurso:** La razón de la reducción es que los dos canales comparten una variación positiva, mientras sus coeficientes en la diferencia tienen signos opuestos. Esa covarianza reduce la varianza del resultado. Pero no debemos escoger la correlación para obtener una incertidumbre más pequeña: hay que estimarlo con datos o justificarlo mediante fuentes compartidas. Esta es una conclusión metrológica, no solo una decisión matemática. Antes de pasar al Anexo F, aclaro que ese presupuesto normativo es una formulación distinta y no se suma al cálculo que acabamos de hacer.
Fuente: [SOL_M6](global/SOL_M6.md), §4.

## 19. Dos presupuestos, no una suma

**Discurso:** El caso diferencial propaga las incertidumbres de NOₓ, NO y eficiencia dentro de un modelo explícito. El presupuesto de EN 14211 organiza componentes bajo otra formulación y condiciones de aplicación. No agregamos ambos resultados ni contamos dos veces la precisión de canales o el convertidor si ya están incluidos en la propagación diferencial. Con esa separación establecida, entramos al paso cinco: leer el valor publicado del Anexo F y entender exactamente a qué presupuesto corresponde.
**Ojo:** No sumen el resultado diferencial y el Anexo F como si fueran componentes independientes.
Fuente: [SOL_M6](global/SOL_M6.md), §4.

## 20. Paso 5 — Anexo F: valor publicado

**Discurso:** En el paso cinco consultamos el Anexo F, que es informativo y presenta un presupuesto del analizador. El gas de calibración aparece como una entrada de ese presupuesto; no estamos calculando aquí la incertidumbre propia del patrón de gas. Esta diferencia de alcance evita atribuir al Anexo F una evaluación que no hace. El solucionario coteja las cifras con la edición indicada de EN 14211. Ahora leamos el total publicado y la cautela sobre las filas redondeadas.
Fuente: [SOL_M6](global/SOL_M6.md), §5.

## 21. Resultado del Anexo F

**Discurso:** El Anexo F publica una suma de varianzas de 30,4 nanomoles por mol al cuadrado y una incertidumbre estándar combinada de 5,5 nanomoles por mol. Para k igual a dos, la incertidumbre expandida es 11,0; el valor relativo W es 10,6 por ciento. Las filas que se muestran están redondeadas y al sumarlas no reconstruyen exactamente 30,4. Por eso adoptamos el total publicado, en lugar de ajustar las cifras redondeadas para forzar una coincidencia. A continuación distinguimos los modelos de laboratorio y campo.
Fuente: [SOL_M6](global/SOL_M6.md), §5.

## 22. Laboratorio y campo usan modelos distintos

**Discurso:** En laboratorio, E.3 combina precisiones de cero y nivel con efectos sistemáticos y del convertidor. Para campo, E.5 y E.29 sustituyen la precisión al nivel por una componente de reproducibilidad y añaden derivas. F.1 usa influencias reales y agrega la contribución del gas cero. También debemos distinguir el gas de calibración, representado por u con subíndice cg, de u con subíndice gp, que corresponde a presión. Estas expresiones responden a contextos distintos; ahora concretamos cómo se representa el convertidor.
Fuente: [SOL_M6](global/SOL_M6.md), §5.

## 23. Convertidor: contribución al resultado

**Discurso:** Para el convertidor, E.28 expresa una contribución basada en la fracción no convertida multiplicada por el nivel. F.15 adopta por defecto una contribución de 0,02 por el nivel, que en este ejemplo equivale a 2,08 nanomoles por mol. Esto es una contribución expresada en unidades de concentración al presupuesto del resultado; no es la incertidumbre adimensional de eta que usamos en el caso diferencial. La distinción nos permite comparar modelos sin mezclar magnitudes. Pasemos a cómo cambia la lectura cuando el resultado es horario o anual.
Fuente: [SOL_M6](global/SOL_M6.md), §5.

## 24. Lectura horaria y anual

**Discurso:** F.2 parte de condiciones reales del sitio y selecciona la mayor de dos cantidades: la repetibilidad de NO en laboratorio multiplicada por raíz de dos, o la reproducibilidad de NO₂ en campo. En el ejemplo anual G.4, el nivel cambia de 104 a 21 nanomoles por mol, con 7884 horas válidas y cuatro calibraciones. La diferencia no significa que todo componente de incertidumbre se reduzca del mismo modo. En la siguiente diapositiva separamos qué disminuye al promediar y qué debe mantenerse o recalcularse.
Fuente: [SOL_M6](global/SOL_M6.md), §5.

## 25. Promediar no reduce todo por igual

**Discurso:** G.3 reduce únicamente las componentes aleatorias según sus reglas. La promediación instrumental, el patrón y el convertidor se recalculan para el nivel anual; el gas cero no disminuye por promediar, el efecto de agua incluso aumenta en las tablas y las derivas necesitan registros entre calibraciones. Por eso no dividimos el presupuesto completo por raíz de 7884. La cantidad de horas válidas no autoriza a reducir indiscriminadamente todas las fuentes. La norma también distingue entre demostrar un objetivo de desempeño y evaluar un promedio anual real.
**Ojo:** No apliquen una reducción por raíz del número de horas a todo el presupuesto.
Fuente: [SOL_M6](global/SOL_M6.md), §5.

## 26. Objetivo de desempeño y promedio real

**Discurso:** G.1 separa dos usos: demostrar que se cumple un objetivo de desempeño y evaluar la incertidumbre de un promedio anual real. Son preguntas diferentes y sus condiciones de evaluación no se intercambian automáticamente. Además, ninguno de los ejemplos normativos aquí citados asigna incertidumbre al equipo concreto del laboratorio. Para hacerlo necesitamos datos y trazabilidad del equipo instalado. Antes de cerrar el paso cinco, juntamos las cautelas sobre los criterios de residencia, el porcentaje de comparación y el total redondeado del Anexo F.
Fuente: [SOL_M6](global/SOL_M6.md), §5.

## 27. Limitaciones de los criterios y del Anexo F

**Discurso:** Resumo las limitaciones antes de valorar la respuesta. El dos por ciento para residencia es un criterio didáctico del ejercicio, no una exigencia de EN 14211 ni una regla universal. La comparación con quince por ciento solo aplica en el contexto europeo de medición fija que indica la norma; no debemos presentarla como requisito colombiano sin una fuente vigente. Y las filas redondeadas del Anexo F no reproducen exactamente el total publicado de 30,4. Estas cautelas delimitan qué conclusiones están respaldadas y cuáles necesitan otra referencia.
Fuente: [SOL_M6](global/SOL_M6.md), §§3, 5.

## 28. Paso 6 — Criterio de una respuesta completa

**Discurso:** En el paso seis, la valoración de la respuesta, una respuesta completa integra todas las piezas: modelo y signos correctos, eficiencia por ciclo, decisiones justificadas para la línea, cálculo con y sin covarianza, y lectura correcta del total del Anexo F. También separa un criterio de aceptación de una incertidumbre y controla la documentación del equipo. No basta con obtener un número: hay que explicar el alcance de cada dato y sostener las decisiones con evidencia pertinente. Veamos qué faltaría para que una respuesta correcta pero incompleta se considere parcial.
Fuente: [SOL_M6](global/SOL_M6.md), §7.

## 29. Criterio de una respuesta parcial

**Discurso:** Consideramos parcial una respuesta cuyo cálculo principal está bien, pero deja fuera una parte relevante de la interpretación. Puede faltar trazabilidad, el tratamiento de covarianza, la discusión de selectividad o la advertencia de que el umbral de residencia es didáctico. Estos elementos no son adornos: determinan si la conclusión puede trasladarse a una medición real. Ahora contrastamos con los errores que cambiarían el modelo o harían inválida la respuesta.
Fuente: [SOL_M6](global/SOL_M6.md), §7.

## 30. Criterio de una respuesta incorrecta

**Discurso:** La respuesta es incorrecta si parte de NO₂ como lectura directa, aplica dos veces la corrección de eficiencia, interpreta uno menos eta como incertidumbre, suma linealmente las contribuciones, usa mal el signo de covarianza o atribuye al APOA-370 la función de analizador NOₓ. Cada error rompe una parte esencial de la cadena: el modelo, la propagación o la identificación del instrumento. Cerramos con la comprobación documental concreta, porque el nombre parecido de dos equipos no los hace intercambiables.
**Ojo:** APOA-370 y APNA-370 no son el mismo instrumento ni miden lo mismo.
Fuente: [SOL_M6](global/SOL_M6.md), §7.

## 31. Paso 6 — Control documental de equipos

**Discurso:** Seguimos en el paso seis con el control documental. APOA-370 corresponde a ozono por absorción ultravioleta. El manual local disponible es de APNA-370, un monitor de NOₓ; el operador debe verificar que ese modelo corresponda al equipo instalado. Ninguna cifra del APOA-370 entra en esta solución de NOₓ. Este control documental evita mezclar especificaciones de equipos distintos. Con esto queda cerrada la secuencia: defendemos el resultado cuando el modelo, los datos, la incertidumbre y la documentación están alineados.
Fuente: [SOL_M6](global/SOL_M6.md), §8.

## 32. Síntesis

**Discurso:** Recorro la cadena completa. Primero, definimos NO₂ como la diferencia entre NOₓ y NO, dividida por la eficiencia solo si el equipo no incorpora esa corrección. Segundo, las pendientes GPT cercanas a 97 por ciento describen un conjunto sintético, pero no demuestran deriva ni aprobación. Tercero, los tiempos de residencia llevan a aceptar, corregir o invalidar la línea según el criterio didáctico. Cuarto, el cálculo diferencial da 5,1546 y una incertidumbre que cambia con la covarianza justificada. Finalmente, el Anexo F aporta un presupuesto distinto del analizador, con límites de interpretación claros.
Fuente: [SOL_M6](global/SOL_M6.md), §§1–6.

## 33. Mensaje de cierre

**Discurso:** Me quedo con tres ideas finales. La eficiencia no sustituye la evaluación de selectividad ni de estabilidad. La correlación puede cambiar mucho la incertidumbre, pero debe justificarse con datos o fuentes compartidas. Y un presupuesto normativo de referencia no es automáticamente la incertidumbre del equipo que tenemos instalado. Si mantenemos esas distinciones desde el modelo hasta el reporte, la conclusión será clara, trazable y defendible. Gracias; podemos volver ahora a las dudas sobre el cálculo o sobre la evidencia necesaria para aplicarlo al equipo real.
Fuente: [SOL_M6](global/SOL_M6.md), §§1, 4–6.
