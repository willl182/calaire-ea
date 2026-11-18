# M6 — Página 04 — 3.4 Lectura crítica de fichas NOx — 0:45 a 0:55; acumulado 0:55 (10 min)

- **Sesión:** M6
- **Fuente:** [`modulos/M6_no_nox_quimioluminiscencia.md`](../modulos/M6_no_nox_quimioluminiscencia.md)
- **Tipo:** página/diapositiva del libreto

## Libreto

### 3.4 Lectura crítica de fichas NOx — 0:45 a 0:55; acumulado 0:55 (10 min)

**Idea fuerza:** una especificación NOx no es una incertidumbre estándar hasta precisar base, periodo y condiciones; sin esa lectura no hay fila defendible.

**Guion dictable:**

“En M4 auditamos la Table 1-1 del Thermo 49i. Para NOx haremos lo mismo con tres fichas reales: HORIBA APNA-370 Operation Manual `APNA-370_Operaton_Manual_GZ9100497232L.pdf`, Thermo 42i `EPM-manual-Model 42i.pdf` Table 1-1 y Teledyne T200 `SAL000046J` / Manual Table 2-1. Elegimos escala completa 200 ppb y nivel 100 ppb para comparar con idéntica base.”

“El manual APNA-370 declara reproducibilidad (repeating accuracy) ±1.0% FS y linealidad (readout error) ±1.0% FS. Con FS 200 ppb, cada límite equivale a 2.0 ppb; con distribución rectangular, cada \(u=2.0/\sqrt3=1.155\) ppb. La sensibilidad mínima de detección es 0.5 ppb (2σ) para rangos ≤0.2 ppm, o 0.5% FS (2σ) para rangos >0.2 ppm; en FS=0.2 ppm, el primer límite corresponde a \(u=0.5/2=0.25\) ppb si se interpreta como 2σ. No se suma como fila independiente al presupuesto de repetibilidad. Rangos estándar: 0–0.1/0.2/0.5/1.0 ppm, con cambio automático; opcional: máximo cinco rangos entre 0 y 0.1/10 ppm, relación máxima 10. La tabla de especificaciones no da un límite numérico de ruido.”

“El manual local APNA-370 especifica para deriva cero y span: ‘±1.0% of the full scale/day’ y ‘±2.0% of the full scale/week (ambient temperature change: within 5°C)’. No usa una regla ‘el mayor’ ni especifica deriva cero como ±1.0 ppb/día. Con FS 200 ppb, cada límite diario es ±2.0 ppb y cada semanal ±4.0 ppb; en este presupuesto diario, cada u rectangular es 1.155 ppb. La ficha comercial `APNA-370-english.pdf` da además deriva cero aditiva ±1.0 ppb/día, que el manual no confirma. Linealidad y reproducibilidad también son ±1.0%FS. Base lectura vs FS importa: 1.5% de lectura 100 ppb es 1.5 ppb, 1% FS 200 es 2.0 ppb.”

“Thermo 42i declara ruido cero 0.20 ppb RMS con promedio 60 s — se conserva como \(u=0.20\) solo para ese promedio. Deriva cero <0.40 ppb/24h → límite 0.40, rectangular \(0.40/\sqrt3=0.231\) ppb. Span ±1%FS → 2.0 ppb →1.155. Linealidad ±1%FS idéntica. Precisión ±0.4 ppb es dispersión, no LDL.”

“Teledyne T200 declara ruido <0.1 ppb RMS →0.10, deriva cero <0.5 ppb/24h →0.289, span <0.5%FS/24h → con FS 200, 1.0 ppb →0.577, linealidad 1%FS →1.155. Aquí T200 es más exigente en span: 0.5% vs 1% de los otros, por eso su presupuesto resulta menor aunque linealidad sea igual.”

“La reproducibilidad ±1.0%FS del APNA no es ruido RMS de 42i/T200 aunque coincidan numéricamente: el manual presenta un límite de desempeño, mientras que los otros especifican RMS bajo promedio declarado. No tratar la sensibilidad mínima de detección como una segunda medida de ruido ni sumarla sin evaluar solapamiento. El certificado de gas \(U=1.8,k=2\) → \(u=0.90\) es SUPUESTO común para aislar analizador; no viene de ninguna Table y debe venir del certificado real vigente con trazabilidad y cobertura.”}

“Cada fila debe contestar como en M4: efecto físico, cifra y unidad, RMS/límite/expandida, PDF y divisor, posible inclusión en otra fila, alcance temporal y de escala. Si falta, la fila no es defendible y queda marcada SUPUESTO.”

**Referencias verificadas:** APNA-370 Operation Manual (GZ9100497232L), p. física 104 (impresa 92): “±1.0% of the full scale/day” y “±2.0% of the full scale/week (ambient temperature change: within 5°C)” para deriva cero y span; “±1.0% of the full scale” para reproducibilidad y linealidad; sensibilidad mínima “0.5 ppb (2σ)” (rangos ≤0.2 ppm) o “0.5% (2σ) of the full scale” (>0.2 ppm); rangos estándar “0 ppm to 0.1/0.2/0.5/1.0 ppm” y opcional “Max. 5 ranges between 0 and 0.1/10 ppm, Maximum range ratio: 10”. La tabla no especifica ruido. La ficha `APNA-370-english.pdf`, p. 2, da además deriva cero ±1.0 ppb/día, valor que el manual no confirma. Thermo Scientific Model 42i Instruction Manual, Table 1-1, p.1-3; Teledyne API Model T200 Specifications `SAL000046J` 11.04.21 Table + Manual Table 2-1. [`../modulos/soluciones/SOL_M6_TipoB_NOx.md`](../modulos/soluciones/SOL_M6_TipoB_NOx.md) §§1-5 y plantillas casos 5-7.
