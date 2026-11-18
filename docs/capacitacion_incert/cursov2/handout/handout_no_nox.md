# Handout — NO, NO₂ y NOₓ por quimioluminiscencia

## Propósito y alcance

Este handout apoya el módulo obligatorio M6 y resume el modelo, las fuentes y los controles necesarios para evaluar incertidumbre en NO, NO₂ y NOₓ por quimioluminiscencia. No sustituye el manual del equipo instalado, la edición normativa aplicable ni el procedimiento de la organización; las cifras del ejemplo EN 14211 y los datasets sintéticos se usan con alcance didáctico.

## 1 Qué mide sistema

Reacción de detección:

\[
\mathrm{NO+O_3\rightarrow NO_2^*+O_2},\qquad
\mathrm{NO_2^*\rightarrow NO_2+h\nu}.
\]

Detector responde a NO. Ruta sin convertidor produce canal NO. Ruta con convertidor produce canal NOₓ: NO original más NO derivado de NO₂ y, según selectividad, otras especies convertibles. NO₂ se calcula por diferencia.

## 2 Modelo mínimo y corregido

\[
c_{NO_2}=c_{NO_x}-c_{NO},
\qquad
c_{NO_2}=\frac{c_{NO_x}-c_{NO}}{\eta_c}.
\]

Usar segunda expresión solo cuando arquitectura y software no hayan aplicado corrección. Confirmar definición de salidas y ruta de calibración.

Coeficientes:

\[
\frac{\partial c_{NO_2}}{\partial c_{NO_x}}=\frac1\eta,
\quad
\frac{\partial c_{NO_2}}{\partial c_{NO}}=-\frac1\eta,
\quad
\frac{\partial c_{NO_2}}{\partial\eta}=-\frac{c_{NO_x}-c_{NO}}{\eta^2}.
\]

Con covarianza entre canales y eficiencia independiente de ellos (si comparte fuentes, incluir también sus términos cruzados):

\[
u^2(c_{NO_2})=\frac{u^2(NO_x)+u^2(NO)-2\operatorname{cov}(NO_x,NO)}{\eta^2}
+\left(\frac{NO_x-NO}{\eta^2}\right)^2u^2(\eta).
\]

Fuentes comunes pueden generar correlación. En diferencia, correlación positiva puede reducir incertidumbre; debe justificarse.

## 3 Convertidor: tres preguntas distintas

- **Eficiencia:** ¿qué fracción de NO₂ se convierte?
- **Selectividad:** ¿qué otras especies generan respuesta?
- **Estabilidad:** ¿cómo cambia con temperatura, contaminación, edad y matriz?

Valor de eficiencia no es su incertidumbre. Diferencia respecto de 100 % tampoco equivale a incertidumbre estándar.

## 4 GPT

Titulación en fase gaseosa genera NO₂ mediante reacción de NO con O₃. Cadena requiere:

- patrón de NO y sus impurezas;
- caudales de NO, dilución y O₃ en base coherente;
- presión y temperatura;
- aire cero y fuente de O₃;
- residencia suficiente para reacción prevista;
- regresión de NO₂ indicado frente a NO₂ generado.

Modelo corto:

\[
NO_{2,ind}=b+\eta NO_{2,GPT}+\varepsilon.
\]

Pendiente representa eficiencia solo bajo supuestos del montaje y rango evaluado.

## 5 Muestreo y reactividad

Antes de cámara pueden ocurrir:

- pérdida de NO₂ en línea/filtro;
- formación de NO₂ por NO+O₃;
- condensación, memoria y respuesta lenta;
- cambio por material, depósitos y caída de presión.

Medir residencia total:

\[
t_{total}=t_{externo}+t_{interno},\qquad
t_{externo}=V/q
\]

con unidades coherentes. Minimizar volumen y longitud, controlar caudal y temperatura, revisar filtro y mantenimiento. EN 14211 reconoce fuentes de muestreo, pero ejemplo informativo no cuantifica todas.

## 6 Presupuesto Anexo F, ejemplo informativo

A 104 nmol/mol, BS EN 14211:2012 Anexo F publica suma de varianzas 30.4 (nmol/mol)² e incertidumbre combinada 5.5 nmol/mol. Con factor 2:

\[
U=11.0\ \mathrm{nmol/mol},\qquad W=10.6\%.
\]

Para interferentes distintos de H₂O, la regla de EN 14211/EN ISO 14956 consiste en sumar por separado respuestas positivas y negativas y conservar el grupo de mayor magnitud; H₂O se trata aparte. En el ejemplo, el valor 0.35 nmol/mol queda dominado por la respuesta a CO₂ (−0.347 nmol/mol en F.4); la de NH₃ es despreciable (−0.004 nmol/mol).

Fuentes dominantes: reproducibilidad de campo, promediación, convertidor y gas de calibración. F.4 (p. física 90, impresa 88) es informativo, como G; la comparación con 15 % pertenece al contexto europeo descrito, no es criterio colombiano universal.

Las filas mostradas son las u de F.4 redondeadas; su suma no reproduce exactamente el total publicado, por lo que se adopta el valor de la norma.

## 7 Lista de auditoría

1. Mensurando y base de fracción molar definidos.
2. NO₂ identificado como cálculo, no lectura directa.
3. Corrección del convertidor aplicada una sola vez.
4. Eficiencia, selectividad y estabilidad separadas.
5. GPT trazable: gas, caudales, O₃, condiciones y regresión.
6. Covarianza evaluada con signos del modelo.
7. Residencia externa e interna medida.
8. Interferencias y condensación evaluadas para matriz real.
9. Límites de aceptación separados de incertidumbre estándar.
10. Fuentes incluidas una sola vez.
11. Manual, modelo, rango y versión documental identificados.
12. Criterio regulatorio vigente verificado para contexto local.

## 8 Control documental

HORIBA APOA-370 es analizador de O₃ por absorción UV y no contiene convertidor NO₂→NO. El manual local APNA-370 (HORIBA Ambient NOx Monitor, 2021) está disponible; el operador debe confirmar si corresponde al equipo realmente instalado. No usar especificaciones APOA-370 en presupuesto NOx.

## Qué estimar en un analizador NOₓ

Alcance: solo analizador de NOₓ por quimioluminiscencia, sin presupuesto propio de patrones. El gas/patrón de calibración sí entra como fuente del resultado del analizador. E.3/E.5 corresponden a aprobación de tipo dentro del ámbito de EN; F/G son ejemplos informativos de operación, no obligaciones locales. Sustituya cada ejemplo por evidencia del equipo y sitio.

Para el presupuesto de aprobación de tipo de EN 14211, la forma de combinación es

\[
u_c^2=2u_{r,z}^2+2u_{r,lh}^2+u_{l,lh}^2+u_{gp}^2+u_{gt}^2+u_{st}^2+u_V^2+u_{H_2O}^2+u_{int}^2+u_{av}^2+u_{\Delta sc}^2+u_{EC}^2+u_{cg}^2.
\]

Es la combinación de **laboratorio**, ecuación E.3 (p. física 68; fundamento y lista en pp. 66–67). Los factores 2 en precisión reflejan ambas mediciones NO/NOₓ; los efectos sistemáticos se cuentan una vez según ese modelo. Tras laboratorio/campo, E.29 conserva \(2u_{r,z}^2\), reemplaza \(2u_{r,lh}^2\) por \(u_{r,C}^2\), con \(u_{r,C}=\max(\sqrt2u_{r,lh},u_{r,f})\), y añade derivas de cero/span. F.1 emplea influencias reales y añade gas cero \(u_{zg}^2\).

Si se propaga directamente \(NO_x-NO\) con covarianza, no añadir otra vez esas mismas precisiones EN. Tampoco sumar \(u_{EC}\) si el mismo efecto del convertidor ya está propagado mediante \(u(\eta_c)\). La formulación debe ser coherente con arquitectura, objetivo y fuentes ya incluidas.

| Componente | Evidencia para estimarlo | Laboratorio y campo |
|---|---|---|
| \(u_{r,z}\), \(u_{r,lh}\): precisión/repetibilidad | Ensayos replicados en cero y al nivel horario, promediación y condiciones documentadas; mantener separadas las dos rutas/canales cuando el método lo requiera. | Laboratorio: precisión de ambos canales. Campo: para el nivel, EN usa \(u_{r,C}=\max(\sqrt2u_{r,lh},u_{r,f})\), con reproducibilidad de campo del sitio; no sumar repetibilidad y reproducibilidad como independientes si se solapan. |
| \(u_{l,lh}\): falta de ajuste | Annex A: al menos seis niveles incluido cero y cinco repeticiones por nivel; ajustar todos los puntos, obtener residuos de medias y \(r_{c,rel}=100r_c/c\) para c≠0 (cero en unidades absolutas). E.11: \(u_{l,lh}=(r_{max}/100)l_h/\sqrt3\). | Usar el máximo residual observado, no convertir automáticamente el límite de aceptación en incertidumbre. No sumar además regresión/predicción para el mismo efecto ya cubierto. |
| \(u_{cg}\), \(u_{zg}\): gas de calibración y cero | Certificados, concentración/impurezas, incertidumbre, factor de cobertura y ensayos del cero; comprobar cobertura. | \(u_{cg}\) entra en laboratorio/campo; F añade \(u_{zg}\). Son entradas del analizador, no presupuestos propios de patrones. |
| \(u_{gp},u_{gt},u_{st},u_V\): presión y temperatura de muestra, temperatura ambiente y tensión | Ensayos de sensibilidad en el rango de operación, junto con registros del equipo y documentación técnica pertinente. | Condiciones controladas en laboratorio; condiciones e historial real en campo. |
| \(u_{H_2O},u_{int}\): agua e interferentes | Ensayos con matriz representativa y evidencia de respuesta; en el ejemplo EN, H₂O se trata aparte de otros interferentes agrupados por signo. | Verificar pertinencia local, no trasladar automáticamente los valores de F.4. |
| \(u_{av}\): promediación | Ensayos de series temporales, filtros, sincronía y autocorrelación para el periodo declarado. | Debe representar el promedio horario o anual; no dividir por \(\sqrt N\) sin independencia demostrada. |
| \(u_{\Delta sc}\): diferencia de puertos | Comparaciones muestra/calibración en el montaje instalado; condiciones, caudales y puertos documentados. | No equivale automáticamente a tiempo de residencia ni cuantifica NO₂ formado en línea. |
| \(u_{EC}\): convertidor, contribución al resultado en nmol/mol | En laboratorio E.28 prescribe \(u_{EC}=(1-E_c/100)l_h\), con \(E_c\) en %. En campo F.15 adopta por defecto \(u_{EC}=0.02l_h\): 2.08 nmol/mol a 104 nmol/mol. | No es \(u(\eta_c)\) adimensional. Para un modelo propio, estimar esta última con GPT/regresión y propagarla; revisar selectividad y corrección del firmware sin duplicarlas. |
| Reproducibilidad y deriva de campo | Historial del analizador, verificaciones y calibraciones del periodo, cambios de operador/condiciones y derivas de cero/span. | F.2–F.3 usan evidencia del sitio; seleccionar términos con el modelo, evitando solapamiento con precisión ya incluida. |

La ecuación EN no incluye automáticamente pérdidas ni formación de NO₂ en toda la línea. La residencia externa/interna y la formación de NO₂ fuera del presupuesto de EN deben modelarse y estimarse explícitamente si el mensurando y la frontera del sistema las incluyen; no agregarlas como fila EN sin un modelo y evidencia propios.

Los ejemplos informativos emplean \(l_h=104\) nmol/mol para la evaluación horaria y \(l_a=21\) nmol/mol para el promedio anual; no son características asignadas al analizador local. (BS EN 14211:2012: Annex A, pp. físicas 55–56; E.3/E.3.2, pp. 66–70, E.11 en p. 70; E.28, p. 75; E.5/E.29, pp. 77–79; F.1, p. 83; F.15/F.4, p. 90; G, pp. 91–100.)

## 9 Referencias

- BS EN 14211:2012, quimioluminiscencia y Anexo F informativo.
- JCGM 100:2008, propagación con covarianzas.
- Doval Miñarro et al. (2011), formación NO₂ en línea.
- Gluck et al. (2003), convertidor y matriz en emisiones; transferencia no automática a aire ambiente.
- Pernigotti et al. (2013), calidad e incertidumbre NO₂.
