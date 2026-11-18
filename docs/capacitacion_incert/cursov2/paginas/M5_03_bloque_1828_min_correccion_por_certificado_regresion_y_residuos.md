# M5 — Página 03 — Bloque 18–28 min — Corrección por certificado, regresión y residuos.

- **Sesión:** M5
- **Fuente:** [`modulos/M5_patrones_transferencia.md`](../modulos/M5_patrones_transferencia.md)
- **Tipo:** página/diapositiva del libreto

## Libreto

**Bloque 18–28 min — Corrección por certificado, regresión y residuos.**

Corrija primero la referencia según el certificado simulado:

\[
X=\frac{I_{ref}-b}{m},
\]

Conserve columnas distintas para indicación original, \(X\) corregida, diferencia y predicción; nunca sobrescriba los datos.

Para cada ciclo se ajusta

\[
y_i=b_0+m_0X_i+e_i,
\]

La pendiente \(m_0\) informa del efecto proporcional, el intercepto \(b_0\) del aditivo y el residuo \(e_i\) de lo no explicado. \(R^2\) no cuantifica incertidumbre.

**GUM H.3 — recta media.** Se adapta su ejemplo de corrección de termómetro a la respuesta del UUT: \(t=X\), \(b(t)=y_1+y_2(t-t_0)\). OLS supone residuos independientes de igual varianza y eje \(X\) de incertidumbre despreciable; no incorpora automáticamente el certificado ni dependencias compartidas. Con \(\theta_k=t_k-t_0\), \(e_k=y_k-b(t_k)\):

\[
s^2=\frac{\sum e_k^2}{n-2},\quad D=n\sum\theta_k^2-(\sum\theta_k)^2,\quad
u^2(y_1)=\frac{s^2\sum\theta_k^2}{D},\quad
u^2(y_2)=\frac{ns^2}{D},\quad
r(y_1,y_2)=-\frac{\sum\theta_k}{\sqrt{n\sum\theta_k^2}}.
\]

Para \(b(t)=y_1+y_2(t-t_0)\),

\[
u_c^2[b(t)]=u^2(y_1)+(t-t_0)^2u^2(y_2)+2(t-t_0)u(y_1)u(y_2)r(y_1,y_2).
\]

Al centrar \(t_0=\bar t\), \(\sum\theta_k=0\), \(r=0\) y desaparece solo el término cruzado. La dispersión de una lectura individual se modela aparte.

**EN — falta de ajuste.** Ajuste con todos los puntos, incluido cero; calcule \(r_c=\bar y_c-(A+Bc)\), \(r_{c,rel}=100r_c/c\) para \(c>0\), \(r_{max}=\max|r_{c,rel}|\) y

\[
u_{l,lh}=\frac{r_{max}}{100}\frac{l_h}{\sqrt3}.
\]

Es una contribución rectangular de desempeño, no la covarianza de la recta media. El cero se evalúa aparte en nmol/mol; 4 % es criterio, no dato automático. Annex A pide al menos seis niveles incluido cero y cinco réplicas por nivel: el CSV de tres ciclos solo ilustra el cálculo. Para el mismo efecto **no sume GUM y EN**; documente objetivo y cobertura. SOL_M5, §7, desarrolla el ejemplo; handout, «Curva de calibración», amplía supuestos sin añadir actividad.

**Fuentes:** GUM H.3, pp. físicas 97–101; EN 14625 Annex A, pp. 50–51, Tabla 1, pp. 19–20 y E.3.2/E.11, p. 64; EN 14211 Annex A, pp. 55–56 y E.3.2/E.11, p. 70.

**Apoyo opcional de lectura — no añade actividad.** Selección de residuos de [SOL_M5, §2, paso 3](../modulos/soluciones/SOL_M5.md), calculada con el [CSV sintético existente](../datasets/dataset_verificacion_multipunto.csv): OLS sin ponderar, ocho filas por ciclo, ambos ceros incluidos; \(X=(I_{ref}+0.4)/1.003\), \(e=y-(b_0+m_0X)\). Residuos en nmol/mol; cifras conservadas del cálculo existente.

| Orden en ciclo | Nominal (nmol/mol) | Ciclo 1 | Ciclo 2 | Ciclo 3 |
|---:|:---|---:|---:|---:|
| 1 | 0 previo | −0.1624 | −0.1147 | +0.2722 |
| 5 | 100 | +0.0739 | −0.3661 | +0.4728 |
| 7 | 180 | −0.3781 | +0.1068 | −0.5497 |
| 8 | 0 posterior | +0.2029 | +0.2042 | −0.9320 |

Compare niveles y ciclos: 180 nmol/mol no conserva el mismo signo; destaca el cero posterior del ciclo 3. El CSV tiene `timestamp` **simulado**; aquí se usa orden, no tiempo real. Nivel y orden ascendente se confunden: los patrones orientan la investigación, pero no demuestran curvatura ni deriva histórica. Mantenga todos los requisitos de conformidad: una relación casi perfectamente lineal puede conservar una pendiente inaceptable, un intercepto importante o diferencias por punto fuera del límite.
