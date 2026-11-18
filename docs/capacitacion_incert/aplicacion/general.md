1. Qué entregó el cliente

Son cuatro libros con el mismo formato (FO-AM-132-02), uno por gas. Todos tienen 6 hojas: linealidad y curvas, límites, repetibilidad y exactitud, precisión intermedia, incertidumbre e informe.

┌─────┬─────────────────┬────────────────────────────────────────────────────────────────────────────┬─────────────────────────┐
│ Gas │   Analizador    │                                   Patrón                                   │    Rango, span y QC     │
├─────┼─────────────────┼────────────────────────────────────────────────────────────────────────────┼─────────────────────────┤
│ O3  │ HORIBA APOA-370 │ Generador de O₃ Environics 6103 (sin cilindro)                             │ 0–500 ppb, 400 / 80 ppb │
├─────┼─────────────────┼────────────────────────────────────────────────────────────────────────────┼─────────────────────────┤
│ NO2 │ HORIBA APNA-370 │ Cilindro de NO de 51,3 ppm con Sabio 4010M, más ensayo GPT del convertidor │ 0–500 ppb               │
├─────┼─────────────────┼────────────────────────────────────────────────────────────────────────────┼─────────────────────────┤
│ SO2 │ HORIBA APSA-370 │ Cilindro de SO₂ de 20,2 ppm (U = 1,5 %) con Environics 6103                │ 0–500 ppb               │
├─────┼─────────────────┼────────────────────────────────────────────────────────────────────────────┼─────────────────────────┤
│ CO  │ HORIBA APMA-370 │ Cilindro de CO de 2026 ppm (U = 0,9 %) con Sabio 4010M                     │ 0–50 ppm, 40 / 5 ppm    │
└─────┴─────────────────┴────────────────────────────────────────────────────────────────────────────┴─────────────────────────┘

Hay mucho dato real que se puede usar:
- Curvas multipunto: 3 curvas de 5 niveles, con 10 lecturas por nivel.
- Ruido de cero y span: 25 lecturas de cada uno.
- Repetibilidad: 10 lecturas en cero, span y QC.
- Precisión intermedia: dos series de 10 lecturas.
- Presupuesto propio del cliente: tienen uno armado, que se puede auditar.

2. Errores que se repiten en los cuatro formatos (útiles para enseñar)

1. Suman las incertidumbres en vez de combinarlas en cuadratura. Lo verifiqué: O3 usa T102 = SUM(T97:U101), SO2 usa T104 y NO2 usa T123. Por eso el resultado sale inflado: en CO, el subagente obtuvo 0,0060 combinando en cuadratura frente a 0,0111 con la suma.
2. Pasan de U a u dividiendo por 200 sin respaldo. Eso supone k = 2 para todos los certificados, pero no hay certificados, ni k, ni vigencias.
3. La resolución usa q/√6 sin justificarlo; lo habitual es q/√12. En SO2, además, el resumen usa 0,92 % en lugar del valor que calcula la propia hoja.
4. El Tipo A es s/√10 promediado sobre los cuatro niveles. No queda claro a qué mensurando ni a qué concentración aplica.
5. La prueba t de precisión intermedia está mal planteada. Comparan el valor p contra el t crítico. En SO2 esto da una conclusión opuesta a la correcta (t = 8,5 frente a 2,2) y el informe acepta H₀. En O3 las dos series figuran con el mismo analista y la misma fecha, aunque el informe dice que se comparó entre analistas.
6. Unidades mezcladas. Hay valores en ppm etiquetados como ppb, en CO el span aparece como "0,4 ppm" y en cero sale #DIV/0! porque calculan el error porcentual dividiendo entre 0.
7. Hay ensayos a 18–19 °C, por debajo del rango aprobado de 20–30 °C.
8. NO2 tiene una celda mal enlazada en la curva de NOx. Lo verifiqué: en el punto de 400 ppb, AE63 = V71 toma el valor del patrón (400,4) en lugar de la respuesta del analizador (W71 = 409,5). Pasa lo mismo en AE166 y AE274. Esto afecta la pendiente y el R² de las tres curvas de NOx.
9. En CO el cero queda alto en todas las curvas (0,48–0,63 ppm), y el formato no evalúa el intercepto.

3. Qué podemos aplicar en el curso

- M1 (trazabilidad): dibujar la cadena cilindro → calibrador → analizador con los datos reales y listar la evidencia que falta (certificados, k, vigencias).
- M3 y M4 (GUM y presupuesto): auditar la hoja 5 del cliente y rehacerla combinando en cuadratura. Los subagentes estimaron presupuestos ilustrativos, que dependen de suponer k = 2 y fuentes independientes:

| Gas | Punto   | U (k = 2)                   |
|-----|---------|-----------------------------|
| O3  | 100 ppb | u_c ≈ 0,64 ppb, U ≈ 1,3 ppb |
| NO2 | 400 ppb | 6,6 ppb (1,66 %)            |
| SO2 | 400 ppb | 8,0 ppb (2,0 %)             |
| CO  | 40 ppm  | 0,46 ppm (1,14 %)           |

- M5 (patrones de transferencia): recalcular regresiones y residuos con las tres curvas, analizar la deriva del cero en CO y encontrar el error de la curva de NOx.
- M6 (NO/NOx): el caso NO2 trae datos reales de GPT y eficiencia del convertidor, ideales para trabajar la relación NO–NOx–NO₂ y sus covarianzas.
- M7 (taller): un caso de auditoría de punta a punta. La idea es separar "cumple el criterio" de la "incertidumbre estimada" y redactar la declaración de resultado.

4. Antes de usar los datos en clase

Hay que anonimizar:
- los nombres de los analistas;
- el nombre "Laboratorio S.G.I. S.A.S" y su dirección;
- los números de serie;
- los números de cilindros y certificados;
- los códigos de procedimientos internos (PO-AM-011, entre otros).

Además, conviene pedirle al cliente los certificados del calibrador, el fotómetro y los cilindros. Sin ellos, ningún presupuesto se puede cerrar.
