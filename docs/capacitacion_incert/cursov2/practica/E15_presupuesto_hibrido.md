# E15 — Presupuesto híbrido del equipo propio

Enlaza con **M7** por método, no por sustitución: aplica a evidencia propia el mismo procedimiento que el taller documental. Es el **entregable evaluado de la práctica de laboratorio**, independiente del entregable de M7 (caso KRISS/BIPM, `../casos/extracto_kriss_2024.md`), que conserva íntegro su rol de cierre del curso. El caso KRISS puede usarse aquí como contraste de orden de magnitud, sin que ninguno de los dos entregables reemplace al otro.

## Objetivo y componente ilustrado

Construir un presupuesto evaluado con evidencia propia y documental:

\[
u(c)=\sqrt{u_0^2+(u_r c)^2}.
\]

Integra E01/E09 como término absoluto, E02 como término relativo y residual, E06 como transporte, E08 como deriva y el certificado como patrón. Entrena la depuración anti-doble-conteo.

**Nota de agenda (A4):** en `P0_agenda_practica.md`, **E09 se ejecuta en P1 como prerrequisito de E01** (su residual de aire cero alimenta directamente el `u₀` de E01). **E06 queda en P2** (bloque opcional); si el equipo no alcanza a ejecutar P2, el término de transmisión de línea se declara **documental** (supuesto conservador, no medido) y la limitación se anota explícitamente en la declaración final. El ejemplo numérico de esta sección asume que E06 sí se ejecutó (o que se dispone de una medición previa equivalente); si no es el caso, sustituya esa fila por el supuesto documental antes de calcular.

## Instrumentos y montaje

Hojas de E01, E02, E06, E08, E09, E11, certificados, manuales, calculadora/R y matriz de cobertura. Sin O₃ activo salvo verificación opcional.

## Procedimiento

1. Definir el resultado: media de cinco lecturas de 1 min del UUT, aire seco, puerto de muestra, intervalo 0–180 nmol/mol.
2. Dibujar ramas: patrón/generación, aire cero, transporte, respuesta UUT, deriva, T/P, datos.
3. Para cada candidato, registrar mecanismo, evidencia, periodo, condiciones y cobertura.
4. Elegir `u₀`: ruido/repetibilidad de la media operativa, residual de aire cero y deriva aditiva no cubierta.
5. Elegir `u_r`: pendiente/escala, incertidumbre relativa del patrón, transmisión proporcional y deriva de span no cubierta.
6. Separar términos locales no representables por la forma de dos parámetros; si son pequeños y conservadores, asignarlos justificadamente a `u₀` o `u_r`; si no, usar un modelo extendido.
7. Eliminar duplicados. Si `s_PI` ya cubre día, operador, ruido y ambiente, no conservar esas filas por separado.
8. Calcular a 0, 20, 100 y 180 nmol/mol.
9. Calcular la contribución porcentual a la varianza.
10. Validar el orden de magnitud contra residuos de E02, QC histórico o comparación independiente (incluyendo el caso KRISS como contraste externo); completar la ficha de seguimiento con E08/E02, sin usar los mismos datos como única validación.
11. Informar `u_c`; si se requiere `U`, declarar `k` y fundamento. Para el curso, `k=2` didáctico.

**Tiempo:** 90 min: 80 para depurar, calcular, validar e informar; 10 para la ficha con registros existentes, por sustitución de parte de la discusión final, sin nuevos ensayos.

## Tabla de registro

| componente | mecanismo | evidencia | tipo_A_B | valor_original | PDF | divisor | u_estandar | forma_absoluta_relativa | coef_sensibilidad | contribucion_a_u0 | contribucion_a_ur | periodo_cubierto | condiciones_cubiertas | cubierto_por | duplicado_eliminado | fuente | calidad_evidencia | observacion |
|---|---|---|---|---:|---|---:|---:|---|---:|---:|---:|---|---|---|---|---|---|---|

## Modelo de cálculo

\[
u_0=\sqrt{\sum_j u_{0,j}^2},\qquad u_r=\sqrt{\sum_k u_{r,k}^2},\qquad u(c)=\sqrt{u_0^2+(u_rc)^2}.
\]

Si existe covarianza relevante, añadir términos cruzados; la forma simple supone independencia entre el grupo absoluto y el relativo.

## Ejemplo numérico trabajado

Filas depuradas, alineadas con los valores realmente calculados en cada experimento (no con supuestos redondeados independientes):

- Repetibilidad de media operativa y cero (**E01**): `u₀=0.245 nmol/mol` absoluta (ver `E01_ruido_cero.md`: media de 5 lecturas con `n_ef,5=2.14` por autocorrelación, `u_b=0.212`, más residual E09 `u_c=0.122`). Este término corresponde al mensurando operativo definido en el paso 1 (promedio de cinco lecturas de 1 min). **E01 ya incorpora el residual de aire cero de E09; no sumar E09 de nuevo** (el término `u₀` absoluto de cero proviene solo de E01 y no se cuenta dos veces).
- Deriva de cero residual entre correcciones (**E08**, `a=0.55 nmol/mol` — no 0.60): `0.55/√3=0.318 nmol/mol` absoluta.
- Falta de ajuste residual **E02**: `0.25 nmol/mol` absoluta.
- Patrón: `0.60 %` → `u_r=0.0060`.
- Pendiente/precisión intermedia **E02**: `0.45 %` → `0.0045`.
- Transmisión de línea **E06** (valor medido en el ejemplo de `E06_transmision_linea.md`: `u(T̄)/T̄=0.00058/0.99033=0.0586 %`, no `0.30 %`): `u_r=0.00059`.
- Deriva de span residual **E08** (`a_r=0.00866`, no un límite documental de `0.50 %`): `0.00866/√3=0.00500`.

**Escenario sin datos de ensayo (términos documentales).** Si E06 (P2) o E08 (requiere inicio ≥7 días antes) no están disponibles, la fila correspondiente se sustituye por un término documental etiquetado `[DOC]` en la tabla de registro (límite del fabricante o supuesto conservador, con divisor `√3` si es distribución rectangular), se recalcula `u₀` o `u_r` con esa fila y se declara la limitación en la declaración final. Ejemplos: sin E08, `a_r` se reemplaza por el límite documental `a_r,doc` como `a_r,doc/√3`; sin E06, la transmisión de línea es `[DOC]` (no medida). Si el presupuesto incluye la eficiencia `η` de E04 y no hubo sesión 2, su reproducibilidad entre días es también `[DOC]` y se declara como limitación. Este ejemplo numérico asume E06 y E08 ejecutados; los valores documentales de la tabla siguiente provienen de `referencias_diseno/diseno_o3.md` y solo se usan en el escenario alternativo.

\[
u_0=\sqrt{0.245^2+0.318^2+0.25^2}=\sqrt{0.22362}=0.473\ \mathrm{nmol/mol},
\]

\[
u_r=\sqrt{0.0060^2+0.0045^2+0.00059^2+0.00500^2}=\sqrt{0.0000816}=0.00903.
\]

\[
u(20)=\sqrt{0.473^2+(0.00903\times20)^2}=0.506,\quad
u(100)=\sqrt{0.473^2+0.903^2}=1.019,\quad
u(180)=\sqrt{0.473^2+1.625^2}=1.693\ \mathrm{nmol/mol}.
\]

Con `k=2`: `U(100)=2.04 nmol/mol`, `U(180)=3.39 nmol/mol`. A 100 nmol/mol, fracción de varianza proporcional `=0.903²/1.039=78.5 %`: prioridad, patrón/pendiente.

**Escenario documental (E06 y E08 sustituidos por `[DOC]`).** Valores tomados de `referencias_diseno/diseno_o3.md`, ejemplo numérico de E15 (filas E8 y E6). No son mediciones propias.

| fila | valor [DOC] | fuente | divisor | u medido (actual) | u [DOC] |
|---|---:|---|---:|---:|---:|
| Deriva de cero (E08), absoluta | límite 0.60 nmol/mol | `diseno_o3.md`, fila E8 (cero) | √3 (rectangular) | 0.318 (a=0.55) | 0.346 |
| Deriva de span (E08), relativa | límite 0.50 % | `diseno_o3.md`, fila E8 (span) | √3 (rectangular) | 0.00500 | 0.00289 |
| Transmisión de línea (E06), relativa | 0.30 % | `diseno_o3.md`, fila E6 | 1 (la fuente ya la da como u) | 0.00059 | 0.0030 |

Con las demás filas sin cambio (E01, E02, patrón y pendiente):

\[
u_0^{[DOC]}=\sqrt{0.245^2+0.346^2+0.25^2}=0.492\ \mathrm{nmol/mol},\qquad u_r^{[DOC]}=\sqrt{0.0060^2+0.0045^2+0.0030^2+0.00289^2}=0.00858.
\]

| escenario | u₀ | u_r | u(20) | u(100) | u(180) | U(100), k=2 | U(180), k=2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| medido (actual) | 0.473 | 0.00903 | 0.506 | 1.019 | 1.693 | 2.04 | 3.39 |
| documental (E06 y E08 → [DOC]) | 0.492 | 0.00858 | 0.521 | 0.989 | 1.621 | 1.98 | 3.24 |

Unidades: `u₀`, `u(c)` y `U(c)` en nmol/mol; `u_r` adimensional. El escenario documental no sustituye al medido: a 100 nmol/mol la fracción proporcional baja a 75.2 % (medido 78.5 %). La transmisión [DOC] (0.0030) es ~5 veces la medida, compensada en parte por una deriva de span [DOC] menor. Ambas sustituciones se declaran como limitación.

**Extensión a NO₂: fila η de E04.** E15 es un presupuesto de O₃. Si se extiende al canal `NO₂=(NOx−NO)/η`, la eficiencia entra como término relativo:

| componente | valor | fuente | divisor | u |
|---|---|---|---:|---|
| η, repetibilidad intra-sesión | η=0.970 | E04 (sesión 1): `se(η)=0.0030` (pendiente) y `0.0040` (asignación GPT) | — | `u(η)=0.0050`; relativa `u(η)/η=0.00515` |
| η, reproducibilidad entre días | — | sin sesión 2 medida; no hay valor documental en `referencias_diseno/` | — | [DOC] pendiente, no incluido |

Contribución a `u_r` del canal NO₂: `u_r,η=0.0050/0.970=0.00515`. Si la sesión 2 aporta `u_día`, `u_r,η=√(0.00515²+(u_día/0.970)²)`. Con `η=0.970 < 0.98` (criterio EN 14211 de E04), la extensión NO₂ queda **NO CONFORME** hasta corregir o reemplazar el convertidor; esta fila cuantifica incertidumbre, no aceptación.

## Ficha breve de seguimiento y revisión

Respaldo: `BS EN ISO_IEC 17025_2017.pdf`, §7.6 (contribuciones significativas; §7.6.3, nota 2, factores críticos bajo control) y §7.7.1 (registro y detección de tendencias), p. física 21; continuación de §7.7.1 y acciones de §7.7.3, p. física 22. **Frecuencias, criterios y regla de decisión remiten al procedimiento aplicable**, no a un calendario impuesto por esta ficha. Registrar equipo, fecha, responsable, procedimiento/versión, periodo de datos evaluado y decisión.

Complete con registros propios; estas dos filas ilustran la lectura con datos ya disponibles, no son mediciones nuevas ni límites locales:

| Control | Criterio | Registro | Tendencia | Acción | Motivo para revisar modelo o incertidumbre |
|---|---|---|---|---|---|
| Cero/span E08 | Procedimiento aplicable al periodo y corrección usados | Ejemplo ilustrativo: ceros 0.20/0.75/1.65 nmol/mol y span corregido 150.20/149.85/148.90 nmol/mol, día 0/24 h/7 d | Cero creciente, span decreciente; revisar aun si cumple límites | Investigar causa y periodo desde último control pertinente hasta restablecimiento; conservar estado encontrado | Comprobar que `u₀`, `u_r` y política de corrección cubren la deriva observada, sin duplicarla con `s_PI` |
| Verificación E02 | Procedimiento aplicable: diferencias, residuos y estabilidad | Alternativa **sintética**: `../datasets/dataset_verificacion_multipunto.csv`; a nominal 100, `d≈−0.210/−0.569/+0.629 nmol/mol`, ciclos 1–3, con `X=(lectura_ref+0.4)/1.003` | No hay deriva monótona en esas tres diferencias; examinar todos los niveles y residuos | Conservar corrección y datos originales; continuar seguimiento; investigar curvatura o cambios persistentes si aparecen | Revisar modelo/rango, pendiente y residual si la evidencia deja de respaldarlos; no extrapolar tres ciclos a estabilidad anual |

El CSV usa ppb, numéricamente equivalentes a nmol/mol. Su carácter sintético y conforme no prueba desempeño del equipo propio. Si se usaron estos datos para estimar componentes, no constituyen validación independiente. Ante un control fuera de criterio, actuar para evitar informar resultados incorrectos y documentar el periodo afectado; una tendencia dentro de límites motiva investigación, no invalidación automática. Revisar modelo o componentes solo con evidencia y trazabilidad de versiones; aumentar `U` no corrige una falla de validez.

## Criterios de aceptación

- Cada fila tiene mecanismo, fuente, PDF, unidad y cobertura.
- Ninguna cifra global se combina con componentes que ya contiene.
- La predicción del presupuesto es compatible con verificaciones independientes: al menos 95 % de diferencias históricas dentro de aproximadamente `±2u(c)` cuando las condiciones son comparables, sin usar los mismos datos como única validación.
- El presupuesto se usa solo dentro del intervalo y las condiciones evaluados.
- Cerca de cero se informa incertidumbre absoluta; no un porcentaje infinito.

## Seguridad

Riesgo metrológico: falsa precisión, doble conteo y usar tres ciclos como evidencia anual. Si se hace verificación adicional, aplicar el venteo de O₃ común (checklist §2).

## Declaración final

> Para el mensurando y condiciones definidos, el equipo presenta una incertidumbre estándar modelada como `u(c)=√(u₀²+(uᵣc)²)` nmol/mol, con `u₀=[valor] nmol/mol` y `uᵣ=[valor]`. Resultado válido entre `[mínimo, máximo] nmol/mol`, con promedio de cinco lecturas de 1 min, líneas y aire cero evaluados, y política de corrección indicada. Los términos documentales `[DOC]`, si los hubiera, se declaran como tales junto con su limitación. Incertidumbre expandida `U=ku(c)` solo cuando se declare `k`, cobertura y regla de decisión.
