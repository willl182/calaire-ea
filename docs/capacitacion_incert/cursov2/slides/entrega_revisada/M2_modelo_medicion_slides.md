## M2 — Fotometría UV y Beer–Lambert

Un modelo de medición convierte la absorción UV observada en una fracción molar de ozono y permite reconocer qué magnitudes influyen, en qué dirección cambian el resultado y cómo contribuyen sus incertidumbres.

::: notes
Fuentes: [Módulo 2](../../modulos/M2_modelo_medicion.md). Bloque temporal: apertura incluida en 0–10 min. Módulo de 48 min: 36 min de exposición y 12 min de ejercicio. Materiales: calculadora, hoja de trabajo y fuentes del curso.
:::

## Objetivo 1 — Explicar la absorción UV

Al finalizar el módulo, podrá explicar cómo la disminución de intensidad UV se relaciona con la cantidad de ozono mediante la ley de Beer–Lambert.

::: notes
Fuente: [Módulo 2, §2](../../modulos/M2_modelo_medicion.md), objetivo específico 1. Bloque temporal: apertura incluida en 0–10 min.
:::

## Objetivo 2 — Formular el modelo

Al finalizar el módulo, podrá formular el modelo de fracción molar $x=-k_BT\ln(D)/(\sigma LP)$, identificando el significado y las unidades de sus magnitudes de entrada.

::: notes
Fuente: [Módulo 2, §2](../../modulos/M2_modelo_medicion.md), objetivo específico 2. Bloque temporal: apertura incluida en 0–10 min.
:::

## Objetivo 3 — Derivar las sensibilidades

Al finalizar el módulo, podrá derivar los coeficientes de sensibilidad respecto de $L$, $T$, $P$, $D$ y $\sigma$.

::: notes
Fuente: [Módulo 2, §2](../../modulos/M2_modelo_medicion.md), objetivo específico 3. Bloque temporal: apertura incluida en 0–10 min.
:::

## Objetivo 4 — Clasificar las fuentes

Al finalizar el módulo, podrá clasificar fuentes físicas de incertidumbre como aproximadamente constantes o proporcionales a la fracción molar, cuando el modelo y la evidencia sustenten esa clasificación.

::: notes
Fuente: [Módulo 2, §2](../../modulos/M2_modelo_medicion.md), objetivo específico 4. Bloque temporal: apertura incluida en 0–10 min.
:::

## Objetivo 5 — Comparar las contribuciones

Al finalizar el módulo, podrá calcular y comparar las contribuciones estándar asociadas a temperatura y presión en un punto de medición dado.

::: notes
Fuente: [Módulo 2, §2](../../modulos/M2_modelo_medicion.md), objetivo específico 5. Bloque temporal: apertura incluida en 0–10 min.
:::

## Objetivo 6 — Especificar el mensurando

Al finalizar el módulo, podrá redactar una especificación completa del mensurando y declarar las fronteras del sistema de medición.

::: notes
Fuente: [Módulo 2, §2](../../modulos/M2_modelo_medicion.md), objetivo específico 6. Bloque temporal: apertura incluida en 0–10 min.
:::

## Observaciones y mensurando son distintos

El fotómetro observa dos intensidades: $I_0$ corresponde a la referencia sin absorción de ozono e $I$ al trayecto con ozono; la fracción molar buscada se obtiene mediante el modelo que conecta esas observaciones con el gas.

::: notes
Fuentes: [Página M2-01](../../paginas/M2_01_3_1_subbloque_1_de_la_absorcion_uv_al_mensurando_010_min_acumulado_10_min.md); [Handout teórico, §1.1](../../handout/handout_teorico_gum_o3.md); [Handout teórico, §1.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 0–10 min. 
:::

## Especificar el resultado antes de calcular

Una definición útil identifica fracción molar de O₃ en aire seco dentro de la celda fotométrica, expresada en nmol/mol y atribuida mediante Beer–Lambert bajo temperatura y presión medidas; debe completarse con punto físico y promedio temporal.

::: notes
Fuentes: [Página M2-01](../../paginas/M2_01_3_1_subbloque_1_de_la_absorcion_uv_al_mensurando_010_min_acumulado_10_min.md); [Handout teórico, §1.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 0–10 min. 
:::

## Las fronteras deciden qué efectos pertenecen

Para un resultado de estación debe declararse si se incluyen línea, filtro, acondicionamiento, intervalo de promedio y representatividad espacial o temporal; esas fronteras determinan qué fuentes pertenecen al modelo fotométrico y cuáles al resultado operativo.

::: notes
Fuentes: [Página M2-01](../../paginas/M2_01_3_1_subbloque_1_de_la_absorcion_uv_al_mensurando_010_min_acumulado_10_min.md); [Handout teórico, §1.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 0–10 min. 
:::

## Transmitancia: el cociente óptico

La transmitancia $D=I/I_0$ es adimensional y compara la intensidad que atraviesa el ozono con la intensidad de referencia; en el dominio ideal de absorción positiva se cumple $0<D<1$.

::: notes
Fuentes: [Página M2-01](../../paginas/M2_01_3_1_subbloque_1_de_la_absorcion_uv_al_mensurando_010_min_acumulado_10_min.md). Bloque temporal: 0–10 min. Referencias de la página: EPA final rule 2023, Federal Register 70595, 40 CFR Part 50 Appendix D §4.1; NISTIR 6963 §3. Se conserva el material histórico del curso, sin afirmar una actualización normativa.
:::

## Beer–Lambert relaciona absorción y cantidad

La forma reglamentaria $D=e^{-\alpha cL}$ relaciona transmitancia, coeficiente de absorción, fracción de ozono y longitud óptica; las unidades y condiciones de referencia de $\alpha$, $c$ y $L$ deben ser compatibles entre sí.

::: notes
Fuentes: [Página M2-01](../../paginas/M2_01_3_1_subbloque_1_de_la_absorcion_uv_al_mensurando_010_min_acumulado_10_min.md). Bloque temporal: 0–10 min. Referencias de la página: EPA final rule 2023, Federal Register 70595, 40 CFR Part 50 Appendix D §4.1; NISTIR 6963 §3. Se conserva el material histórico del curso, sin afirmar una actualización normativa.
:::

## Despejar la concentración en ppm

Con la convención de la formulación reglamentaria, $c(\mathrm{ppm})=-10^6\ln(D)/(\alpha L)$ convierte el logaritmo de la transmitancia en una fracción expresada en ppm; el factor de conversión no se inserta nuevamente cuando ya se trabaja en esa unidad.

::: notes
Fuentes: [Página M2-01](../../paginas/M2_01_3_1_subbloque_1_de_la_absorcion_uv_al_mensurando_010_min_acumulado_10_min.md). Bloque temporal: 0–10 min. Referencias de la página: EPA final rule 2023, Federal Register 70595, 40 CFR Part 50 Appendix D §4.1; NISTIR 6963 §3. Se conserva el material histórico del curso, sin afirmar una actualización normativa.
:::

## El signo expresa absorción positiva

Cuando aumenta el ozono en el trayecto óptico, disminuye $D$ y $\ln D$ se hace más negativo; el signo negativo del modelo produce una fracción positiva, mientras una transmitancia próxima a uno corresponde a baja absorción.

::: notes
Fuentes: [Página M2-01](../../paginas/M2_01_3_1_subbloque_1_de_la_absorcion_uv_al_mensurando_010_min_acumulado_10_min.md). Bloque temporal: 0–10 min. Referencias de la página: EPA final rule 2023, Federal Register 70595, 40 CFR Part 50 Appendix D §4.1; NISTIR 6963 §3. Se conserva el material histórico del curso, sin afirmar una actualización normativa.
:::

## El coeficiente de absorción fija la escala

El material EPA de 2023 citado en el curso adopta $\alpha=304.39\ \mathrm{atm}^{-1}\mathrm{cm}^{-1}$ y $u(\alpha)=0.94\ \mathrm{atm}^{-1}\mathrm{cm}^{-1}$; su incertidumbre estándar relativa es aproximadamente $0.31\%$ y afecta la escala del resultado.

::: notes
Fuentes: [Página M2-01](../../paginas/M2_01_3_1_subbloque_1_de_la_absorcion_uv_al_mensurando_010_min_acumulado_10_min.md). Bloque temporal: 0–10 min. Referencias de la página: EPA final rule 2023, Federal Register 70595, 40 CFR Part 50 Appendix D §4.1; NISTIR 6963 §3. Se conserva el material histórico del curso, sin afirmar una actualización normativa.
:::

## Modelo maestro de fracción molar

El modelo molecular $x=-k_BT\ln(D)/(\sigma LP)$ conecta absorción y fracción molar mediante temperatura del gas, presión absoluta, longitud óptica efectiva y sección eficaz de absorción por molécula.

::: notes
Fuentes: [Página M2-02](../../paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md); [Handout teórico, §1.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 10–21 min. Referencias de la página: GUM-6 §§5.5–5.9 y 6.1–6.7; QUAM caps. 4–5; Appendix D §4.5.3.10, ecuación (4). El modelo exacto depende de geometría, celdas y definición de señal.
:::

## Las unidades hacen coherente el modelo

En SI, $k_B$ se expresa en J/K, $T$ en K, $P$ en Pa, $L$ en m y $\sigma$ en m²; entonces $k_BT/P$ y $\sigma L$ tienen dimensión de volumen y $x$ es adimensional, expresable en mol/mol.

::: notes
Fuentes: [Página M2-02](../../paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md); [Handout teórico, §1.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 10–21 min. Referencias de la página: GUM-6 §§5.5–5.9 y 6.1–6.7; QUAM caps. 4–5; Appendix D §4.5.3.10, ecuación (4). El modelo exacto depende de geometría, celdas y definición de señal.
:::

## Convertir la unidad de la fracción molar

La salida adimensional del modelo puede expresarse en nmol/mol mediante $x_{\mathrm{nmol/mol}}=10^9x_{\mathrm{mol/mol}}$; la conversión debe aplicarse coherentemente al resultado y a las contribuciones de incertidumbre que lo acompañan.

::: notes
Fuentes: [Página M2-02](../../paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md); [Handout teórico, §1.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 10–21 min. Referencias de la página: GUM-6 §§5.5–5.9 y 6.1–6.7; QUAM caps. 4–5; Appendix D §4.5.3.10, ecuación (4). El modelo exacto depende de geometría, celdas y definición de señal.
:::

## Dos formas equivalentes del modelo

La igualdad $k_B=R/N_A$ permite escribir $x=-RT\ln(D)/(\sigma LPN_A)$ cuando $\sigma$ es la sección eficaz por molécula; cambiar la base de esa sección exige reformular las unidades y la ecuación.

::: notes
Fuentes: [Página M2-02](../../paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md); [Handout teórico, §1.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 10–21 min. Referencias de la página: GUM-6 §§5.5–5.9 y 6.1–6.7; QUAM caps. 4–5; Appendix D §4.5.3.10, ecuación (4). El modelo exacto depende de geometría, celdas y definición de señal.
:::

## Coeficiente macroscópico y sección molecular

El coeficiente $\alpha$ en atm⁻¹ cm⁻¹ y la sección eficaz molecular $\sigma$ tienen definiciones y unidades distintas; el valor numérico de uno no puede sustituirse directamente por el otro en una formulación diferente.

::: notes
Fuentes: [Página M2-02](../../paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md); [Handout teórico, §1.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 10–21 min. Referencias de la página: GUM-6 §§5.5–5.9 y 6.1–6.7; QUAM caps. 4–5; Appendix D §4.5.3.10, ecuación (4). El modelo exacto depende de geometría, celdas y definición de señal.
:::

## Temperatura termodinámica del gas

La entrada $T$ debe representar la temperatura del gas y expresarse en kelvin; introducir directamente grados Celsius cambia el significado del modelo y produce un resultado incompatible con su fundamento físico.

::: notes
Fuentes: [Página M2-02](../../paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md); [Handout teórico, §1.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 10–21 min. Referencias de la página: GUM-6 §§5.5–5.9 y 6.1–6.7; QUAM caps. 4–5; Appendix D §4.5.3.10, ecuación (4). El modelo exacto depende de geometría, celdas y definición de señal.
:::

## Presión absoluta en la celda

La entrada $P$ es la presión absoluta del gas en la región pertinente de la celda; una presión manométrica o una lectura tomada donde hay caídas no evaluadas no representa automáticamente esa magnitud.

::: notes
Fuentes: [Página M2-02](../../paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md); [Handout teórico, §1.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 10–21 min. Referencias de la página: GUM-6 §§5.5–5.9 y 6.1–6.7; QUAM caps. 4–5; Appendix D §4.5.3.10, ecuación (4). El modelo exacto depende de geometría, celdas y definición de señal.
:::

## Longitud óptica efectiva

La entrada $L$ debe representar el trayecto óptico efectivo de la medición, no únicamente una dimensión nominal; la geometría del instrumento y las correcciones aplicables deben corresponder al procedimiento utilizado.

::: notes
Fuentes: [Página M2-02](../../paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md); [Handout teórico, §1.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 10–21 min. Referencias de la página: GUM-6 §§5.5–5.9 y 6.1–6.7; QUAM caps. 4–5; Appendix D §4.5.3.10, ecuación (4). El modelo exacto depende de geometría, celdas y definición de señal.
:::

## Las correcciones reglamentarias tienen unidades

La ecuación reglamentaria citada incorpora factores $T/273$ y $760/P$ y una corrección asociada a pérdidas; allí se emplean kelvin y la convención de presión en mmHg, sin trasladar esos números a otra unidad sin conversión.

::: notes
Fuentes: [Página M2-02](../../paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md); [Handout teórico, §1.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 10–21 min. Referencias de la página: GUM-6 §§5.5–5.9 y 6.1–6.7; QUAM caps. 4–5; Appendix D §4.5.3.10, ecuación (4). El modelo exacto depende de geometría, celdas y definición de señal.
:::

## Del núcleo físico al resultado operativo

Beer–Lambert representa el núcleo fotométrico; un resultado definido aguas arriba, después de acondicionamiento o como promedio de red puede necesitar entradas adicionales para que el modelo corresponda a sus fronteras declaradas.

::: notes
Fuentes: [Página M2-02](../../paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md); [Handout teórico, §1.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 10–21 min. Referencias de la página: GUM-6 §§5.5–5.9 y 6.1–6.7; QUAM caps. 4–5; Appendix D §4.5.3.10, ecuación (4). El modelo exacto depende de geometría, celdas y definición de señal.
:::

## Una extensión debe tener respaldo físico

La expresión ilustrativa $x_{\mathrm{resultado}}=x_{\mathrm{BL}}f_{\mathrm{linea}}f_h+b_0$ incorpora factores de corrección de transmisión y humedad y un término de cero; cada entrada se conserva solo si pertenece al mensurando, está definida y tiene evidencia e incertidumbre.

::: notes
Fuentes: [Página M2-02](../../paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md); [Handout teórico, §1.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 10–21 min. Referencias de la página: GUM-6 §§5.5–5.9 y 6.1–6.7; QUAM caps. 4–5; Appendix D §4.5.3.10, ecuación (4). El modelo exacto depende de geometría, celdas y definición de señal.
:::

## Una derivada convierte cambios pequeños

El coeficiente $c_i=\partial x/\partial q_i$ es una derivada parcial evaluada en las mejores estimaciones disponibles, manteniendo fijas las demás entradas; expresa cuánto cambia la salida por un cambio pequeño de esa magnitud.

::: notes
Fuentes: [Página M2-03](../../paginas/M2_03_3_3_subbloque_3_coeficientes_de_sensibilidad_2129_min_acumulado_29_min.md); [Handout teórico, §4.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 21–29 min. La precisión sobre D→1 distingue sensibilidad absoluta y relativa y evita interpretar que la derivada absoluta diverge. No evaluar la forma x/(D ln D) exactamente en D=1.
:::

## Sensibilidad a temperatura

Al derivar $x=-k_BT\ln(D)/(\sigma LP)$ respecto de $T$, el factor restante es constante y se obtiene $c_T=-k_B\ln(D)/(\sigma LP)=x/T$; para absorción positiva, aumentar $T$ aumenta la fracción calculada.

::: notes
Fuentes: [Página M2-03](../../paginas/M2_03_3_3_subbloque_3_coeficientes_de_sensibilidad_2129_min_acumulado_29_min.md); [Handout teórico, §4.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 21–29 min. La precisión sobre D→1 distingue sensibilidad absoluta y relativa y evita interpretar que la derivada absoluta diverge. No evaluar la forma x/(D ln D) exactamente en D=1.
:::

## Sensibilidad a presión

Como el modelo contiene $P^{-1}$, derivar respecto de presión produce $c_P=k_BT\ln(D)/(\sigma LP^2)=-x/P$; con las demás entradas fijas, una presión mayor reduce la fracción molar calculada.

::: notes
Fuentes: [Página M2-03](../../paginas/M2_03_3_3_subbloque_3_coeficientes_de_sensibilidad_2129_min_acumulado_29_min.md); [Handout teórico, §4.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 21–29 min. La precisión sobre D→1 distingue sensibilidad absoluta y relativa y evita interpretar que la derivada absoluta diverge. No evaluar la forma x/(D ln D) exactamente en D=1.
:::

## Sensibilidad a longitud óptica

La longitud aparece mediante $L^{-1}$, por lo que $c_L=k_BT\ln(D)/(\sigma PL^2)=-x/L$; para la misma absorción observada, un camino óptico mayor conduce a una fracción calculada menor.

::: notes
Fuentes: [Página M2-03](../../paginas/M2_03_3_3_subbloque_3_coeficientes_de_sensibilidad_2129_min_acumulado_29_min.md); [Handout teórico, §4.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 21–29 min. La precisión sobre D→1 distingue sensibilidad absoluta y relativa y evita interpretar que la derivada absoluta diverge. No evaluar la forma x/(D ln D) exactamente en D=1.
:::

## Sensibilidad a sección eficaz

La sección eficaz aparece mediante $\sigma^{-1}$ y su derivada es $c_\sigma=k_BT\ln(D)/(LP\sigma^2)=-x/\sigma$; aumentar la capacidad de absorción atribuida a cada molécula reduce el valor calculado para la misma señal.

::: notes
Fuentes: [Página M2-03](../../paginas/M2_03_3_3_subbloque_3_coeficientes_de_sensibilidad_2129_min_acumulado_29_min.md); [Handout teórico, §4.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 21–29 min. La precisión sobre D→1 distingue sensibilidad absoluta y relativa y evita interpretar que la derivada absoluta diverge. No evaluar la forma x/(D ln D) exactamente en D=1.
:::

## Sensibilidad a transmitancia

Al derivar el logaritmo se obtiene $c_D=-k_BT/(\sigma LPD)=x/(D\ln D)$ para $0<D<1$; una transmitancia mayor significa menor absorción y produce un cambio negativo de la fracción molar calculada.

::: notes
Fuentes: [Página M2-03](../../paginas/M2_03_3_3_subbloque_3_coeficientes_de_sensibilidad_2129_min_acumulado_29_min.md); [Handout teórico, §4.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 21–29 min. La precisión sobre D→1 distingue sensibilidad absoluta y relativa y evita interpretar que la derivada absoluta diverge. No evaluar la forma x/(D ln D) exactamente en D=1.
:::

## De incertidumbre de entrada a contribución

La magnitud de la contribución estándar es $u_i(x)=\lvert c_i\rvert u(q_i)$; el coeficiente convierte la unidad de la entrada en la unidad del mensurando y permite comparar efectos originalmente expresados en unidades diferentes.

::: notes
Fuentes: [Página M2-03](../../paginas/M2_03_3_3_subbloque_3_coeficientes_de_sensibilidad_2129_min_acumulado_29_min.md); [Handout teórico, §4.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 21–29 min. La precisión sobre D→1 distingue sensibilidad absoluta y relativa y evita interpretar que la derivada absoluta diverge. No evaluar la forma x/(D ln D) exactamente en D=1.
:::

## El signo tiene una función física

El signo de $c_i$ indica la dirección de respuesta del modelo y se conserva al trabajar con covarianzas; la contribución estándar expresada como magnitud es no negativa y utiliza el valor absoluto del coeficiente.

::: notes
Fuentes: [Página M2-03](../../paginas/M2_03_3_3_subbloque_3_coeficientes_de_sensibilidad_2129_min_acumulado_29_min.md); [Handout teórico, §4.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 21–29 min. La precisión sobre D→1 distingue sensibilidad absoluta y relativa y evita interpretar que la derivada absoluta diverge. No evaluar la forma x/(D ln D) exactamente en D=1.
:::

## Sensibilidades relativas de escala

Los coeficientes normalizados $Tc_T/x=1$ y $Pc_P/x=Lc_L/x=\sigma c_\sigma/x=-1$ muestran que un cambio relativo pequeño de una entrada de escala produce, aproximadamente, el mismo cambio relativo de salida con el signo correspondiente.

::: notes
Fuentes: [Página M2-03](../../paginas/M2_03_3_3_subbloque_3_coeficientes_de_sensibilidad_2129_min_acumulado_29_min.md); [Handout teórico, §4.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 21–29 min. La precisión sobre D→1 distingue sensibilidad absoluta y relativa y evita interpretar que la derivada absoluta diverge. No evaluar la forma x/(D ln D) exactamente en D=1.
:::

## Baja absorción y sensibilidad relativa

Cuando $D$ tiende a uno, $x$ tiende a cero y la sensibilidad relativa $c_D/x=1/(D\ln D)$ crece en magnitud; la sensibilidad absoluta $c_D=-k_BT/(\sigma LPD)$ permanece finita si las demás entradas están fijas.

::: notes
Fuentes: [Página M2-03](../../paginas/M2_03_3_3_subbloque_3_coeficientes_de_sensibilidad_2129_min_acumulado_29_min.md); [Handout teórico, §4.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 21–29 min. La precisión sobre D→1 distingue sensibilidad absoluta y relativa y evita interpretar que la derivada absoluta diverge. No evaluar la forma x/(D ln D) exactamente en D=1.
:::

## Identificar fuentes desde el proceso

Recorra las entradas explícitas, las operaciones de generación, transporte, acondicionamiento, lectura y procesamiento, y las influencias externas; después depure efectos ya cubiertos para que cada fuente tenga una ubicación física y documental en el modelo.

::: notes
Fuentes: [Página M2-04](../../paginas/M2_04_3_4_subbloque_4_fuentes_fisicas_y_componentes_constantes_o_proporcionales_2936_min_acumulado_36_min.md). Bloque temporal: 29–36 min. Fuentes de la página: QUAM cap. 6 y apéndices C–D; NISTIR 6963 §§7–8 y 11; GUM-6 §§5.5–5.9.
:::

## Pérdidas de ozono y punto de atribución

Las pérdidas en líneas o superficies pueden reducir el ozono que llega a la celda respecto del valor aguas arriba; una pérdida conocida se corrige cuando corresponde al mensurando y se conserva la incertidumbre residual de su corrección.

::: notes
Fuentes: [Página M2-04](../../paginas/M2_04_3_4_subbloque_4_fuentes_fisicas_y_componentes_constantes_o_proporcionales_2936_min_acumulado_36_min.md). Bloque temporal: 29–36 min. Fuentes de la página: QUAM cap. 6 y apéndices C–D; NISTIR 6963 §§7–8 y 11; GUM-6 §§5.5–5.9.
:::

## El sensor debe representar al gas

La calibración de un sensor de temperatura no demuestra por sí sola que su lectura represente el gas en el volumen óptico; ubicación, gradientes, estabilidad y diferencia sensor–gas deben evaluarse según la configuración utilizada.

::: notes
Fuentes: [Página M2-04](../../paginas/M2_04_3_4_subbloque_4_fuentes_fisicas_y_componentes_constantes_o_proporcionales_2936_min_acumulado_36_min.md). Bloque temporal: 29–36 min. Fuentes de la página: QUAM cap. 6 y apéndices C–D; NISTIR 6963 §§7–8 y 11; GUM-6 §§5.5–5.9.
:::

## La presión exige representatividad

La calibración, resolución y estabilidad del sensor de presión se consideran junto con su ubicación y las caídas de presión pertinentes; se separan como fuentes únicamente cuando no están ya contenidas en otra estimación agregada.

::: notes
Fuentes: [Página M2-04](../../paginas/M2_04_3_4_subbloque_4_fuentes_fisicas_y_componentes_constantes_o_proporcionales_2936_min_acumulado_36_min.md). Bloque temporal: 29–36 min. Fuentes de la página: QUAM cap. 6 y apéndices C–D; NISTIR 6963 §§7–8 y 11; GUM-6 §§5.5–5.9.
:::

## Resolución y ruido del cociente óptico

La incertidumbre de la transmitancia puede recibir aportes de resolución digital, ruido óptico, estabilidad de la fuente, detección electrónica y cálculo del cociente; una incertidumbre casi fija de señal puede dominar relativamente cerca de cero.

::: notes
Fuentes: [Página M2-04](../../paginas/M2_04_3_4_subbloque_4_fuentes_fisicas_y_componentes_constantes_o_proporcionales_2936_min_acumulado_36_min.md). Bloque temporal: 29–36 min. Fuentes de la página: QUAM cap. 6 y apéndices C–D; NISTIR 6963 §§7–8 y 11; GUM-6 §§5.5–5.9.
:::

## Resolución bajo una distribución rectangular

Si una lectura se redondea con paso $q$ y el error se modela uniforme entre $-q/2$ y $q/2$, su incertidumbre estándar es $u_{\mathrm{res}}=q/\sqrt{12}$; esa asignación requiere justificar los límites y comprobar que no duplica la dispersión ya evaluada.

::: notes
Fuentes: [Página M2-04](../../paginas/M2_04_3_4_subbloque_4_fuentes_fisicas_y_componentes_constantes_o_proporcionales_2936_min_acumulado_36_min.md); [Handout teórico, §3.2](../../handout/handout_teorico_gum_o3.md); [Handout teórico, §4.3](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 29–36 min. Anticipo de Tipo B: la fórmula se deduce del semiancho q/2 y u=a/√3 del handout.
:::

## Contribuciones proporcionales al resultado

Si las incertidumbres relativas de $T$, $P$, $L$ y $\sigma$ son aproximadamente constantes, sus contribuciones estándar aumentan proporcionalmente con $x$; la clasificación depende del modelo y del intervalo en que esa aproximación es válida.

::: notes
Fuentes: [Página M2-04](../../paginas/M2_04_3_4_subbloque_4_fuentes_fisicas_y_componentes_constantes_o_proporcionales_2936_min_acumulado_36_min.md). Bloque temporal: 29–36 min. 
:::

## Contribuciones aproximadamente constantes

La resolución, el ruido, la corrección residual de cero o una pérdida expresada como cantidad fija pueden producir contribuciones casi constantes en fracción molar dentro de un intervalo definido; el comportamiento debe sostenerse con evidencia.

::: notes
Fuentes: [Página M2-04](../../paginas/M2_04_3_4_subbloque_4_fuentes_fisicas_y_componentes_constantes_o_proporcionales_2936_min_acumulado_36_min.md). Bloque temporal: 29–36 min. 
:::

## La fila del presupuesto debe ser auditable

Cada entrada del presupuesto registra estimación, unidad, distribución o método, divisor, incertidumbre estándar, grados de libertad, sensibilidad, contribución y origen; esta estructura permite seguir el camino desde la información disponible hasta su efecto en el resultado.

::: notes
Fuentes: [Página M2-04](../../paginas/M2_04_3_4_subbloque_4_fuentes_fisicas_y_componentes_constantes_o_proporcionales_2936_min_acumulado_36_min.md); [Handout teórico, §4.4](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 29–36 min. 
:::

## Depurar antes de combinar

Antes de añadir una fuente, identifique qué efecto representa, dónde actúa en el modelo y si está contenido en otra estimación; repetir presión o temperatura internas de un patrón cuya incertidumbre certificada ya las incluye produciría doble conteo.

::: notes
Fuentes: [Página M2-04](../../paginas/M2_04_3_4_subbloque_4_fuentes_fisicas_y_componentes_constantes_o_proporcionales_2936_min_acumulado_36_min.md); [Handout teórico, §4.3](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 29–36 min. 
:::

## Ejercicio — Organización del trabajo

Dedique dos minutos a especificar mensurando y fronteras, cinco al cálculo individual, tres a comparar en parejas y dos a la puesta en común; complete las consignas antes de consultar el solucionario.

::: notes
Fuentes: [Módulo 2](../../modulos/M2_modelo_medicion.md). Bloque temporal: 36–48 min. Módulo 2 §4; las consignas siguientes se presentan juntas antes de trabajar.
:::

## Ejercicio — Datos del punto de medición

Utilice $x=100\ \mathrm{nmol/mol}$, $T=298.15\ \mathrm{K}$, $P=101.325\ \mathrm{kPa}$, $u(T)=0.15\ \mathrm{K}$ y $u(P)=0.05\ \mathrm{kPa}$; las dos incertidumbres de entrada ya están expresadas como incertidumbres estándar.

::: notes
Fuentes: [Módulo 2](../../modulos/M2_modelo_medicion.md). Bloque temporal: 36–48 min. Tareas 1–5 del módulo: no se solicita combinar las contribuciones en una incertidumbre total.
:::

## Ejercicio — Calcular las sensibilidades

Calcule $c_T=x/T$ en nmol mol⁻¹ K⁻¹ y $c_P=-x/P$ en nmol mol⁻¹ kPa⁻¹; muestre las sustituciones y conserve el signo de cada coeficiente para interpretar la dirección de respuesta.

::: notes
Fuentes: [Módulo 2](../../modulos/M2_modelo_medicion.md). Bloque temporal: 36–48 min. Tareas 1–5 del módulo: no se solicita combinar las contribuciones en una incertidumbre total.
:::

## Ejercicio — Calcular las contribuciones

Calcule $u_T(x)=\lvert c_T\rvert u(T)$ y $u_P(x)=\lvert c_P\rvert u(P)$ en nmol/mol; muestre cómo se cancelan las unidades de entrada antes de comparar las magnitudes de las contribuciones.

::: notes
Fuentes: [Módulo 2](../../modulos/M2_modelo_medicion.md). Bloque temporal: 36–48 min. Tareas 1–5 del módulo: no se solicita combinar las contribuciones en una incertidumbre total.
:::

## Ejercicio — Interpretar y comparar

Explique por qué el coeficiente de temperatura es positivo y el de presión es negativo; indique qué contribución es mayor y si la diferencia entre ambas resulta relevante para este ejemplo.

::: notes
Fuentes: [Módulo 2](../../modulos/M2_modelo_medicion.md). Bloque temporal: 36–48 min. Tareas 1–5 del módulo: no se solicita combinar las contribuciones en una incertidumbre total.
:::

## Ejercicio — Completar el mensurando

Complete: «Fracción molar de O₃ en ________, atribuida al punto ________, expresada en ________, obtenida mediante ________ y promediada durante ________; línea, filtro, acondicionamiento y representatividad quedan [incluidos/excluidos]».

::: notes
Fuentes: [Módulo 2](../../modulos/M2_modelo_medicion.md). Bloque temporal: 36–48 min. Tareas 6, 7 y 8, respectivamente.
:::

## Ejercicio — Aclarar qué representan T y P

Indique si los valores de temperatura y presión representan la indicación del sensor, el gas real dentro de la celda o ambos; anote la evidencia que respalda esa interpretación o el vacío que debe confirmarse.

::: notes
Fuentes: [Módulo 2](../../modulos/M2_modelo_medicion.md). Bloque temporal: 36–48 min. Tareas 6, 7 y 8, respectivamente.
:::

## Ejercicio — Añadir una fuente pertinente

Proponga una fuente que no aparezca explícita en la ecuación básica e indique si entraría como factor unitario, término aditivo u otra entrada; justifique que pertenece a las fronteras declaradas y no duplica una evaluación existente.

::: notes
Fuentes: [Módulo 2](../../modulos/M2_modelo_medicion.md). Bloque temporal: 36–48 min. Tareas 6, 7 y 8, respectivamente.
:::

## Ejercicio — Comprobación opcional por perturbación

Como comprobación, aumente una entrada en su incertidumbre estándar, recalcule la salida y compare la magnitud del cambio con $\lvert c_i\rvert u(q_i)$; mantenga las demás entradas fijas y recuerde que se trata de una aproximación local.

::: notes
Fuentes: [Módulo 2](../../modulos/M2_modelo_medicion.md); [Handout teórico, §4.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 36–48 min. Recurso opcional: QUAM App. E.2, páginas editoriales 106–107 (PDF 112–113), citado en el módulo. No sustituye la derivación principal.
:::

## Solucionario — Derivar respecto de temperatura

Al mantener $P$, $D$, $\sigma$ y $L$ constantes, la derivada del modelo es $c_T=-k_B\ln(D)/(\sigma LP)=x/T$; el factor que multiplica a la temperatura coincide con la fracción molar dividida por su temperatura.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: puesta en común o consulta posterior. SOL_M2 §§2.1–2.6. Se muestran las dos contribuciones por separado; no constituyen el presupuesto completo de incertidumbre.
:::

## Solucionario — Derivar respecto de presión

Al mantener $T$, $D$, $\sigma$ y $L$ constantes, la derivada es $c_P=k_BT\ln(D)/(\sigma LP^2)=-x/P$; el signo negativo proviene de la dependencia inversa de la fracción molar respecto de presión.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: puesta en común o consulta posterior. SOL_M2 §§2.1–2.6. Se muestran las dos contribuciones por separado; no constituyen el presupuesto completo de incertidumbre.
:::

## Solucionario — Valor de la sensibilidad a T

La sustitución $c_T=100/298.15\approx+0.33540\ \mathrm{nmol\,mol^{-1}\,K^{-1}}$ conserva temperatura en kelvin y produce el cambio de fracción molar por cada kelvin de variación, con las demás entradas fijas.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: puesta en común o consulta posterior. SOL_M2 §§2.1–2.6. Se muestran las dos contribuciones por separado; no constituyen el presupuesto completo de incertidumbre.
:::

## Solucionario — Valor de la sensibilidad a P

La sustitución $c_P=-100/101.325\approx-0.98692\ \mathrm{nmol\,mol^{-1}\,kPa^{-1}}$ utiliza presión absoluta en kilopascales; la unidad elegida también debe emplearse en la incertidumbre de presión que se multiplica después.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: puesta en común o consulta posterior. SOL_M2 §§2.1–2.6. Se muestran las dos contribuciones por separado; no constituyen el presupuesto completo de incertidumbre.
:::

## Solucionario — Contribución de temperatura

Multiplicar la sensibilidad por la incertidumbre da $u_T(x)=(100/298.15)\times0.15\approx0.05031\ \mathrm{nmol/mol}$; los kelvin se cancelan y la contribución queda en la unidad del mensurando, aproximadamente $0.0503\ \mathrm{nmol/mol}$.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: puesta en común o consulta posterior. SOL_M2 §§2.1–2.6. Se muestran las dos contribuciones por separado; no constituyen el presupuesto completo de incertidumbre.
:::

## Solucionario — Contribución de presión

Multiplicar la magnitud de la sensibilidad por la incertidumbre da $u_P(x)=(100/101.325)\times0.05\approx0.04935\ \mathrm{nmol/mol}$; los kilopascales se cancelan y la contribución es no negativa, sin redondear los valores intermedios del cálculo.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: puesta en común o consulta posterior. SOL_M2 §§2.1–2.6. Precisión editorial: el valor sin redondeo intermedio es 0.0493461633 nmol/mol; aquí se informa 0.04935 (cinco decimales). El 0.0494 de la fuente procede del redondeo sucesivo de 0.04935; a cuatro decimales desde el valor completo se obtiene 0.0493. Se muestran las dos contribuciones por separado; no constituyen el presupuesto completo de incertidumbre.
:::

## Solucionario — Comparación en la misma unidad

La contribución de temperatura es ligeramente mayor: $u_T-u_P\approx0.00096\ \mathrm{nmol/mol}$ y $u_T/u_P\approx1.0195$; la diferencia relativa es cercana al 2 % y ambas contribuciones son de magnitud similar para este ejemplo.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: puesta en común o consulta posterior. SOL_M2 §§2.1–2.6. Se muestran las dos contribuciones por separado; no constituyen el presupuesto completo de incertidumbre.
:::

## Solucionario — Interpretación de los signos

Manteniendo las demás entradas fijas, aumentar la temperatura aumenta la fracción calculada y aumentar la presión la reduce; esos signos describen la respuesta del modelo y no convierten ninguna incertidumbre estándar en negativa.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: puesta en común o consulta posterior. SOL_M2 §§2.1–2.6. Se muestran las dos contribuciones por separado; no constituyen el presupuesto completo de incertidumbre.
:::

## Solucionario — Una especificación coherente

Una respuesta posible es: fracción molar de O₃ en aire seco dentro de la celda fotométrica, atribuida al volumen óptico efectivo, expresada en nmol/mol, obtenida mediante Beer–Lambert con T y P medidas y promediada durante el intervalo establecido por el procedimiento.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: puesta en común o consulta posterior. SOL_M2 §2.7. El intervalo de promedio debe completarse con el procedimiento real; el curso no proporciona un tiempo numérico para inventarlo.
:::

## Solucionario — Fronteras de esa respuesta

En ese ejemplo, línea y filtro aguas arriba quedan excluidos del mensurando fotométrico, el acondicionamiento interno pertinente queda incluido y la representatividad espacial y temporal del aire ambiente queda excluida; otra frontera es válida si se declara y modela coherentemente.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: puesta en común o consulta posterior. SOL_M2 §2.7. El intervalo de promedio debe completarse con el procedimiento real; el curso no proporciona un tiempo numérico para inventarlo.
:::

## Solucionario — Representatividad de T y P

Temperatura y presión deben representar al gas real en la región pertinente de la celda; ubicación, calibración y representatividad del sensor necesitan evidencia, y conocer solo su indicación deja la diferencia sensor–gas como vacío por investigar o efecto por evaluar.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: puesta en común o consulta posterior. SOL_M2 §2.7. El intervalo de promedio debe completarse con el procedimiento real; el curso no proporciona un tiempo numérico para inventarlo.
:::

## Solucionario — Fuente adicional coherente

Para el mensurando definido dentro de la celda, una corrección residual de cero puede incorporarse como término aditivo $b_0$ en $x_{\mathrm{resultado}}=x_{\mathrm{BL}}+b_0$; su evidencia e incertidumbre se conservan si no están ya cubiertas por la evaluación fotométrica.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md); [Página M2-02](../../paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md). Bloque temporal: puesta en común o consulta posterior. SOL_M2 §2.7. Los factores nominalmente unitarios también pueden tener incertidumbre; su sentido físico y su convención deben declararse.
:::

## Solucionario — Cuándo añadir factores

Un factor de corrección de pérdidas de línea o humedad puede ser pertinente si el mensurando incluye esos efectos y su definición está documentada; no se añade automáticamente a la respuesta anterior cuando la línea queda fuera de sus fronteras.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md); [Página M2-02](../../paginas/M2_02_3_2_subbloque_2_modelo_de_fraccion_molar_y_condiciones_fisicas_1021_min_acumulado_21_min.md). Bloque temporal: puesta en común o consulta posterior. SOL_M2 §2.7. Los factores nominalmente unitarios también pueden tener incertidumbre; su sentido físico y su convención deben declararse.
:::

## Solucionario — Respuesta completa

La respuesta es completa cuando deriva y calcula coeficientes y contribuciones con unidades, explica los signos, compara magnitudes, especifica mensurando y fronteras, demuestra qué representan T/P y ubica una fuente adicional pertinente sin duplicarla.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: retroalimentación o consulta posterior. SOL_M2 §§4–5. Las diferencias de cálculo se evalúan a partir de datos completos, no solo del número final.
:::

## Solucionario — Respuesta parcial

La respuesta es parcial cuando el procedimiento es recuperable, pero presenta un error menor de cálculo o redondeo, una unidad incompleta, solo parte de los resultados o una interpretación insuficiente de signos y comparación.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: retroalimentación o consulta posterior. SOL_M2 §§4–5. Las diferencias de cálculo se evalúan a partir de datos completos, no solo del número final.
:::

## Solucionario — Respuesta incorrecta

Son errores sustantivos usar Celsius directamente en el modelo, asignar signo positivo a la sensibilidad de presión, informar una incertidumbre negativa o comparar incertidumbres de temperatura y presión sin convertirlas a la unidad del mensurando.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: retroalimentación o consulta posterior. SOL_M2 §§4–5. Las diferencias de cálculo se evalúan a partir de datos completos, no solo del número final.
:::

## Solucionario — Criterio sobre el redondeo

Son aceptables pequeñas diferencias de redondeo cuando fórmulas, procedimiento y unidades son correctos; por ejemplo, contribuciones de 0.050 y 0.049 nmol/mol conservan la conclusión de magnitudes similares y no deben interpretarse como resultados contradictorios.

::: notes
Fuentes: [SOL_M2](../../modulos/soluciones/SOL_M2.md). Bloque temporal: retroalimentación o consulta posterior. SOL_M2 §§4–5. Las diferencias de cálculo se evalúan a partir de datos completos, no solo del número final.
:::

## Del modelo al presupuesto en M3

El modelo físico ya permite identificar entradas, signos y contribuciones en la unidad del mensurando; en M3 asignaremos incertidumbres estándar a las entradas, distinguiremos evaluaciones Tipo A y Tipo B y comenzaremos un presupuesto defendible.

::: notes
Fuentes: [Módulo 2](../../modulos/M2_modelo_medicion.md). Bloque temporal: cierre y transición a M3. 
:::
