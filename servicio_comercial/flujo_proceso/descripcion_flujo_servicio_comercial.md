# Flujo del proceso del servicio comercial

Ensayos de aptitud para gases contaminantes criterio — CALAIRE-EA

![Flujo del proceso del servicio comercial](flujo_servicio_comercial.png)

## Qué muestra el diagrama

El diagrama describe cómo opera el servicio comercial de ensayos de aptitud, desde la publicación de la oferta hasta la renovación del cliente para una nueva ronda. A diferencia del recorrido del cliente, que muestra el camino esperado, este flujo incluye todas las decisiones y los caminos alternativos: rechazos, lista de espera, cancelaciones, retiros, quejas y apelaciones.

El diagrama se organiza en dos dimensiones:

- **Carriles horizontales**, que indican quién realiza cada actividad:
  - **Cliente**: las acciones y decisiones que toma la organización participante.
  - **Gestión del servicio**: las actividades que realiza CALAIRE-EA para ofrecer, contratar, confirmar, entregar y cerrar el servicio.
  - **Proceso técnico (SGC)**: las actividades técnicas, que se rigen por el sistema de gestión de calidad del programa (docs/qms/) y que la parte comercial solo referencia.
- **Siete fases en columnas**, que ordenan el proceso en el tiempo: promoción, cotización, contratación, pago y confirmación, prestación, entrega, y cierre y renovación.

## Fase 1. Promoción

El proceso inicia con la **publicación de la oferta** mediante el catálogo de servicios (CS-02) y el programa y convocatoria de ronda (CS-03). El cliente que se interesa diligencia la **expresión de interés** (CS-05), en la que selecciona uno o más bloques de gases sin adquirir compromiso.

## Fase 2. Cotización

La gestión del servicio **registra la oportunidad** en el rastreador de inscripciones e ingresos (CS-10) y emite la **cotización** (CS-06). El cliente decide si **acepta la cotización**:

- **Sí**: avanza a la inscripción.
- **Ajustes**: solicita cambios y se emite una nueva versión de la cotización.
- **No**: la oportunidad se cierra.

## Fase 3. Contratación

El cliente realiza la **inscripción y acepta los términos** mediante el formulario de inscripción (CS-07) y los términos y condiciones (CS-08). La gestión del servicio efectúa la **revisión del contrato** (CS-09), en la que verifica alcance, capacidad, términos y condiciones de pago, y decide si **hay cupo y se cumplen las condiciones**:

- **Sí**: el cliente pasa a emitir la orden de compra o el pago.
- **No**: se comunica el rechazo o, si el único impedimento es la falta de cupo, el cliente queda en lista de espera (CS-11).

## Fase 4. Pago y confirmación

El cliente emite la **orden de compra o realiza el pago**. La gestión del servicio procede con la **facturación** y envía la **confirmación e incorporación** (CS-11), que incluye las instrucciones técnicas para participar.

Si después de confirmado el cliente decide **retirarse**, el caso pasa a **cancelación y reembolso** (CS-12).

## Fase 5. Prestación

Antes de ejecutar la ronda, la gestión del servicio evalúa si **la ronda es viable** (por ejemplo, si se alcanzó el número mínimo de participantes):

- **Sí**: se da paso al proceso técnico, que realiza la **ejecución de la ronda con el participante** bajo el SGC.
- **No**: la ronda no se realiza y se procede con la **cancelación y reembolso** (CS-12) a los clientes confirmados.

## Fase 6. Entrega

El proceso técnico realiza la **emisión del informe de resultados** dentro del SGC. La gestión del servicio hace la **entrega del informe y la declaración de participación** (CS-13). El cliente revisa el informe y decide si está **conforme**:

- **Sí**: avanza al cierre.
- **No**: presenta una **queja o apelación**, que se tramita en el proceso técnico conforme al SGC y puede dar lugar a una revisión del informe.

## Fase 7. Cierre y renovación

El cliente entrega su **retroalimentación** (CS-14). La gestión del servicio realiza el **cierre comercial** en el rastreador (CS-10) y envía el mensaje de **renovación** (CS-15). Cuando el cliente se interesa en una nueva ronda, se abre una **nueva oportunidad** en el rastreador y el ciclo vuelve a comenzar desde la cotización.

## Salidas y excepciones del proceso

El flujo tiene tres tipos de salida distintas al cierre normal:

- **Oportunidad cerrada**: el cliente no acepta la cotización, o desiste mientras está en lista de espera.
- **Rechazo o lista de espera** (CS-11): la solicitud no cumple las condiciones o no hay cupo disponible.
- **Cancelación y reembolso** (CS-12): el cliente se retira después de confirmado o la ronda no es viable. Es la única excepción con efecto económico y se resalta en rojo en el diagrama.

## Convenciones del diagrama

- **Óvalo azul oscuro**: inicio del proceso.
- **Rectángulo con borde azul**: actividad del cliente o de la gestión del servicio.
- **Rombo amarillo**: punto de decisión.
- **Rectángulo con barras laterales moradas**: actividad del proceso técnico (SGC).
- **Rectángulo rojo**: excepción con efecto económico.
- **Óvalo gris**: salida del proceso.
- **Línea punteada**: flujo alternativo (retiro del cliente y nueva ronda).

El rastreador CS-10 registra cada cambio de estado del cliente a lo largo de todo el flujo, lo que permite conocer en todo momento la capacidad disponible y la viabilidad de cada ronda.

## Artefactos comerciales

| Código | Artefacto |
|---|---|
| CS-02 | Catálogo de servicios |
| CS-03 | Programa y convocatoria de ronda |
| CS-05 | Expresión de interés |
| CS-06 | Cotización |
| CS-07 | Formulario de inscripción |
| CS-08 | Términos y condiciones |
| CS-09 | Revisión del contrato |
| CS-10 | Rastreador de inscripciones e ingresos |
| CS-11 | Confirmación, lista de espera o rechazo |
| CS-12 | Cambios, cancelaciones y reembolsos |
| CS-13 | Entrega del informe y declaración de participación |
| CS-14 | Retroalimentación del cliente |
| CS-15 | Renovación |
