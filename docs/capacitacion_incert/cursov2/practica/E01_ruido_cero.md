# E01 — Ruido y repetibilidad de cero

Enlaza con **M3** (Tipo A, `s` vs `s/√n`) y **M4** (plan de reemplazo, término absoluto `u₀`). Alimenta `u₀` de **E15**. El residual de aire cero de **E09** ya está incorporado en `u₀`; **E15 no debe sumarlo de nuevo**.

## Objetivo y componente ilustrado

Cuantificar ruido de lectura, repetibilidad de cero e incertidumbre del promedio operativo. Ilustra evaluación Tipo A, la diferencia entre `s` y `s/√n`, autocorrelación y el término absoluto `u₀`.

## Instrumentos y montaje

Generador de aire cero, UUT (analizador de O₃), distribuidor PFA/vidrio, línea PFA corta, medidor de flujo y adquisición a 1 s. Aire cero alimenta el UUT con excedente 10–20 %; bypass ventea a destructor catalítico/exterior (ver `checklist_montaje_seguridad.md` §2).

## Procedimiento

1. Calentar UUT y generador 2 h (o desde la noche anterior).
2. Ejecutar prueba de fugas y confirmar bypass.
3. Purgar con aire cero 20 min. Esta purga (≥ `t_estab` = 8 min y ≥ 3 constantes de tiempo) cumple la regla de estabilización única de `checklist_montaje_seguridad.md` §5 sin espera adicional.
4. Registrar **una sola serie** de 30 medias de 1 min tras la purga, sin cambiar configuración. Si el registro es a 1 s, cada media se calcula con 60 observaciones (1800 observaciones en total). El criterio de estabilidad de la regla única se evalúa sobre las primeras cinco medias; si no se cumple, no iniciar la serie, registrar la incidencia y repetir la purga.
5. No ejecutar ajuste de cero durante la serie. Si un ajuste es obligatorio, cerrar la serie, guardar el estado encontrado y marcar la intervención.
6. La repetición entre días (precisión intermedia) es **opcional** y se hace en sesiones posteriores si el cronograma lo permite. No forma parte de P1 ni de la estimación de `u₀`.

**Tiempo activo:** 55 min (fugas 5 + purga 20 + serie 30); 65 min con purga final de cierre (checklist §6).

## Tabla de registro

| fecha_hora | dia | operador | serie | segundo_desde_inicio | lectura_cruda_nmol_mol | media_1min_nmol_mol | T_amb_C | P_amb_kPa | flujo_L_min | estado_estable | ajuste_previo | incidencia |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|

## Modelo de cálculo

Para la serie `x_t` (30 medias de 1 min), media y desviación estándar:

\[
\bar x=\frac{1}{n}\sum x_t,\qquad s=\sqrt{\frac{\sum(x_t-\bar x)^2}{n-1}}.
\]

Autocorrelación muestral a retardo `k`:

\[
\rho_k=\frac{\sum_{t=1}^{n-k}(x_t-\bar x)(x_{t+k}-\bar x)}{\sum_{t=1}^{n}(x_t-\bar x)^2}.
\]

Sumar hasta el primer retardo donde las autocorrelaciones dejan de ser positivas, o un máximo razonable antes de ruido numérico:

\[
n_{ef}=\frac{n}{1+2\sum_{k=1}^{K}\left(1-\frac{k}{n}\right)\rho_k}.
\]

Aproximación AR(1), útil como comprobación:

\[
n_{ef}\approx n\frac{1-\rho_1}{1+\rho_1}.
\]

Incertidumbre de la media de la serie de 30 min (informativa; E15 no la usa):

\[
u(\bar x)=\frac{s}{\sqrt{n_{ef}}}.
\]

Componentes del término absoluto, reportados **por separado**:

- **(a) Dispersión de la lectura de 1 min:** `s_1min`, desviación estándar de las medias de 1 min de la serie. Es la base de (b) y no se suma aparte.
- **(b) Incertidumbre del mensurando operativo de E15** (promedio de 5 lecturas de 1 min):

\[
u_b=\frac{s_{1min}}{\sqrt{5}}\quad\text{si las medias son aproximadamente independientes.}
\]

  Si hay autocorrelación apreciable (p. ej. `ρ₁>0.2`), no dividir por `√5`: usar `u_b=s_{1min}/\sqrt{n_{ef,5}}`, con `n_{ef,5}=5/[1+2\sum_{k=1}^{K}(1-k/5)\rho_k]` (aproximación con las `ρ_k` de la serie). Alternativa conservadora: `u_b=s_{1min}`.

- **(c) Residual de aire cero:** `u_c = u_{aire0,A}` de **E09** (ya incluido aquí).

Término absoluto que recibe E15:

\[
u_0=\sqrt{u_b^2+u_c^2},
\]

sin agregar resolución si ya está visible dentro de la dispersión observada.

## Ejemplo numérico trabajado

Serie resumida de 30 medias de 1 min: `n=30`, media `0.18 nmol/mol`, `s_1min=0.31 nmol/mol`. Autocorrelaciones positivas: `ρ1=0.55`, `ρ2=0.30`, `ρ3=0.12`; el siguiente valor es negativo, por tanto `K=3`.

\[
D=1+2[(29/30)0.55+(28/30)0.30+(27/30)0.12]=2.840,
\qquad n_{ef}=30/2.840=10.56.
\]

Media de la serie de 30 min (informativa, no entra en `u₀`): `u(\bar x)=0.31/\sqrt{10.56}=0.095\ \mathrm{nmol/mol}`.

**(a)** `s_1min=0.31 nmol/mol`.

**(b) Mensurando de E15** (media de 5 lecturas de 1 min). Con `ρ₁=0.55` no es válido dividir por `√5`; con las mismas `ρ_k`:

\[
n_{ef,5}=\frac{5}{1+2[(4/5)0.55+(3/5)0.30+(2/5)0.12]}=\frac{5}{2.336}=2.14,
\qquad u_b=\frac{0.31}{\sqrt{2.14}}=0.212\approx0.21\ \mathrm{nmol/mol}.
\]

Dividir por `√5` daría `0.139 nmol/mol`, subestimando unos 35 % con esta autocorrelación.

**(c) Residual de E09:** `u_c=u_{aire0,A}=0.122 nmol/mol` (ver `E09_calidad_aire_cero.md`).

\[
u_0=\sqrt{u_b^2+u_c^2}=\sqrt{0.212^2+0.122^2}=\sqrt{0.0598}=0.245\approx0.24\ \mathrm{nmol/mol}.
\]

Alternativa conservadora (`u_b=s_{1min}`): `u_0=\sqrt{0.31^2+0.122^2}=0.333\approx0.33\ \mathrm{nmol/mol}`.

## Criterios de aceptación

- Media de cero, estado encontrado: `|x̄|≤1.0 nmol/mol`; objetivo interno recomendado `≤0.5 nmol/mol`.
- `s₁min≤0.50 nmol/mol`; comparar además con la especificación del fabricante para 60 s.
- Sin tendencia lineal absoluta >0.5 nmol/mol en 30 min.
- Si `n_ef/n<0.25`, revisar el filtro digital y aumentar la duración; no "arreglar" dividiendo por √n nominal.
- `u_b` y `u_c` se reportan por separado; E15 recibe `u₀` como término de cero y no vuelve a sumar `u_c`.
- **Comparación explícita con el fabricante:** Thermo 49i Table 1-1 declara ruido de cero de `0.25 ppb RMS` a 60 s. El ejemplo numérico de esta sección (`s₁min=0.31 nmol/mol`) **excede** esa especificación (0.31 > 0.25): con este resultado, el equipo evaluado no cumpliría la especificación del fabricante para ruido de cero y debe investigarse (filtro digital, ambiente, línea) antes de aceptar el estado encontrado como normal.

## Seguridad

No se genera O₃ en este experimento, pero el venteo sigue conectado porque el sistema puede conservar O₃ residual. Riesgos: ingreso de aire ambiente por bypass, condensación, ajuste automático durante la serie y falsa independencia por filtro digital. Ver checklist §1 y §2.
