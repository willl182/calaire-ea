---
title: "Solución M6 — NO/NO₂/NOₓ por quimioluminiscencia"
subtitle: "Modelo de medición, diagnóstico de línea y presupuesto de incertidumbre"
lang: es-CO
slide-level: 2
aspectratio: 169
---

## Propósito del solucionario

El solucionario interpreta NO₂ por quimioluminiscencia como resultado de canales NOₓ y NO, evalúa eficiencia y residencia, y compara una propagación diferencial con el presupuesto publicado del Anexo F.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §§1–6.
:::

## NO₂ no es una lectura directa

El canal NOₓ representa NO más la fracción de NO₂ convertida; el canal NO mide NO. Por ello, NO₂ se obtiene por diferencia, no identificando directamente una señal independiente.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §1.
:::

## Modelo mínimo de medición

\[
c_{NO_2}=c_{NO_x}-c_{NO}.
\]

La diferencia solo es válida si NOₓ y NO se expresan en las mismas unidades y corresponden a condiciones compatibles.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §1.
:::

## Corrección explícita por eficiencia

Si la arquitectura no incorpora la corrección en el software, el modelo es

\[
c_{NO_2}=\frac{c_{NO_x}-c_{NO}}{\eta_c}.
\]

Aplicar ambas correcciones produciría doble corrección.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §1.
:::

## Tres conceptos que no deben confundirse

- **Eficiencia:** fracción de NO₂ convertida.
- **Selectividad:** conversión de especies distintas de NO₂.
- **Estabilidad:** cambio por tiempo o ambiente.

Una eficiencia alta, por sí sola, no demuestra selectividad ni estabilidad.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §1.
:::

## Ensayo GPT sintético

Se ajusta la lectura de NO₂ frente al nivel de NO₂ del GPT, por separado para cada ciclo. Los resultados dependen del conjunto sintético, la semilla y los cuatro niveles disponibles por ciclo.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §2.
:::

## Rectas ajustadas por ciclo

Las pendientes rondan 97 %, pero describen este modelo sintético; no constituyen por sí solas aprobación del equipo.

| Ciclo | Intercepto (nmol/mol) | Pendiente |
|---|---:|---:|
| 1 | 0.442 | 0.9707 |
| 2 | 0.145 | 0.9720 |
| 3 | 0.072 | 0.9719 |

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §2.
:::

## No inferir deriva con tres pendientes

La deriva programada de $\eta$, −0.0015 por ciclo, no es observable frente a la dispersión de ajustes con cuatro niveles y ruido sintético. No debe afirmarse una tendencia a partir de estas tres pendientes.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §2.
:::

## Chequeos del conjunto

La lectura NO₂ debe coincidir con NOₓ menos NO, salvo redondeo. El cero no entra en la pendiente de los niveles GPT y el caudal de NO en mL/min se convierte a L/min antes de combinar diluciones.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §2.
:::

## La incertidumbre de eficiencia requiere evidencia

Evaluar $u(\eta)$ requiere regresión, repetición y trazabilidad del GPT. La diferencia $1-\eta$ no es la incertidumbre de eficiencia.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §2.
:::

## Diagnóstico de residencia

| Configuración | Residencia total (s) | Cambio (%) | Decisión esperada |
|---|---:|---:|---|
| A corta | 3.01 | 0.90 | aceptar y vigilar |
| B larga | 9.34 | 2.15 | reducir y repetir |
| C larga caliente | 10.56 | 3.10 | invalidar hasta corregir |

::: notes
El 2 % es criterio didáctico del ejercicio, no requisito de EN 14211 ni regla universal. Fuente: [SOL_M6](global/SOL_M6.md), §3.
:::

## Acciones para controlar la línea

Reducir longitud o volumen, aumentar el caudal dentro del diseño, medir residencia externa e interna y controlar temperatura. Revisar filtro, depósitos y caída de presión; después, repetir la prueba.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §3.
:::

## Caso diferencial

Datos: $\mathrm{NO_x}=205$ nmol/mol; $\mathrm{NO}=200$ nmol/mol; $\eta=0.97$; $u(\mathrm{NO_x})=1.2$ nmol/mol; $u(\mathrm{NO})=1.0$ nmol/mol y $u(\eta)=0.01$ (adimensional), independiente de los canales.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §4.
:::

## Resultado y sensibilidades

\[
y=\frac{205-200}{0.97}=5.1546\ \mathrm{nmol/mol}.
\]

\[
c_{NO_x}=1.03093,\qquad c_{NO}=-1.03093,\qquad c_\eta=-5.3141.
\]

Los signos opuestos de los canales importan al propagar su covarianza.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §4.
:::

## Propagación sin covarianza

Para $\rho=0$, los canales aportan varianza $2.5933$ y la eficiencia aporta $0.00282$, en $(\mathrm{nmol/mol})^2$.

\[
u_c=1.611\ \mathrm{nmol/mol},\qquad U(k=2)=3.222\ \mathrm{nmol/mol}.
\]

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §4.
:::

## Propagación con correlación positiva

Para $\rho=0.70$, $\mathrm{cov}=0.84\ (\mathrm{nmol/mol})^2$ y la varianza de canales es $0.8077\ (\mathrm{nmol/mol})^2$.

\[
u_c=0.900\ \mathrm{nmol/mol},\qquad U(k=2)=1.800\ \mathrm{nmol/mol}.
\]

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §4.
:::

## La correlación debe justificarse

La correlación positiva reduce la incertidumbre de una diferencia porque los coeficientes tienen signos opuestos. No se elige $\rho$ para favorecer el resultado: se estima con datos o se justifica por fuentes compartidas.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §4.
:::

## Dos presupuestos, no una suma

El caso diferencial y el presupuesto EN son formulaciones distintas. No se suman otra vez precisiones de canal ni de convertidor si esos efectos ya se propagaron en el modelo diferencial.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §4.
:::

## Anexo F: valor publicado

El Anexo F, informativo, presenta un presupuesto del **analizador**; el gas de calibración es una entrada, no un presupuesto propio del patrón.

::: notes
Cifras cotejadas con `BS EN 14211_2012.pdf`, F.4, p. física 90 (impresa 88). Fuente: [SOL_M6](global/SOL_M6.md), §5.
:::

## Resultado del Anexo F

\[
\sum u_i^2=30.4\ (\mathrm{nmol/mol})^2,\quad
u_c=5.5\ \mathrm{nmol/mol},\quad
U(k=2)=11.0\ \mathrm{nmol/mol},\quad W=10.6\%.
\]

Las filas publicadas están redondeadas; su suma no reproduce exactamente 30.4. Se adopta el total de la norma.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §5.
:::

## Laboratorio y campo usan modelos distintos

E.3 combina precisiones de cero y nivel, efectos sistemáticos y convertidor. E.5/E.29 reemplaza la precisión al nivel y añade derivas; F.1 usa influencias reales y añade $u_{zg}^2$. El gas de calibración es $u_{cg}$, no $u_{gp}$ (presión).

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §5.
:::

## Convertidor: contribución al resultado

E.28 usa $(1-E_c/100)l_h$; F.15 adopta por defecto $u_{EC}=0.02\,l_h=2.08$ nmol/mol. Es una contribución al resultado, no la incertidumbre adimensional $u(\eta_c)$.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §5.
:::

## Lectura horaria y anual

F.2 toma condiciones reales del sitio y selecciona la mayor entre la repetibilidad de NO en laboratorio por $\sqrt2$ y la reproducibilidad de NO₂ en campo. G.4 cambia de 104 a 21 nmol/mol, con 7884 horas válidas y cuatro calibraciones.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §5.
:::

## Promediar no reduce todo por igual

G.3 reduce solo componentes aleatorios. Promediación instrumental, patrón y convertidor se recalculan al nivel anual; el gas cero no disminuye, H₂O incluso aumenta en las tablas y las derivas requieren registros entre calibraciones. No se divide todo por $\sqrt{7884}$.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §5.
:::

## Objetivo de desempeño y promedio real

G.1 distingue demostrar el objetivo de desempeño de evaluar un promedio anual real. Ninguno de los ejemplos asigna incertidumbre al equipo propio.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §5.
:::

## Limitaciones del criterio de residencia

El 2 % de residencia pertenece al ejercicio, no a EN 14211 ni a una regla universal. El 15 % solo es comparable en el contexto europeo de medición fija indicado por la norma.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §3.
:::

## Cautelas del Anexo F y del 15 %

Las filas redondeadas del Anexo F no reconstruyen su total de 30.4 (nmol/mol)². No usar el 15 % como requisito colombiano sin fuente vigente.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §5.
:::

## Conclusión del caso

NO₂ es diferencia corregida entre canales, no lectura directa. El GPT sintético muestra eficiencia cercana a 97 %, pero la decisión también requiere incertidumbre, selectividad y criterio aplicable. A 5 nmol/mol, los canales dominan la incertidumbre relativa; una covarianza justificada la reduce sustancialmente.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §6.
:::

## Criterio de una respuesta completa

Debe presentar el modelo y los signos correctos, eficiencia por ciclo, decisiones de línea, propagación con y sin covarianza, total del Anexo F, separación entre criterio e incertidumbre y control documental del APOA-370.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §7.
:::

## Criterio de una respuesta parcial

Es parcial si el cálculo principal es correcto, pero omite trazabilidad, covarianza, selectividad o el carácter didáctico del criterio de residencia.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §7.
:::

## Criterio de una respuesta incorrecta

Es incorrecta si trata NO₂ como lectura directa, corrige dos veces, usa $1-\eta$ como incertidumbre, suma linealmente, asigna mal el signo de covarianza o usa APOA-370 como analizador NOₓ.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §7.
:::

## Control documental de equipos

APOA-370 mide O₃ por absorción UV. El manual local APNA-370 (HORIBA Ambient NOx Monitor, 2021) está disponible; el operador debe verificar que corresponda al equipo realmente instalado. Ninguna cifra APOA-370 entra en esta solución NOₓ.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §8.
:::

## Mensaje de cierre

Un resultado defendible necesita modelo correcto y evidencia pertinente: la eficiencia no reemplaza selectividad, la correlación requiere justificación y el presupuesto de referencia no debe confundirse con la incertidumbre del equipo propio.

::: notes
Fuente: [SOL_M6](global/SOL_M6.md), §§1, 4–6.
:::
