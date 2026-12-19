# Pedidos

`pedidos.csv`: un pedido por fila, solo con los datos que muestra la aplicación. Una celda vacía significa que la aplicación no dio ese dato.

- Moneda: pesos mexicanos (MXN).
- Horas en formato de 24 h. Todas las horas que da la aplicación son de la tarde (PM).

## Campos de ganancias

- `total_generado_pedido`: lo que genera el pedido en sí.
- `recompensas_pedido`: lo que da la plataforma (DiDi).
- `agradecimiento`: lo que da el cliente, como una propina.
- Si la aplicación no muestra recompensas o agradecimiento, la celda queda vacía: en ese pedido nadie dio ese concepto.
- Regla del usuario: si un pedido llega sin desglose, no hubo recompensas de la plataforma ni agradecimiento del cliente, y el total generado del pedido es igual al total.
