# Solución M6 — NO/NO₂/NOₓ por quimioluminiscencia

## 1 Modelo y lectura correcta

NO₂ no se obtiene como señal directa. Modelo mínimo:

\[
c_{NO_2}=c_{NO_x}-c_{NO}.
\]

Si arquitectura exige corrección explícita de eficiencia:

\[
c_{NO_2}=\frac{c_{NO_x}-c_{NO}}{\eta_c}.
\]

Aplicar solo si software no la incorpora. Eficiencia cuantifica fracción convertida; selectividad trata conversión de especies distintas de NO₂; estabilidad trata cambio temporal/ambiental.

## 2 Resultado GPT sintético

Ejecutar:

```bash
Rscript datasets/generar_dataset_nox.R
```

Para cada ciclo, ajustar:

```r
lm(lectura_no2_nmol_mol ~ no2_gpt_nmol_mol, data = subconjunto)
```

Con semilla 20260819, resultados redondeados son: ciclo 1, intercepto 0.442 y pendiente 0.9707; ciclo 2, intercepto 0.145 y pendiente 0.9720; ciclo 3, intercepto 0.072 y pendiente 0.9719. Diferencias frente a parámetros generadores provienen del ruido sintético y cuatro niveles por ciclo. La deriva programada de η, −0.0015 por ciclo, es inobservable frente a la dispersión de las pendientes ajustadas con cuatro niveles y ruido sintético; no debe inferirse una tendencia a partir de estas tres pendientes. Pendiente se interpreta como eficiencia solo dentro del modelo generado; no equivale por sí sola a aprobación del equipo.

Chequeos correctos:

- `lectura_no2_nmol_mol = lectura_nox_nmol_mol - lectura_no_nmol_mol` salvo redondeo;
- concentración cero no entra en estimación de pendiente de niveles GPT;
- caudal de NO en mL/min debe convertirse a L/min antes de mezclar con dilución;
- incertidumbre de eficiencia requiere regresión, repetición y trazabilidad de GPT; `1-eta` no es `u(eta)`.

## 3 Diagnóstico de línea

| Configuración | Residencia total (s) | Cambio (%) | Decisión esperada |
|---|---:|---:|---|
| A corta | 3.01 | 0.90 | aceptar y vigilar |
| B larga | 9.34 | 2.15 | reducir residencia y repetir |
| C larga caliente | 10.56 | 3.10 | invalidar hasta corregir |

Criterio 2 % pertenece al ejercicio, no a EN 14211 ni a regla universal. Controles: reducir longitud/volumen, aumentar caudal dentro de diseño, medir residencia externa e interna, controlar temperatura, revisar filtro y depósitos, verificar caída de presión y repetir prueba.

## 4 Caso diferencial con covarianza

Datos: NOₓ=205 nmol/mol, NO=200 nmol/mol, η=0.97, u(NOₓ)=1.2 nmol/mol, u(NO)=1.0 nmol/mol y u(η)=0.01 (fracción adimensional, independiente de los canales en este caso).

Resultado:

\[
y=\frac{5}{0.97}=5.1546\ \mathrm{nmol/mol}.
\]

Coeficientes:

\[
c_{NO_x}=1.03093,\quad c_{NO}=-1.03093,\quad c_\eta=-5.3141.
\]

### Sin covarianza, ρ=0

\[
u^2_{canales}=\frac{1.2^2+1.0^2}{0.97^2}=2.5933,
\]

\[
u^2_\eta=(5.3141\times0.01)^2=0.00282,
\]

\[
u_c=1.611\ \mathrm{nmol/mol},\qquad U(k=2)=3.222\ \mathrm{nmol/mol}.
\]

### Correlación positiva, ρ=0.70

\[
\operatorname{cov}=0.70(1.2)(1.0)=0.84\ (\mathrm{nmol/mol})^2,
\]

\[
u^2_{canales}=\frac{1.2^2+1.0^2-2(0.84)}{0.97^2}=0.8077,
\]

\[
u_c=0.900\ \mathrm{nmol/mol},\qquad U(k=2)=1.800\ \mathrm{nmol/mol}.
\]

Correlación positiva reduce incertidumbre de diferencia por signos opuestos de coeficientes. No seleccionar ρ para obtener resultado favorable; estimarlo con datos o justificarlo desde fuentes compartidas. Este caso y el presupuesto EN siguiente son formulaciones distintas: no sumar otra vez precisiones de canal ni convertidor si esos efectos ya se propagaron aquí.

## 5 Anexo F: valor publicado

Cifras cotejadas con `BS EN 14211_2012.pdf`, F.4, p. física 90 (impresa 88). Anexo informativo; presupuesto del **analizador**: el gas/patrón de calibración es una entrada, no un presupuesto propio del patrón.

F.4 publica \(\sum u_i^2=30.4\ (\mathrm{nmol/mol})^2\), \(u_c=5.5\ \mathrm{nmol/mol}\) y \(W=10.6\%\). Para \(k=2\), \(U=2u_c=11.0\ \mathrm{nmol/mol}\). Las filas mostradas son las u de F.4 redondeadas; su suma no reproduce exactamente el total publicado, por lo que se adopta el valor de la norma.

**Laboratorio frente a campo:** E.3 incluye \(2u_{r,z}^2+2u_{r,lh}^2\), los efectos sistemáticos una vez y \(u_{EC}^2\). E.5/E.29 reemplaza la precisión al nivel por \(u_{r,C}^2\), donde \(u_{r,C}=\max(\sqrt2u_{r,lh},u_{r,f})\), y añade derivas; F.1 utiliza influencias reales y añade \(u_{zg}^2\). El gas de calibración es \(u_{cg}\), no \(u_{gp}\) (presión). Para convertidor, E.28 usa \((1-E_c/100)l_h\); F.15 adopta por defecto \(u_{EC}=0.02l_h=2.08\) nmol/mol. Es una contribución al resultado, no la incertidumbre adimensional \(u(\eta_c)\). Fuentes: E.3, pp. físicas 66–68; E.28, p. 75; E.5/E.29, pp. 77–79; F.1, p. 83; F.15, p. 90.

**Lectura horario/anual (M6-05, «3.5 Presupuesto informativo EN 14211»):** F.2 usa condiciones reales del sitio frente a las condiciones de ensayo de aprobación y selecciona la mayor entre repetibilidad NO de laboratorio multiplicada por √2 y reproducibilidad NO₂ de campo. G.4 cambia de 104 a 21 nmol/mol, usa 7884 horas válidas y cuatro calibraciones: solo reduce componentes aleatorios conforme a G.3. Promediación instrumental, patrón y convertidor se recalculan al nivel anual; gas cero no disminuye por promediar, H₂O incluso aumenta en las tablas, y las derivas requieren registros entre calibraciones. No se divide todo el presupuesto por √7884. G.1 distingue demostrar el objetivo de desempeño de evaluar un promedio anual real; ninguno de estos ejemplos asigna incertidumbre al equipo propio. Fuentes: `BS EN 14211_2012.pdf`, F.1–F.2, p. física 83; F.4, p. física 90; G.1–G.3, pp. 91–93 y 98–100; G.4, p. 100.

Comparación con 15 % solo válida en contexto europeo de medición fija indicado por estándar. No usar como requisito colombiano sin fuente vigente.

## 6 Conclusión modelo

> NO₂ es diferencia corregida entre canales, no lectura directa. Datos GPT muestran eficiencia cercana a 97 %, pero decisión requiere incertidumbre, selectividad y criterio aplicable. Línea corta permanece bajo criterio didáctico; líneas larga y caliente requieren corrección y repetición. A 5 nmol/mol, incertidumbre de canales domina resultado relativo y cambia mucho al modelar covarianza positiva justificada. Presupuesto Anexo F da uc=5.5 nmol/mol y W=10.6 %, con reproducibilidad, promediación, convertidor y gas como fuentes dominantes.

## 7 Criterios de valoración

**Completa:** modelo y signos correctos; eficiencia por ciclo; decisiones de línea; cálculo con y sin covarianza; total Anexo F; separación criterio/incertidumbre; control APOA-370.

**Parcial:** cálculo principal correcto, pero omite trazabilidad, covarianza, selectividad o condición didáctica del criterio.

**Incorrecta:** NO₂ directo; doble corrección; `1-eta` tratado como incertidumbre; suma lineal; covarianza con signo incorrecto; uso de APOA-370 como NOx.

## 8 Nota de control documental

APOA-370 corresponde a O₃ por absorción UV. El manual local APNA-370 (HORIBA Ambient NOx Monitor, 2021) está disponible; verificar si corresponde al equipo realmente instalado queda a cargo del operador. Ninguna cifra APOA-370 entra en solución NOx.
