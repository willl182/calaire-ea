## Módulo 6: NO, NO₂ y NOₓ

La quimioluminiscencia detecta monóxido de nitrógeno (NO); el dióxido de nitrógeno (NO₂) se obtiene mediante conversión y diferencia, por lo que el modelo debe representar canales, convertidor, línea de muestra y dependencias antes de combinar incertidumbres.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §§1–2. Apertura; 2 min del bloque 0–12 min.
:::

## Objetivo 1 — Explicar la señal

Al finalizar podremos explicar la reacción quimioluminiscente y seguir la ruta de señal desde la cámara de reacción hasta el detector.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §2, objetivo 1. Apertura; tiempo incluido en 0–12 min.
:::

## Objetivo 2 — Distinguir los canales

Al finalizar podremos distinguir el canal NO, el canal de óxidos de nitrógeno totales (NOₓ) y el NO₂ calculado, sin describir este último como lectura directa.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §2, objetivo 2. Apertura; tiempo incluido en 0–12 min.
:::

## Objetivo 3 — Formular el modelo

Al finalizar podremos formular el modelo diferencial, incorporar la eficiencia del convertidor cuando corresponda y evitar aplicar esa corrección dos veces.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §2, objetivo 3. Apertura; tiempo incluido en 12–27 min.
:::

## Objetivo 4 — Separar propiedades del convertidor

Al finalizar podremos distinguir eficiencia, selectividad y estabilidad del convertidor y asignar a cada propiedad su evidencia pertinente.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §2, objetivo 4. Apertura; tiempo incluido en 12–27 min.
:::

## Objetivo 5 — Identificar las fuentes

Al finalizar podremos identificar fuentes del detector, la titulación en fase gaseosa, la matriz, el muestreo, el convertidor y la operación.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §2, objetivo 5. Apertura; tiempo incluido en 27–45 min.
:::

## Objetivo 6 — Estandarizar la evidencia

Al finalizar podremos convertir certificados, regresiones, ensayos y límites en contribuciones estándar, separando un criterio de aceptación de una incertidumbre.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §2, objetivo 6. Apertura; tiempo incluido en 27–45 min.
:::

## Objetivo 7 — Reconstruir el Anexo F

Al finalizar podremos reconstruir el presupuesto informativo de BS EN 14211 a 104 nmol/mol, reconocer sus contribuciones dominantes y declarar sus límites documentales.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §2, objetivo 7. Apertura; tiempo incluido en 55–67 min.
:::

## Objetivo 8 — Propagar la covarianza

Al finalizar podremos propagar la covarianza entre los canales NO y NOₓ conservando los signos de sus coeficientes de sensibilidad.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §2, objetivo 8. Apertura; tiempo incluido en 12–27 min.
:::

## Objetivo 9 — Diagnosticar GPT y línea

Al finalizar podremos diagnosticar la eficiencia mediante titulación en fase gaseosa (GPT) y evaluar formación de NO₂ en la línea de muestra.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §2, objetivo 9. Apertura; tiempo incluido en ejercicio 67–82 min.
:::

## Objetivo 10 — Proponer controles

Al finalizar podremos proponer controles operativos defendibles para caudal, residencia, temperatura, filtros, convertidor, calibración y revisión documental.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §2, objetivo 10. Apertura; tiempo incluido en cierre 82–90 min.
:::

## Sección 3.1 — Qué mide el analizador {.separador}

Comenzaremos por la reacción, la arquitectura y el significado de cada canal.

::: notes
Fuente: [Página M6-01](../../paginas/M6_01_3_1_que_mide_analizador_nox_0_00_a_0_12_acumulado_0_12_12_min.md). Separador; bloque 0–12 min.
:::

## La reacción produce luz

El NO reacciona con ozono para formar NO₂ excitado y oxígeno: $\mathrm{NO+O_3\rightarrow NO_2^*+O_2}$; al relajarse, $\mathrm{NO_2^*\rightarrow NO_2+h\nu}$, emite luz que el instrumento convierte en señal.

::: notes
Fuente: [Página M6-01](../../paginas/M6_01_3_1_que_mide_analizador_nox_0_00_a_0_12_acumulado_0_12_12_min.md). Bloque 0–12 min.
:::

## El detector responde a NO

La emisión ocupa una región amplia del infrarrojo cercano, con máximo aproximado alrededor de 1200 nm; la intensidad detectada representa el NO que llega a la cámara bajo las condiciones de reacción y operación del sistema.

::: notes
Fuentes: [Página M6-01](../../paginas/M6_01_3_1_que_mide_analizador_nox_0_00_a_0_12_acumulado_0_12_12_min.md) y [handout NO/NOx, §1](../../handout/handout_no_nox.md). Bloque 0–12 min.
:::

## La ruta física también pertenece al modelo

La cámara con exceso de O₃, el filtro óptico, el detector, la bomba, los orificios y el control de presión y flujo condicionan la respuesta; una ecuación química correcta no basta si omite la arquitectura real.

::: notes
Fuente: [Página M6-01](../../paginas/M6_01_3_1_que_mide_analizador_nox_0_00_a_0_12_acumulado_0_12_12_min.md). Bloque 0–12 min.
:::

## El canal NO evita el convertidor

El canal NO conduce la muestra sin convertir hasta la cámara y estima la fracción de cantidad de sustancia de NO, normalmente expresada en nmol/mol sobre la base definida por el procedimiento.

::: notes
Fuentes: [Página M6-01](../../paginas/M6_01_3_1_que_mide_analizador_nox_0_00_a_0_12_acumulado_0_12_12_min.md) y [handout NO/NOx, §1](../../handout/handout_no_nox.md). Bloque 0–12 min.
:::

## El canal NOₓ usa el convertidor

El canal NOₓ conduce la muestra por un convertidor NO₂→NO y responde al NO original, al NO derivado del NO₂ convertido y, según la selectividad, a otras especies nitrogenadas convertibles.

::: notes
Fuente: [handout NO/NOx, §1](../../handout/handout_no_nox.md). Bloque 0–12 min.
:::

## Los equipos pueden conmutar o medir en paralelo

La arquitectura puede alternar una única ruta entre NO y NOₓ o emplear canales paralelos; esta decisión afecta sincronización, fuentes compartidas y covarianza, y debe comprobarse en el manual del equipo instalado.

::: notes
Fuente: [Página M6-01](../../paginas/M6_01_3_1_que_mide_analizador_nox_0_00_a_0_12_acumulado_0_12_12_min.md). Bloque 0–12 min.
:::

## NO₂ es una diferencia pequeña

En el ejemplo que se resolverá después, NOₓ=205 nmol/mol y NO=200 nmol/mol producen una diferencia de solo 5 nmol/mol; por eso las incertidumbres absolutas y la dependencia de ambos canales resultan decisivas.

::: notes
Fuente: [Página M6-01](../../paginas/M6_01_3_1_que_mide_analizador_nox_0_00_a_0_12_acumulado_0_12_12_min.md). Dato particular del ejercicio, anticipado solo para motivar; bloque 0–12 min.
:::

## Sección 3.2 — Modelo y convertidor {.separador}

Ahora relacionaremos la diferencia de canales con la eficiencia y con la covarianza.

::: notes
Fuente: [Página M6-02](../../paginas/M6_02_3_2_modelo_convertidor_y_covarianza_0_12_a_0_27_acumulado_0_27_15_min.md). Separador; bloque 12–27 min.
:::

## El modelo mínimo usa la diferencia

Cuando las salidas ya representan correctamente sus canales, el modelo mínimo es $c_{NO_2}=c_{NO_x}-c_{NO}$, donde cada magnitud debe compartir unidad, base de fracción molar y referencia temporal compatibles.

::: notes
Fuentes: [Página M6-02](../../paginas/M6_02_3_2_modelo_convertidor_y_covarianza_0_12_a_0_27_acumulado_0_27_15_min.md) y [handout NO/NOx, §2](../../handout/handout_no_nox.md). Bloque 12–27 min.
:::

## La eficiencia puede requerir corrección

Si la arquitectura exige una corrección explícita, el modelo es $c_{NO_2}=(c_{NO_x}-c_{NO})/\eta_c$, donde $\eta_c$ es la fracción de NO₂ que el convertidor transforma en NO bajo las condiciones evaluadas.

::: notes
Fuente: [handout NO/NOx, §§2–3](../../handout/handout_no_nox.md). Bloque 12–27 min.
:::

## El software decide si se corrige

Antes de dividir por $\eta_c$ se deben confirmar la definición de las salidas, la ruta de calibración y el tratamiento interno del firmware; si el instrumento ya corrigió la eficiencia, una segunda división duplica la corrección.

::: notes
Fuentes: [Página M6-02](../../paginas/M6_02_3_2_modelo_convertidor_y_covarianza_0_12_a_0_27_acumulado_0_27_15_min.md) y [handout NO/NOx, §2](../../handout/handout_no_nox.md). Bloque 12–27 min.
:::

## Los coeficientes conservan los signos

Para el modelo corregido, $\partial c_{NO_2}/\partial c_{NO_x}=1/\eta_c$, $\partial c_{NO_2}/\partial c_{NO}=-1/\eta_c$ y $c_\eta=\partial c_{NO_2}/\partial\eta_c=-(c_{NO_x}-c_{NO})/\eta_c^2$; el signo negativo del canal NO determina el término cruzado.

::: notes
Fuente: [Página M6-02](../../paginas/M6_02_3_2_modelo_convertidor_y_covarianza_0_12_a_0_27_acumulado_0_27_15_min.md). Bloque 12–27 min.
:::

## La varianza de los canales conserva la covarianza

La contribución conjunta de los canales es $V_{can}=[u^2(NO_x)+u^2(NO)-2\operatorname{cov}(NO_x,NO)]/\eta_c^2$. El signo negativo procede de la resta entre canales. La duplicación de términos de precisión en la ecuación EN representa ambos canales; si se calcula la diferencia con covarianza, no se añaden otra vez esas precisiones como filas independientes.

::: notes
Fuentes: [Página M6-02](../../paginas/M6_02_3_2_modelo_convertidor_y_covarianza_0_12_a_0_27_acumulado_0_27_15_min.md) y [handout GUM, §4.2](../../handout/handout_teorico_gum_o3.md). Bloque 12–27 min.
:::

## La eficiencia aporta su propia varianza

La contribución de eficiencia es $V_\eta=c_\eta^2u^2(\eta_c)$, usando la sensibilidad ya definida. No sumar además $u_{EC}^2$ del presupuesto EN si representa el mismo efecto; $u(\eta_c)$ es adimensional y $u_{EC}$ se expresa en nmol/mol.

::: notes
Fuentes: [Página M6-02](../../paginas/M6_02_3_2_modelo_convertidor_y_covarianza_0_12_a_0_27_acumulado_0_27_15_min.md) y [handout GUM, §4.2](../../handout/handout_teorico_gum_o3.md). Bloque 12–27 min.
:::

## La combinación completa el modelo diferencial

Si la eficiencia es independiente de los canales, la varianza total es $u^2(c_{NO_2})=V_{can}+V_\eta$. Si también comparte fuentes con ellos, deben incluirse los términos cruzados correspondientes.

::: notes
Fuentes: [Página M6-02](../../paginas/M6_02_3_2_modelo_convertidor_y_covarianza_0_12_a_0_27_acumulado_0_27_15_min.md) y [handout GUM, §4.2](../../handout/handout_teorico_gum_o3.md). Bloque 12–27 min.
:::

## La correlación exige evidencia

Una correlación positiva entre canales reduce la varianza de esta diferencia porque sus coeficientes tienen signos opuestos; su valor no se elige para mejorar el resultado, sino que se estima con datos o se justifica mediante fuentes compartidas.

::: notes
Fuentes: [Página M6-02](../../paginas/M6_02_3_2_modelo_convertidor_y_covarianza_0_12_a_0_27_acumulado_0_27_15_min.md) y [handout NO/NOx, §2](../../handout/handout_no_nox.md). Bloque 12–27 min.
:::

## Eficiencia responde cuánto se convierte

La eficiencia cuantifica la fracción de NO₂ convertida en NO; ni $1-\eta_c$ ni la distancia a 100 % representan por sí mismas la incertidumbre estándar de la eficiencia.

::: notes
Fuente: [handout NO/NOx, §3](../../handout/handout_no_nox.md). Bloque 12–27 min.
:::

## Selectividad responde qué más se convierte

La selectividad describe la respuesta frente a especies distintas de NO₂, como HNO₃, HONO, nitrato de peroxiacetilo, NH₃ y otros NOy; una eficiencia alta no demuestra selectividad suficiente.

::: notes
Fuente: [Página M6-02](../../paginas/M6_02_3_2_modelo_convertidor_y_covarianza_0_12_a_0_27_acumulado_0_27_15_min.md). Definir PAN como nitrato de peroxiacetilo antes de usar la sigla. Bloque 12–27 min.
:::

## Estabilidad responde cómo cambia

La estabilidad evalúa variaciones de eficiencia y selectividad con temperatura, edad, contaminación, matriz y condiciones operativas; exige seguimiento temporal además de una comprobación puntual.

::: notes
Fuente: [handout NO/NOx, §3](../../handout/handout_no_nox.md). Bloque 12–27 min.
:::

## Los criterios dependen del contexto

BS EN 14211 distingue capacidad mínima, aprobación y corrección en un intervalo intermedio, mientras métodos históricos pueden usar criterios diferentes; la edición, la cláusula y la aplicabilidad local deben verificarse antes de adoptar un umbral.

::: notes
Fuente: [Página M6-02](../../paginas/M6_02_3_2_modelo_convertidor_y_covarianza_0_12_a_0_27_acumulado_0_27_15_min.md). Bloque 12–27 min.
:::

## Sección 3.3 — Fuentes específicas {.separador}

Organizaremos las fuentes por el lugar físico y documental donde actúan.

::: notes
Fuente: [Página M6-03](../../paginas/M6_03_3_3_fuentes_especificas_0_27_a_0_45_acumulado_0_45_18_min.md). Separador; bloque 27–45 min.
:::

## Detector y canales

Repetibilidad, resolución, sincronización, tiempo de respuesta, falta de ajuste, diferencias entre rutas y reproducibilidad pueden afectar los canales; antes de crear filas nuevas debe comprobarse qué efectos ya cubren calibración o reproducibilidad.

::: notes
Fuente: [Página M6-03](../../paginas/M6_03_3_3_fuentes_especificas_0_27_a_0_45_acumulado_0_45_18_min.md). Bloque 27–45 min.
:::

## Convertidor

El presupuesto debe considerar eficiencia y su incertidumbre, dependencia con concentración y temperatura, selectividad, envejecimiento, contaminación y posible corrección automática, sin convertir cada palabra en una fila independiente.

::: notes
Fuente: [Página M6-03](../../paginas/M6_03_3_3_fuentes_especificas_0_27_a_0_45_acumulado_0_45_18_min.md). Bloque 27–45 min.
:::

## GPT y calibración

La titulación en fase gaseosa (GPT) requiere patrón de NO e impurezas, caudales coherentes, presión, temperatura, fuente de O₃, aire cero, residencia y regresión; la trazabilidad pertenece a toda esta cadena.

::: notes
Fuentes: [Página M6-03](../../paginas/M6_03_3_3_fuentes_especificas_0_27_a_0_45_acumulado_0_45_18_min.md) y [handout NO/NOx, §4](../../handout/handout_no_nox.md). Bloque 27–45 min.
:::

## La pendiente GPT es condicional

El modelo $NO_{2,ind}=b+\eta NO_{2,GPT}+\varepsilon$ permite interpretar la pendiente como eficiencia únicamente bajo los supuestos, el intervalo y las condiciones del montaje evaluado.

::: notes
Fuente: [handout NO/NOx, §4](../../handout/handout_no_nox.md). Bloque 27–45 min.
:::

## Interferencias y matriz

Especies NOy convertibles, apagamiento de señal por H₂O o CO₂, condensación, memoria y diferencias de matriz exigen evidencia representativa; los ensayos de tipo no sustituyen la revisión de las condiciones reales.

::: notes
Fuente: [Página M6-03](../../paginas/M6_03_3_3_fuentes_especificas_0_27_a_0_45_acumulado_0_45_18_min.md). Bloque 27–45 min.
:::

## Muestreo reactivo

Antes de la cámara pueden ocurrir pérdidas de NO₂ en línea o filtro, formación de NO₂ por NO+O₃, condensación, memoria y respuesta lenta; material, depósitos y caída de presión también alteran el sistema.

::: notes
Fuentes: [Página M6-03](../../paginas/M6_03_3_3_fuentes_especificas_0_27_a_0_45_acumulado_0_45_18_min.md) y [handout NO/NOx, §5](../../handout/handout_no_nox.md). Bloque 27–45 min.
:::

## La residencia incluye todo el trayecto

El tiempo total es $t_{total}=t_{externo}+t_{interno}$ y, para la sección externa, $t_{externo}=V/q$ con volumen y caudal en unidades coherentes; ignorar el volumen interno sesga el diagnóstico.

::: notes
Fuente: [handout NO/NOx, §5](../../handout/handout_no_nox.md). Bloque 27–45 min.
:::

## Ambiente y operación

Presión, temperatura, tensión eléctrica, caudales, vacío, bomba, deriva y disponibilidad pueden cambiar la respuesta; su incorporación depende del modelo, de la evidencia y de lo ya contenido en otras cifras.

::: notes
Fuente: [Página M6-03](../../paginas/M6_03_3_3_fuentes_especificas_0_27_a_0_45_acumulado_0_45_18_min.md). Bloque 27–45 min.
:::

## Reconocida no significa incluida

BS EN 14211 reconoce pérdidas y formación de NO₂ en el muestreo, pero su ejemplo informativo no cuantifica toda fuente física; cada sitio debe evaluar qué falta y evitar suponer cobertura documental inexistente.

::: notes
Fuente: [Página M6-03](../../paginas/M6_03_3_3_fuentes_especificas_0_27_a_0_45_acumulado_0_45_18_min.md). Bloque 27–45 min.
:::

## La literatura orienta el control

Doval Miñarro et al. muestra que la formación de NO₂ depende de NO, O₃, temperatura y residencia; el mecanismo ayuda a diseñar ensayos y controles, pero sus magnitudes no se transfieren automáticamente como umbral universal.

::: notes
Fuente: [Página M6-03](../../paginas/M6_03_3_3_fuentes_especificas_0_27_a_0_45_acumulado_0_45_18_min.md). Bloque 27–45 min.
:::

## Sección 3.4 — Lectura crítica de fichas {.separador}

Como en M4 con el 49i, cada especificación NOx debe pasar por base, periodo y condiciones antes de ser fila.

::: notes
Fuente: [Página M6-04](../../paginas/M6_04_3_4_lectura_critica_fichas_nox_0_45_a_0_55_acumulado_0_55_10_min.md). Separador; bloque 45–55 min; homólogo a M4_02/M4_04.
:::

## Del dato documental a la fila

Cada fila responde: ¿qué efecto físico?, ¿qué cifra y unidad?, ¿es RMS, límite o expandida?, ¿qué PDF?, ¿está ya en otra fila?, ¿qué alcance temporal y de escala tiene?

::: notes
Fuente: [Página M6-04](../../paginas/M6_04_3_4_lectura_critica_fichas_nox_0_45_a_0_55_acumulado_0_55_10_min.md) y [handout §§3.1–3.3](../../handout/handout_teorico_gum_o3.md). Como en M4_02 0:06-0:16; bloque 45–55 min.
:::

## Tres fichas, una escala

Con FS 200 nmol/mol y nivel 100: APNA reproducibilidad y linealidad ±1.0%FS →2.0 nmol/mol; 42i y T200 linealidad 1%FS →2.0. Límite rectangular: $u=2.0/\sqrt3=1.155$. APNA no especifica ruido.

::: notes
Fuentes: [Página M6-04](../../paginas/M6_04_3_4_lectura_critica_fichas_nox_0_45_a_0_55_acumulado_0_55_10_min.md), APNA-370 Operation Manual (GZ9100497232L), p. física 104, 42i Table1-1 y T200 SAL000046J. Bloque 45–55 min.
:::

## RMS no es límite

APNA sensibilidad mínima: 0.5 nmol/mol (2σ) hasta FS=0.2 ppm, o 0.5%FS (2σ) por encima; con FS=200 ppb, $u=0.25$ si se interpreta como 2σ. No incorporarla como $u$ adicional sin definir modelo y solapamiento. 42i ruido 0.20 RMS con 60 s →$u=0.20$; T200 <0.1 RMS →0.10.

::: notes
Fuentes: [Página M6-04](../../paginas/M6_04_3_4_lectura_critica_fichas_nox_0_45_a_0_55_acumulado_0_55_10_min.md) y APNA-370 Operation Manual (GZ9100497232L), p. física 104. RMS vs sensibilidad mínima; bloque 45–55 min.
:::

## Periodo y base no se cambian

APNA deriva cero y span: ±1.0%FS/día y ±2.0%FS/semana (cambio térmico ≤5°C); a FS 200, semanal ±4.0 nmol/mol. Ambas derivas diarias son límites ±2.0. T200 span <0.5%FS/día →1.0 nmol/mol →0.577.

::: notes
Fuentes: [Página M6-04](../../paginas/M6_04_3_4_lectura_critica_fichas_nox_0_45_a_0_55_acumulado_0_55_10_min.md), APNA-370 Operation Manual (GZ9100497232L), p. física 104. Bloque 45–55 min.
:::

## Certificado no viene de la Table

El certificado $U=1.8$, $k=2$ →$u=0.90$ es SUPUESTO común para aislar analizador; no está en ninguna Table y debe venir del certificado real vigente con trazabilidad.

::: notes
Fuente: [Página M6-04](../../paginas/M6_04_3_4_lectura_critica_fichas_nox_0_45_a_0_55_acumulado_0_55_10_min.md). Como M4 presión 0.36/resolución 0.05/certificado SUPUESTO; bloque 45–55 min.
:::

## Sección 3.5 — Ejemplo EN 14211 {.separador}

Reconstruiremos el presupuesto publicado y separaremos el valor publicado de nuestra suma de filas.

::: notes
Fuente: [Página M6-05](../../paginas/M6_05_3_5_presupuesto_informativo_en_14211_0_55_a_1_07_acumulado_1_07_12_min.md). Separador; bloque 55–67 min.
:::

## El Anexo F es informativo

Laboratorio E.3: $2u_{r,z}^2+2u_{r,lh}^2$ y $u_{EC}^2$. Tras laboratorio/campo, E.5 selecciona $u_{r,C}=\max(\sqrt2u_{r,lh},u_{r,f})$; no suma ambos candidatos. F.2 usa condiciones reales, añade gas cero y conserva $2u_{r,z}^2$. F.4 evalúa 104 nmol/mol, no el equipo propio; gas/patrón es entrada del analizador, no presupuesto propio.

::: notes
Fuentes: [Página M6-05](../../paginas/M6_05_3_5_presupuesto_informativo_en_14211_0_55_a_1_07_acumulado_1_07_12_min.md) y `BS EN 14211_2012.pdf`, E.3, pp. físicas 66–68 (ecuación en p. 68); E.5/E.29, pp. 77–79; F.1–F.2, p. 83; F.4, p. 90. F/G son informativos. La plantilla aplica los factores de F.1 a las u impresas, pero no reproduce el total publicado ni es presupuesto del analizador propio. Evidencia a estimar: handout NOx, «Qué estimar en un analizador NOₓ». Bloque 55–67 min.
:::

## Anexo F — Repetibilidad y selección

Una sola fila de cero usa u=0.09 nmol/mol y el factor EN $2u_{r,z}^2=0.0162$ (nmol/mol)². Al nivel, la repetibilidad queda excluida al seleccionar campo (3.22 nmol/mol). F.4 imprime 0.00 para cero: no es el redondeo de esos valores.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5; BS EN 14211:2012, F.2 p. física 83 y F.4 p. 90. Bloque temporal: 55–67 min.
:::

## Anexo F — Falta de ajuste

Annex A obtiene residuos de medias replicadas; E.11 usa $u_{l,lh}=(r_{max}/100)l_h/\sqrt3$. En F.4, $r_{max}=1.5\%$ y $l_h=104$ nmol/mol dan 0.90 nmol/mol. No sumar regresión/predicción para el mismo efecto ya cubierto.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5; BS EN 14211:2012, Annex A, pp. físicas 55–56, y E.3.2, E.11, p. física 70 (no p. 69). Al menos seis niveles incluido cero y cinco repeticiones por nivel; residuo relativo solo para nivel no nulo. Bloque temporal: 55–67 min.
:::

## Anexo F — Presión de muestra

En el ejemplo informativo del Anexo F, presión de muestra tiene incertidumbre estándar de 0.06 nmol/mol. Representa el efecto de la presión de la muestra.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5. Bloque temporal: 55–67 min.
:::

## Anexo F — Temperatura de muestra

En el ejemplo informativo del Anexo F, temperatura de muestra tiene incertidumbre estándar de 0.26 nmol/mol. Representa el efecto de la temperatura de la muestra.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5. Bloque temporal: 55–67 min.
:::

## Anexo F — Temperatura del entorno

En el ejemplo informativo del Anexo F, temperatura del entorno tiene incertidumbre estándar de 0.44 nmol/mol. Representa el efecto de la temperatura del entorno.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5. Bloque temporal: 55–67 min.
:::

## Anexo F — Tensión eléctrica

En el ejemplo informativo del Anexo F, tensión eléctrica tiene incertidumbre estándar de 0.02 nmol/mol. Representa el efecto de la tensión de alimentación.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5. Bloque temporal: 55–67 min.
:::

## Anexo F — Vapor de agua

En el ejemplo informativo del Anexo F, vapor de agua tiene incertidumbre estándar de 0.249 nmol/mol. Representa el efecto del agua en la matriz.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5. Bloque temporal: 55–67 min.
:::

## Anexo F — Otros interferentes

En el ejemplo informativo del Anexo F, otros interferentes tiene incertidumbre estándar de 0.35 nmol/mol. Representa el grupo de interferentes seleccionado por signo.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5. Bloque temporal: 55–67 min.
:::

## Anexo F — Promediación

En el ejemplo informativo del Anexo F, promediación tiene incertidumbre estándar de 2.70 nmol/mol. Representa el efecto de promediación incluido en el ejemplo.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5. Bloque temporal: 55–67 min.
:::

## Anexo F — Reproducibilidad de campo

En el ejemplo informativo del Anexo F, reproducibilidad de campo tiene incertidumbre estándar de 3.22 nmol/mol. Representa la reproducibilidad de campo bajo las condiciones documentadas.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5. Bloque temporal: 55–67 min.
:::

## Anexo F — Deriva de cero

En el ejemplo informativo del Anexo F, deriva de cero tiene incertidumbre estándar de 0.58 nmol/mol. Representa el cambio de cero cubierto por el ejemplo.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5. Bloque temporal: 55–67 min.
:::

## Anexo F — Deriva de span

En el ejemplo informativo del Anexo F, deriva de span tiene incertidumbre estándar de 1.44 nmol/mol. Representa el cambio de respuesta en un nivel distinto de cero.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5. Bloque temporal: 55–67 min.
:::

## Anexo F — Muestra frente a calibración

En el ejemplo informativo del Anexo F, muestra frente a calibración tiene incertidumbre estándar de 1.04 nmol/mol. Representa diferencias entre las condiciones de muestra y calibración.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5. Bloque temporal: 55–67 min.
:::

## Anexo F — Convertidor

F.15 adopta por defecto $u_{EC}=0.02l_h=2.08$ nmol/mol. No confundirlo con $u(\eta_c)$ ni con la expresión de laboratorio E.28, $u_{EC}=(1-E_c/100)l_h$; $E_c$ está en %. No sumar ambos para el mismo efecto.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5; BS EN 14211:2012, E.28, p. física 75, y F.15, p. 90. Bloque temporal: 55–67 min.
:::

## Anexo F — Gas de calibración

En F.4, $u_{cg}=2.08$ nmol/mol es la entrada del gas de calibración al resultado del analizador. No es presupuesto propio del patrón. $u_{gp}$ corresponde a presión de muestra, no al gas de referencia.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5. Bloque temporal: 55–67 min.
:::

## Anexo F — Gas cero

En F.4, $u_{zg}=0.60$ nmol/mol es la contribución del gas usado para establecer el cero. Es una entrada adicional de campo, distinta de $u_{cg}$ (gas de calibración).

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5. Bloque temporal: 55–67 min.
:::

## Los interferentes se agrupan por signo

Para interferentes distintos de H₂O, se suman por separado respuestas positivas y negativas y se conserva el grupo de mayor magnitud; en F.4, 0.35 nmol/mol queda dominado por CO₂, no NH₃. H₂O se trata aparte (EN 14211:2012, F.4, PDF p. física 90).

::: notes
Fuente: [Página M6-05](../../paginas/M6_05_3_5_presupuesto_informativo_en_14211_0_55_a_1_07_acumulado_1_07_12_min.md). Bloque 55–67 min.
:::

## El total publicado debe conservarse

F.4 publica $\sum u_i^2=30.4\ (\mathrm{nmol/mol})^2$, $u_c=5.5\ \mathrm{nmol/mol}$ y 10.6 %; con $k=2$, $U=11.0\ \mathrm{nmol/mol}$ y $W\approx10.6\%$.

::: notes
Fuente: [Página M6-05](../../paginas/M6_05_3_5_presupuesto_informativo_en_14211_0_55_a_1_07_acumulado_1_07_12_min.md), BS EN 14211:2012, F.4, p. física 90. Bloque 55–67 min.
:::

## La reconstrucción no coincide

Las filas mostradas son las u de F.4 redondeadas; su suma no reproduce exactamente el total publicado, por lo que se adopta el valor de la norma.

::: notes
Fuente: [Página M6-05](../../paginas/M6_05_3_5_presupuesto_informativo_en_14211_0_55_a_1_07_acumulado_1_07_12_min.md), BS EN 14211:2012, F.4, p. física 90. Bloque 55–67 min.
:::

## Horario y anual: no todo se reduce

F.4 es horario (104 nmol/mol); G.4, anual (21 nmol/mol, 7884 horas válidas). Promediación, patrón y convertidor pasan de u=2.70/2.08/2.08 a 0.55/0.42/0.42 nmol/mol al cambiar nivel e hipótesis. Cuatro calibraciones; gas cero permanece 0.60 y H₂O sube a 0.50. No se divide todo por √7884.

::: notes
Fuentes: [Página M6-05](../../paginas/M6_05_3_5_presupuesto_informativo_en_14211_0_55_a_1_07_acumulado_1_07_12_min.md); `BS EN 14211_2012.pdf`, F.4, p. física 90; G.1–G.3, pp. físicas 91–93; G.3, pp. físicas 98–100; G.4, p. 100. Todas las u en nmol/mol. Repetibilidad/reproducibilidad no representan sesgos compartidos; deriva usa registros entre calibraciones (G.22–G.23). En F dominan reproducibilidad, promediación, convertidor y gas. Bloque 55–67 min; sustituye la enumeración porcentual.
:::

## El objetivo de desempeño no es cada promedio real

G.1 demuestra aptitud bajo los supuestos del ejemplo, no la incertidumbre automática de cada promedio anual real: se necesitan registros propios de horas válidas, dependencias, condiciones y calibración. No copiar el presupuesto ni convertir el objetivo europeo de 15 % en requisito colombiano.

::: notes
Fuentes: [Página M6-05](../../paginas/M6_05_3_5_presupuesto_informativo_en_14211_0_55_a_1_07_acumulado_1_07_12_min.md) y [SOL M6, §5](../../modulos/soluciones/SOL_M6.md); `BS EN 14211_2012.pdf`, G.1, p. física 91. Bloque 55–67 min.
:::

## Ejercicio — Diagnóstico integrado {.separador}

En parejas, una persona consulta salidas precalculadas y otra audita unidades, fuentes, correcciones y decisiones; intercambian roles tras la Parte A. Se comprueba una conversión y se interpretan GPT, línea, covarianza y Tipo B; los recálculos completos quedan para consulta.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4. Ejercicio; bloque 67–82 min.
:::

## Ejercicio — Producto esperado

Anoten sobre las salidas existentes la interpretación GPT, decisión de línea, efecto de covarianza, fuentes dominantes y auditoría Tipo B. Cierren oralmente separando cálculo, supuestos y criterio; tablas completas, diagrama desarrollado y conclusión escrita quedan como consulta.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4. Ejercicio; bloque 67–82 min.
:::

## Ejercicio — Archivos de trabajo

Abra el [dataset GPT histórico](../../datasets/dataset_nox_gpt_convertidor.csv) y el [dataset de línea](../../datasets/dataset_nox_linea_muestreo.csv). Sus números sirven para reproducir el solucionario; las advertencias siguientes delimitan su interpretación física.

::: notes
Fuente: [Módulo M6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4. Bloque temporal: 67–82 min.
:::

## Ejercicio — Parte A: preparar los datos

En la salida histórica ya resuelta, verifiquen la exclusión de ceros y las unidades de caudal; comprueben $NO_{2,indicado}=NO_x-NO$ en una fila antes de interpretar el ajuste por ciclo.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4, Parte A. Revisión guiada; bloque 67–71 min (4 min en total).
:::

## Ejercicio — Parte A: ajustar por ciclo

Consulten el ajuste histórico por ciclo $NO_{2,indicado}=b+\eta NO_{2,GPT}$ en SOL_M6, §2; interpreten la pendiente solo bajo el modelo sintético y separen eficiencia, incertidumbre y criterio de aceptación, conservando la advertencia D4.

::: notes
Fuentes: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4, Parte A, y [dataset GPT](../../datasets/dataset_nox_gpt_convertidor.csv). Revisión guiada; bloque 67–71 min (4 min en total).
:::

## Ejercicio — Advertencia del diseño GPT

El dataset original dejaba apenas 10 nmol/mol de NO residual en el nivel alto; para interpretar eficiencia usen el protocolo rediseñado con NO base 450 nmol/mol y niveles 0–160, que conserva al menos 290 nmol/mol, 64.4 % del inicial.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4, defecto D4, y [práctica E04](../../practica/E04_gpt_eficiencia_convertidor.md). Dato particular del ejercicio.
:::

## Ejercicio — Referencia GPT corregida

Para interpretar eficiencia, el módulo remite a [E04](../../practica/E04_gpt_eficiencia_convertidor.md): NO inicial 450 nmol/mol, cinco niveles y lecturas corregidas por impureza. Contraste este diseño con el histórico; la práctica instrumental sigue siendo una actividad aparte.

::: notes
Fuente: [Módulo M6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4, y [E04, ejemplo rediseñado](../../practica/E04_gpt_eficiencia_convertidor.md). Bloque temporal: 67–71 min; detalle numérico para consulta.
:::

## Ejercicio — Impureza en la referencia corregida

En el ejemplo E04, la impureza diluida de NO₂ es 4.50 nmol/mol. La respuesta para ajustar es $R_i=X_{i,raw}-4.50-N_i$; los valores R de las siguientes diapositivas ya están corregidos y no requieren otra resta.

::: notes
Fuente: [E04, ejemplo rediseñado](../../practica/E04_gpt_eficiencia_convertidor.md). Bloque temporal: 67–71 min; detalle numérico para consulta.
:::

## Ejercicio — Referencia corregida: nivel 0

En la tabla E04, el nivel GPT es 0 nmol/mol, la lectura NO es 449.9 nmol/mol y la lectura NOₓ cruda es 455.15 nmol/mol. Tras corregir la impureza, la respuesta diferencial R es 0.75 nmol/mol.

::: notes
Fuente: [E04, ejemplo rediseñado](../../practica/E04_gpt_eficiencia_convertidor.md). Bloque temporal: 67–71 min; detalle numérico para consulta.
:::

## Ejercicio — Referencia corregida: nivel 40

En la tabla E04, el nivel GPT es 40 nmol/mol, la lectura NO es 409.8 nmol/mol y la lectura NOₓ cruda es 453.32 nmol/mol. Tras corregir la impureza, la respuesta diferencial R es 39.02 nmol/mol.

::: notes
Fuente: [E04, ejemplo rediseñado](../../practica/E04_gpt_eficiencia_convertidor.md). Bloque temporal: 67–71 min; detalle numérico para consulta.
:::

## Ejercicio — Referencia corregida: nivel 80

En la tabla E04, el nivel GPT es 80 nmol/mol, la lectura NO es 369.9 nmol/mol y la lectura NOₓ cruda es 452.05 nmol/mol. Tras corregir la impureza, la respuesta diferencial R es 77.65 nmol/mol.

::: notes
Fuente: [E04, ejemplo rediseñado](../../practica/E04_gpt_eficiencia_convertidor.md). Bloque temporal: 67–71 min; detalle numérico para consulta.
:::

## Ejercicio — Referencia corregida: nivel 120

En la tabla E04, el nivel GPT es 120 nmol/mol, la lectura NO es 329.8 nmol/mol y la lectura NOₓ cruda es 450.92 nmol/mol. Tras corregir la impureza, la respuesta diferencial R es 116.62 nmol/mol.

::: notes
Fuente: [E04, ejemplo rediseñado](../../practica/E04_gpt_eficiencia_convertidor.md). Bloque temporal: 67–71 min; detalle numérico para consulta.
:::

## Ejercicio — Referencia corregida: nivel 160

En la tabla E04, el nivel GPT es 160 nmol/mol, la lectura NO es 289.9 nmol/mol y la lectura NOₓ cruda es 450.35 nmol/mol. Tras corregir la impureza, la respuesta diferencial R es 155.95 nmol/mol.

::: notes
Fuente: [E04, ejemplo rediseñado](../../practica/E04_gpt_eficiencia_convertidor.md). Bloque temporal: 67–71 min; detalle numérico para consulta.
:::

## Ejercicio — Comparar los diseños GPT

En E04 se ajustan los cinco niveles, incluido el cero corregido; en el dataset histórico se excluyen ceros para reproducir SOL_M6. Estas selecciones pertenecen a diseños distintos y no deben intercambiarse.

::: notes
Fuente: [Módulo M6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4; [SOL_M6](../../modulos/soluciones/SOL_M6.md), §2; [E04, ejemplo rediseñado](../../practica/E04_gpt_eficiencia_convertidor.md). Bloque temporal: 67–71 min; detalle numérico para consulta.
:::

## Ejercicio — Parte B: diagnosticar la línea

Comparen las configuraciones por residencia total, temperatura y cambio relativo porcentual; elijan entre aceptar y vigilar, reducir residencia y repetir, o invalidar hasta corregir, usando 2 % solo como criterio didáctico.

::: notes
Fuentes: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4, Parte B, y [dataset de línea](../../datasets/dataset_nox_linea_muestreo.csv). Revisión guiada; bloque 71–73 min (2 min).
:::

## Ejercicio — Límite del dataset de línea

Los 0.18–0.62 nmol/mol del dataset original subestiman la cinética NO+O₃ entre 70 y 100 veces; el cálculo corregido produce 18.45–45.13 nmol/mol, así que el dataset solo practica la decisión y no predice el laboratorio.

::: notes
Fuentes: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4, defecto D6, y [práctica E07](../../practica/E07_formacion_no2_linea.md). Dato particular del ejercicio.
:::

## Ejercicio — Datos de línea A corta

En el dataset didáctico, la configuración A corta tiene residencia total 3.01 s, temperatura 22 °C y cambio relativo 0.90 %. Compare con el criterio del ejercicio de 2 %; estos porcentajes no predicen la formación real de NO₂.

::: notes
Fuente: [Módulo M6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4, y [dataset de línea](../../datasets/dataset_nox_linea_muestreo.csv). Bloque temporal: 71–73 min.
:::

## Ejercicio — Datos de línea B larga

En el dataset didáctico, la configuración B larga tiene residencia total 9.34 s, temperatura 28 °C y cambio relativo 2.15 %. Compare con el criterio del ejercicio de 2 %; estos porcentajes no predicen la formación real de NO₂.

::: notes
Fuente: [Módulo M6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4, y [dataset de línea](../../datasets/dataset_nox_linea_muestreo.csv). Bloque temporal: 71–73 min.
:::

## Ejercicio — Datos de línea C larga caliente

En el dataset didáctico, la configuración C larga caliente tiene residencia total 10.56 s, temperatura 35 °C y cambio relativo 3.10 %. Compare con el criterio del ejercicio de 2 %; estos porcentajes no predicen la formación real de NO₂.

::: notes
Fuente: [Módulo M6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4, y [dataset de línea](../../datasets/dataset_nox_linea_muestreo.csv). Bloque temporal: 71–73 min.
:::

## Ejercicio — Parte C: datos

Usen NOₓ=205 nmol/mol, NO=200 nmol/mol, $\eta=0.97$, $u(NO_x)=1.2$ nmol/mol, $u(NO)=1.0$ nmol/mol y $u(\eta)=0.01$; contrasten las salidas precalculadas con correlación $\rho=0$ y $\rho=0.70$ (SOL_M6, §4).

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4, Parte C. Todos son datos particulares del ejercicio; bloque 73–76 min (3 min).
:::

## Ejercicio — Parte C: explicación

Además del cálculo, expliquen por qué una diferencia de 5 nmol/mol puede tener incertidumbre relativa grande y cómo cambia el resultado al incorporar una correlación positiva sustentada entre canales.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4, Parte C. Ejercicio; bloque 73–76 min (3 min).
:::

## Ejercicio — Parte D: Presupuesto Tipo B comparativo {.separador}

En parejas, comprueben una conversión y auditen las salidas precalculadas de tres analizadores (FS 200 nmol/mol, y=100 nmol/mol), usando `SOL_M6_TipoB_NOx.md` y las plantillas existentes; no rehagan tres presupuestos completos.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4 Parte D y [SOL_M6_TipoB_NOx.md](../../modulos/soluciones/SOL_M6_TipoB_NOx.md) §§1-5. Bloque 76–82 min; 6 min.
:::

## Ejercicio — Parte D: fichas reales

HORIBA APNA-370: reproducibilidad y linealidad ±1.0%FS=2.0 nmol/mol; derivas cero/span ±1.0%FS/día=2.0. Thermo 42i: ruido 0.20 RMS, deriva <0.40/24h, span 1%FS=2.0. Teledyne T200: ruido <0.1 RMS, deriva <0.5, span <0.5%FS=1.0. Certificado U=1.8 k=2 SUPUESTO común.

::: notes
Fuentes: [APNA-370](../../paginas/M6_04_3_4_lectura_critica_fichas_nox_0_45_a_0_55_acumulado_0_55_10_min.md), manual GZ9100497232L, p. física 104; [Thermo 42i](../../modulos/soluciones/SOL_M6_TipoB_NOx.md) Table1-1; [T200](../../modulos/soluciones/SOL_M6_TipoB_NOx.md) `SAL000046J` + Manual Table2-1. FS 200 nmol/mol, c=1, gl=Inf, independiente. Bloque 76–82 min.
:::

## Ejercicio — Parte D: conversión

Comprueben una conversión: RMS →u/1, límite ±a rect →a/√3 o certificado →U/k. En las salidas existentes, revisen $u_c=\sqrt{\sum u_i^2}$, $p_i=100u_i^2/u_c^2$, $U=2u_c$ y $W=100U/100$; interpreten ranking y cobertura.

::: notes
Fuente: [SOL_M6_TipoB_NOx.md](../../modulos/soluciones/SOL_M6_TipoB_NOx.md) §§1-2, espejo M4. Método idéntico a M4; cambia origen de datos. Bloque 76–82 min.
:::

## Ejercicio — Parte D: resultados esperados

APNA-370: $u_c=2.479$, $U=4.957$, $W=4.96\%$. Thermo 42i: $u_c=1.89$, $U=3.78$, $W=3.8\%$. Teledyne T200: $u_c=1.60$, $U=3.21$, $W=3.2\%$. Verificado `plantilla_presupuesto.R` casos 5-7 y `plantilla_presupuesto_nox.R`.

::: notes
Fuente: [SOL_M6_TipoB_NOx.md](../../modulos/soluciones/SOL_M6_TipoB_NOx.md) §5 y plantillas. T200 menor por span 0.5%FS vs 1%FS. Bloque 76–82 min.
:::

## Ejercicio — Parte D: auditoría

Auditar base FS, periodo diario/semanal y cambio térmico ≤5°C del APNA; distinguir ruido de reproducibilidad y sensibilidad mínima (2σ); certificado es SUPUESTO, no de Table. No sumar fichas ni usar APOA-370 para NOx.

::: notes
Fuente: [SOL_M6_TipoB_NOx.md](../../modulos/soluciones/SOL_M6_TipoB_NOx.md) §5 y [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md) §4. Bloque 76–82 min.
:::

## Solucionario — Diagnóstico y cálculos {.separador}

Revisaremos el diagnóstico histórico, su contraste con el diseño GPT corregido, las respuestas de línea y covarianza y el nuevo comparativo Tipo B con fichas reales.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md) y [Módulo M6](../../modulos/M6_no_nox_quimioluminiscencia.md). Bloque temporal: revisión del ejercicio; consulta posterior.
:::

## Solucionario — GPT histórico: ciclo 1

Al reproducir el dataset histórico, el ciclo 1 da intercepto 0.442 nmol/mol y pendiente 0.9707. Este ajuste describe los datos sintéticos originales y no valida las condiciones del montaje para interpretar eficiencia real.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §2. Bloque temporal: revisión del ejercicio; consulta posterior.
:::

## Solucionario — GPT histórico: ciclo 2

Al reproducir el dataset histórico, el ciclo 2 da intercepto 0.145 nmol/mol y pendiente 0.9720. Este ajuste describe los datos sintéticos originales y no valida las condiciones del montaje para interpretar eficiencia real.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §2. Bloque temporal: revisión del ejercicio; consulta posterior.
:::

## Solucionario — GPT histórico: ciclo 3

Al reproducir el dataset histórico, el ciclo 3 da intercepto 0.072 nmol/mol y pendiente 0.9719. Este ajuste describe los datos sintéticos originales y no valida las condiciones del montaje para interpretar eficiencia real.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §2. Bloque temporal: revisión del ejercicio; consulta posterior.
:::

## Solucionario — Interpretación GPT

Las diferencias respecto de los parámetros generadores proceden del ruido sintético y de solo cuatro niveles por ciclo; la deriva programada de $\eta$, −0.0015 por ciclo, no es observable frente a la dispersión y no sustenta una tendencia.

::: notes
Fuente: [SOL M6, §2](../../modulos/soluciones/SOL_M6.md). Solucionario.
:::

## Solucionario — Chequeos GPT

$NO_{2,indicado}=NO_x-NO$ debe cumplirse salvo redondeo; el diagnóstico histórico excluye el nivel cero; el caudal de NO debe pasar de mL/min a L/min; y la incertidumbre de eficiencia requiere regresión, repetición y trazabilidad.

::: notes
Fuente: [SOL M6, §2](../../modulos/soluciones/SOL_M6.md). Solucionario.
:::

## Solucionario — GPT corregido: ajuste

Con los cinco pares de E04, el ajuste da pendiente $\hat\eta=0.970$ e intercepto $\hat b=0.398\ \mathrm{nmol/mol}\approx0.40\ \mathrm{nmol/mol}$. El intercepto exacto de los datos mostrados difiere por redondeo del 0.40 citado en el protocolo.

::: notes
Fuente: [E04, ejemplo rediseñado](../../practica/E04_gpt_eficiencia_convertidor.md). Bloque temporal: consulta posterior.
:::

## Solucionario — GPT corregido: incertidumbre

En E04, el error estándar de la pendiente es aproximadamente 0.0030. Con la contribución de asignación GPT de 0.0040, $u(\eta)\approx\sqrt{0.0030^2+0.0040^2}=0.0050$ y $U(\eta)\approx0.010$ para $k=2$; el resultado no determina por sí solo aceptación.

::: notes
Fuente: [E04, ejemplo rediseñado](../../practica/E04_gpt_eficiencia_convertidor.md). Bloque temporal: consulta posterior.
:::

## Solucionario — GPT corregido: alcance

El diseño corregido deja 290 nmol/mol de NO residual en el nivel máximo y permite interpretar el ejemplo con exceso suficiente de NO. La pendiente 0.970 no demuestra selectividad ni sustituye la aplicación del criterio de aceptación documentado.

::: notes
Fuente: [Módulo M6](../../modulos/M6_no_nox_quimioluminiscencia.md) y [E04, ejemplo rediseñado](../../practica/E04_gpt_eficiencia_convertidor.md). Bloque temporal: consulta posterior.
:::

## Solucionario — Línea A corta

La configuración A tiene residencia total 3.01 s y cambio 0.90 %; bajo el criterio didáctico de 2 %, la decisión esperada es aceptar y vigilar.

::: notes
Fuente: [SOL M6, §3](../../modulos/soluciones/SOL_M6.md). Solucionario; criterio particular del ejercicio.
:::

## Solucionario — Línea B larga

La configuración B tiene residencia total 9.34 s y cambio 2.15 %; supera el criterio didáctico y requiere reducir la residencia y repetir la evaluación.

::: notes
Fuente: [SOL M6, §3](../../modulos/soluciones/SOL_M6.md). Solucionario; criterio particular del ejercicio.
:::

## Solucionario — Línea C caliente

La configuración C tiene residencia total 10.56 s y cambio 3.10 %; la decisión esperada es invalidar hasta corregir y repetir, sin convertir el umbral del ejercicio en regla normativa.

::: notes
Fuente: [SOL M6, §3](../../modulos/soluciones/SOL_M6.md). Solucionario; criterio particular del ejercicio.
:::

## Solucionario — Controles de línea

Los controles pertinentes son reducir longitud o volumen, aumentar caudal dentro del diseño, medir residencia externa e interna, controlar temperatura, revisar filtro y depósitos, verificar caída de presión y repetir la prueba.

::: notes
Fuente: [SOL M6, §3](../../modulos/soluciones/SOL_M6.md). Solucionario.
:::

## Solucionario — Línea: límite de las decisiones

Aceptar A es la respuesta del dataset didáctico original. El cálculo corregido de E07 informa 18.45–45.13 nmol/mol de NO₂ formado; por ello aquella aceptación no se traslada al laboratorio, donde deben medirse y controlar las condiciones reales.

::: notes
Fuente: [Módulo M6](../../modulos/M6_no_nox_quimioluminiscencia.md), §4, y [E07, cálculo corregido](../../practica/E07_formacion_no2_linea.md). Bloque temporal: consulta posterior.
:::

## Solucionario — Estimación de NO₂

Para los datos de la Parte C, $y=(205-200)/0.97\approx5.1546\ \mathrm{nmol/mol}$; este es un resultado particular del ejercicio, no una propiedad general del método.

::: notes
Fuente: [SOL M6, §4](../../modulos/soluciones/SOL_M6.md). Solucionario.
:::

## Solucionario — Sensibilidades

Los coeficientes evaluados son $c_{NO_x}=1.03093$, $c_{NO}=-1.03093$ y $c_\eta=-5.3141$; las incertidumbres de canal se expresan en nmol/mol y $u(\eta)$ como fracción adimensional.

::: notes
Fuente: [SOL M6, §4](../../modulos/soluciones/SOL_M6.md). Solucionario.
:::

## Solucionario — Canales independientes

Con $\rho=0$, la varianza de canales es 2.5933 $(\mathrm{nmol/mol})^2$, la de eficiencia 0.00282, $u_c=1.611\ \mathrm{nmol/mol}$ y $U=3.222\ \mathrm{nmol/mol}$ para $k=2$.

::: notes
Fuente: [SOL M6, §4](../../modulos/soluciones/SOL_M6.md). Solucionario.
:::

## Solucionario — Covarianza positiva

Con $\rho=0.70$, $\operatorname{cov}=0.84\ (\mathrm{nmol/mol})^2$, la varianza de canales es 0.8077, $u_c=0.900\ \mathrm{nmol/mol}$ y $U=1.800\ \mathrm{nmol/mol}$ para $k=2$.

::: notes
Fuente: [SOL M6, §4](../../modulos/soluciones/SOL_M6.md). Solucionario.
:::

## Solucionario — Interpretación diferencial

La incertidumbre absoluta de los canales es grande frente a la diferencia de 5 nmol/mol; la correlación positiva justificada reduce la varianza porque los coeficientes tienen signos opuestos, pero nunca se debe escoger $\rho$ por conveniencia.

::: notes
Fuente: [SOL M6, §4](../../modulos/soluciones/SOL_M6.md). Solucionario.
:::

## Solucionario — Tipo B comparativo: APNA-370

APNA: reproducibilidad 1.155, derivas cero/span 1.155 cada una, linealidad 1.155 y certificado 0.90 → $u_c=2.479\ \mathrm{nmol/mol}$, $U=4.957$, $W=4.96\%$. Cada fila ±1%FS aporta 21.7 %; certificado 13.2 %.

::: notes
Fuentes: [SOL_M6_TipoB_NOx.md](../../modulos/soluciones/SOL_M6_TipoB_NOx.md) §5, `plantilla_presupuesto.R` Caso5, APNA-370 Operation Manual (GZ9100497232L), p. física 104. Certificado SUPUESTO.
:::

## Solucionario — Tipo B comparativo: Thermo 42i

42i: ruido 0.200, deriva cero 0.231, span 1.155, linealidad 1.155, certificado 0.90 → $u_c=1.89$, $U=3.78$, $W=3.8\%$. Dominan linealidad y span 37.3% c/u.

::: notes
Fuente: [SOL_M6_TipoB_NOx.md](../../modulos/soluciones/SOL_M6_TipoB_NOx.md) §5 y `plantilla_presupuesto.R` Caso6. Contraste de ruido RMS Thermo con reproducibilidad APNA.
:::

## Solucionario — Tipo B comparativo: Teledyne T200

T200: ruido 0.100, deriva cero 0.289, span 0.577, linealidad 1.155, certificado 0.90 → $u_c=1.60$, $U=3.21$, $W=3.2\%$. Menor por span 0.5%FS (1.0 nmol/mol) vs 1%FS.

::: notes
Fuente: [SOL_M6_TipoB_NOx.md](../../modulos/soluciones/SOL_M6_TipoB_NOx.md) §5 y `plantilla_presupuesto.R` Caso7 / `plantilla_presupuesto_nox.R`. T200 domina linealidad 51.9%.
:::

## Solucionario — Total publicado del Anexo F

F.4 publica $\sum u_i^2=30.4\ (\mathrm{nmol/mol})^2$, $u_c=5.5\ \mathrm{nmol/mol}$ y 10.6 % de incertidumbre expandida relativa. Con $k=2$, $U=11.0\ \mathrm{nmol/mol}$; el alcance es el del ejemplo.

::: notes
Fuente: BS EN 14211:2012, F.4, p. física 90; [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5.
:::

## Solucionario — Auditoría de la suma del Anexo F

Las filas mostradas son las u de F.4 redondeadas; su suma no reproduce exactamente el total publicado, por lo que se adopta el valor de la norma.

::: notes
Fuente: BS EN 14211:2012, F.4, p. física 90; [SOL_M6](../../modulos/soluciones/SOL_M6.md), §5.
:::

## Solucionario — Conclusión del caso

El NO₂ es una diferencia corregida; el ejemplo GPT corregido da eficiencia cercana a 97 % sin decidir aprobación; la línea corta cumple el criterio didáctico; las otras requieren acción; y la covarianza sustentada cambia materialmente la incertidumbre del valor bajo.

::: notes
Fuente: [SOL M6, §6](../../modulos/soluciones/SOL_M6.md). Solucionario; síntesis máxima de 150 palabras.
:::

## Solucionario — Respuesta completa

La respuesta completa conserva modelo y signos, identifica los límites del dataset GPT histórico y el rediseño, decide sobre la línea bajo el criterio didáctico, calcula ambas covarianzas, informa el total publicado del Anexo F y distingue equipos O₃ y NOx.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §7. Bloque temporal: consulta posterior.
:::

## Solucionario — Respuesta parcial

La respuesta es parcial si resuelve el cálculo principal pero omite trazabilidad, covarianza, selectividad o la condición didáctica del criterio.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §7. Bloque temporal: consulta posterior.
:::

## Solucionario — Respuesta incorrecta

La respuesta es incorrecta si considera NO₂ una lectura directa, duplica la corrección de eficiencia, usa uno menos eficiencia como incertidumbre, suma linealmente o atribuye al NOx especificaciones del APOA-370.

::: notes
Fuente: [SOL_M6](../../modulos/soluciones/SOL_M6.md), §7. Bloque temporal: consulta posterior.
:::

## Errores — Lectura y corrección {.separador}

Son errores llamar directa a la medición de NO₂, aplicar $\eta$ dos veces, tratar eficiencia y selectividad como sinónimos o atribuir especificaciones NOₓ a un analizador de O₃.

::: notes
Fuentes: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §5, y [SOL M6, §7](../../modulos/soluciones/SOL_M6.md). Bloque 82–86 min.
:::

## Errores — Evidencia y dependencia

También son errores asumir independencia, usar un límite como incertidumbre estándar, ignorar residencia interna, sumar fuentes ya cubiertas por certificado o reproducibilidad y usar covarianza con signo incorrecto.

::: notes
Fuentes: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §5, y [SOL M6, §7](../../modulos/soluciones/SOL_M6.md). Bloque 82–86 min.
:::

## Control documental del equipo

HORIBA APOA-370 mide O₃ por absorción UV y no aporta especificaciones NOₓ; existe un manual local del APNA-370 Ambient NOx Monitor, pero el operador debe verificar que corresponda al equipo realmente instalado.

::: notes
Fuentes: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §1, y [SOL M6, §8](../../modulos/soluciones/SOL_M6.md). Bloque 82–86 min.
:::

## Cierre — Seis preguntas {.separador}

Antes de aprobar, pregunte: ¿NO₂ fue calculado?, ¿eficiencia y selectividad se separaron?, ¿el software ya corrige?, ¿los canales comparten fuentes?, ¿la residencia incluye línea e instrumento?, ¿los criterios están separados de las incertidumbres?

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §6. Cierre; bloque 86–90 min.
:::

## El modelo debe seguir la arquitectura

La transferencia a cualquier sistema NOx comienza por definir el mensurando, representar rutas y correcciones reales, documentar evidencia y dependencias, y solo entonces llenar el presupuesto; el M7 aplicará esta secuencia en un caso integrador.

::: notes
Fuente: [Módulo 6](../../modulos/M6_no_nox_quimioluminiscencia.md), §6. Cierre; bloque 86–90 min.
:::
