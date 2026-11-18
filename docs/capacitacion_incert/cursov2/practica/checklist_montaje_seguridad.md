# Checklist de montaje y seguridad — práctica de laboratorio

Aplica a todos los experimentos E01–E16. Cada equipo lo completa antes de generar O₃ o abrir el cilindro de NO, y lo repite si cambia el montaje.

## 1. Preparación común (O₃ y NOx)

- [ ] Encendido de analizador(es), calibrador-diluidor y patrón/fotómetro con **mínimo 2 h** de anticipación (NOx: mínimo 60 min si el fabricante no documenta un valor mayor). Idealmente, equipos encendidos la **noche anterior**.
- [ ] Sala entre 20 y 30 °C; T y P registradas.
- [ ] Líneas PFA/PTFE o vidrio limpio, uniones y volumen muerto minimizados; sin PVC ni elastómeros incompatibles con O₃/NOx.
- [ ] Purga de líneas nuevas con aire cero ≥10 min.
- [ ] Acondicionamiento con gas de ensayo (O₃ 150–180 nmol/mol u otro definido por el experimento) ≥20 min antes de E02, E06, E07 o E11.
- [ ] Criterio de estabilización: aplicar la regla única de §5 (es la misma en E01, E02 y E11).
- [ ] Verificación de aire cero: NO, NOx, O₃ <1 nmol/mol y deriva <1 nmol/mol en 5 min.

## 2. Venteo y destrucción de O₃ (obligatorio en E01, E02, E06, E07, E09, E11)

- [ ] Salida del distribuidor y todo bypass conectados a destructor catalítico de O₃ o a extracción exterior dedicada.
- [ ] Venteo a presión atmosférica; no se estrangula el bypass ni se conecta un extractor que produzca depresión en el distribuidor.
- [ ] Flujo total del generador > suma de demandas de patrón + UUT, con excedente de 10–20 %.
- [ ] Prueba de desconexión: retirar temporalmente una rama no cambia presión del distribuidor >0.2 kPa ni indicación estable >0.5 nmol/mol.
- [ ] Prueba de fugas con aire cero antes de generar O₃ (presurización máxima de fabricante o caída de presión de baja presión; alternativa: variar bypass ±0.2 L/min y verificar cambio de indicación ≤0.5 nmol/mol).
- [ ] Gafas y guantes de conexión disponibles; protección adicional según evaluación local.
- [ ] Plan de aborto conocido por el equipo: ante olor, alarma, tubo suelto, destructor caliente fuera de especificación o pérdida de extracción → apagar generación de O₃, mantener aire cero 10 min, evacuar según plan local, registrar incidente.

## 3. Cilindro de NO (obligatorio en E03, E04, E05, E07)

- [ ] Identificación, rango y vigencia del certificado del cilindro confirmados; concentración de NO, impureza de NO₂, incertidumbre y fecha registradas.
- [ ] Cilindro sujeto verticalmente; regulador y conexiones inspeccionados; sin aceite ni grasa.
- [ ] Prueba de fugas con gas inerte o presión controlada antes de admitir NO. Nunca se busca fugas con llama.
- [ ] Todos los venteos y bypass conectados a extracción; nunca se descarga NO, NO₂ u O₃ al recinto.
- [ ] Bypass continuo de 0.3 a 1.0 L/min confirmado (evita presión no representativa o entrada de aire ambiente).
- [ ] Secuencia de cierre conocida: desactivar O₃ primero (si aplica), mantener NO/aire cero hasta eliminar O₃, cerrar válvula del cilindro, purgar líneas con aire cero, consumir presión atrapada según procedimiento local.

## 4. Fugas y presión (todos los experimentos con gas)

- [ ] Prueba de fugas registrada con fecha, método y resultado.
- [ ] Presión de distribuidor estable; diferencia sensor–celda registrada cuando exista puerto seguro y aprobado (no se abre el instrumento sin autorización).
- [ ] Caudales de NO, dilución y salida verificados contra patrón de flujo trazable.

## 5. Acondicionamiento y estabilización

- [ ] **Regla de estabilización única** (referida desde E01, E02 y E11 con esta misma redacción):
  1. Tras cada cambio de nivel o de cero, purgar ≥3 min y ≥3 constantes de tiempo; esta purga queda dentro de la espera del paso 2.
  2. Esperar `t_estab` = 8 min desde el cambio (valor por defecto; se sustituye por el máximo observado en E11 si es mayor).
  3. Registrar medias de 1 min. La estabilidad se acepta cuando las últimas cinco medias consecutivas cumplen: cambio absoluto <1.0 nmol/mol, sin tendencia monotónica, y `s` ≤0.5 nmol/mol.
  4. Si no se cumple tras 15 min desde el cambio, registrar el punto como no estable e investigar el montaje antes de repetir. No eliminar el dato.
- [ ] Criterio de estabilidad aplicado antes de registrar (no solo cronómetro fijo).
- [ ] Datos crudos conservados; correcciones por certificado en columnas nuevas, nunca sobrescriben la indicación original.

## 6. Cierre de cada experimento

- [ ] Retorno a aire cero antes de reconectar o desconectar líneas.
- [ ] Purga final con aire cero ≥10 min.
- [ ] Generador de O₃ y/o cilindro de NO cerrados; presión residual liberada según procedimiento.
- [ ] Incidencias, alarmas o desviaciones registradas en la hoja de campo, no solo comentadas verbalmente.

Referencia normativa: CARB v5 App. C §C.7.2 sobre venteo incorrecto de bypass. Este checklist no sustituye el manual del fabricante ni el sistema de calidad del laboratorio.
