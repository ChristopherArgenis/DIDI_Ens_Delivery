# Pedidos

`pedidos.csv`: un pedido por fila, solo con los datos que muestra la aplicación.

- Moneda: pesos mexicanos (MXN).
- Horas en formato de 24 h. Todas las horas que da la aplicación son de la tarde (PM).

## Columnas

| Columna | Significado |
|---|---|
| `pedido` | Número consecutivo del pedido. |
| `ganancias_totales` | Ganancias totales que muestra la aplicación. |
| `total_generado_pedido` | Lo que genera el pedido en sí. |
| `recompensas_pedido` | Lo que da la plataforma (DiDi). |
| `agradecimiento` | Lo que da el cliente, como una propina. |
| `total` | Total que muestra la aplicación. |
| `establecimiento` | Lugar de recolección, tal como lo nombra la aplicación. Puede ser cualquier sitio: restaurante, farmacia, tienda, residencia u otro. |
| `distancia_recoleccion_km` | Distancia hasta la recolección, en kilómetros. |
| `distancia_entrega_km` | Distancia hasta la entrega, en kilómetros. |
| `tiempo_entrega_min` | Tiempo de entrega, en minutos. |
| `fecha` | Fecha de la entrega (AAAA-MM-DD). |
| `hora_inicio` | Hora en que empieza el tiempo de entrega. |
| `hora_fin` | Hora en que termina el tiempo de entrega. |

## Celdas vacías

Si un pedido llega sin desglose, no hubo recompensas de la plataforma ni agradecimiento del cliente: esas celdas quedan vacías y el total generado del pedido es igual al total.

## Casos atípicos

`extras_atipicos.csv`: datos raros que no da la aplicación y que no son normales, pero que pasaron y no se pueden ignorar. Se une con `pedidos.csv` por la columna `pedido`; en los pedidos que no aparecen ahí, esas columnas quedan vacías.

- `propina_efectivo`: propina en efectivo que el cliente dio aparte de la aplicación (pedido 6: 40 pesos).

## Pedidos simultáneos

- Pedidos 10 y 11 (16 dic 2026, desde las 18:03): la plataforma le ofreció a Alex los dos al mismo tiempo y los hizo juntos. Los establecimientos estaban uno seguido del otro, en línea recta, y los clientes también.
- Pedidos 15 y 16 (18 dic 2026, desde las 17:34): los hizo juntos. El 15 es un paquete y el 16 es de Little Caesars (Ensenada Centro).
