# Reporte de los pedidos 1 a 16 (14, 15, 16 y 18 de diciembre de 2026)

Datos: `pedidos/pedidos.csv` y `pedidos/extras_atipicos.csv`. Se recalcula con `python3 analisis/estadisticas.py`, que también genera `pedidos_derivados.csv`, `resumen_dias.csv` y `linea_tiempo.png`.

Con 16 pedidos en 4 días todo esto es descriptivo: sirve para ver patrones a confirmar, no para concluir.

![Línea de tiempo](linea_tiempo.png)

## Límites de los datos

- **Jornada:** la aplicación no da la hora de conexión ni de desconexión, y no se va a tener. El día se mide del inicio del primer pedido al fin del último. El tiempo entre pedidos es tiempo libre de Alex.
- **Trayectos:** el "tiempo de entrega" cubre todo el pedido: ir al establecimiento, esperar y llevarlo. No se puede separar en tramos.
- **Kilómetros:** son las distancias que da la aplicación (recolección + entrega), no lo recorrido en realidad.

## Totales

| Concepto | MXN | % |
|---|---|---|
| Total generado del pedido (base) | 185.54 | 55 % |
| Recompensas de la plataforma | 40.00 | 12 % |
| Agradecimiento del cliente | 109.09 | 33 % |
| **Total en la aplicación** | **334.63** | 100 % |
| Propina en efectivo (atípica, pedido 6) | 40.00 | aparte |

16 pedidos (14 de comida o tienda y 2 de paquetería), 36.0 km. Promedio por pedido: 20.91 MXN (mediana 17.04), 2.3 km, 26 min.

## Por día

"Repartiendo" es la suma del tiempo de entrega. Los pedidos dobles (10 y 11; 15 y 16) cuentan una sola vez.

| Día | Pedidos | Primer inicio – último fin | Repartiendo | Tiempo libre | Esperas entre pedidos (min) | Total MXN | MXN/h repartiendo |
|---|---|---|---|---|---|---|---|
| 14 dic | 4 | 12:25–17:19 | 84 min | 210 min | 62, 27, 121 | 77.09 | 55.1 |
| 15 dic | 2 | 14:58–18:15 | 76 min | 121 min | 121 | 43.18 | 34.1 |
| 16 dic | 5 | 15:51–18:37 | 108 min | 58 min | 40, 13, 5 | 116.60 | 64.8 |
| 18 dic | 5 | 14:35–18:05 | 89 min | 121 min | 28, 39, 54 | 97.76 | 65.9 |
| **Total** | **16** | | **357 min (5.95 h)** | **510 min** | | **334.63** | **56.2** |

## Contra el salario mínimo 2026

Solo cuenta el tiempo repartiendo. Ensenada está en la Zona Libre de la Frontera Norte: **440.87 MXN diarios**, que con una jornada de 8 h son **55.11 MXN/h** (resto del país: 315.04 diarios, 39.38 MXN/h).

| Día | MXN/h repartiendo | % del mínimo por hora |
|---|---|---|
| 14 dic | 55.06 | 100 % |
| 15 dic | 34.09 | 62 % |
| 15 dic, con propina en efectivo | 65.67 | 119 % |
| 16 dic | 64.78 | 118 % |
| 18 dic | 65.90 | 120 % |
| **Total** | **56.24** | **102 %** |
| **Total, con propina en efectivo** | 62.96 | 114 % |

- Por el mínimo, esas 5.95 h valen 327.90 MXN. Alex ganó 334.63 con la aplicación (6.73 más) y 374.63 contando la propina en efectivo.
- Son ingresos brutos: no se descuentan gasolina, desgaste del vehículo ni datos del celular, y no incluyen prestaciones.

Fuentes: [Expansión](https://expansion.mx/economia/2026/01/05/salario-minimo-2026), [EY](https://www.ey.com/content/dam/ey-unified-site/ey-com/es-mx/technical/tax/documents/ey-law-flash-incremento-salarios-minimos-2026.pdf), [IDC](https://idconline.mx/laboral/2025/12/09/ya-es-oficial-el-monto-de-los-salarios-minimos-del-2026).

## Por pedido

| Pedido | Fecha | Establecimiento | Total | km | Min | MXN/km | MXN/min |
|---|---|---|---|---|---|---|---|
| 1 | 14 | Little Caesars | 11.14 | 2.2 | 29 | 5.06 | 0.38 |
| 2 | 14 | Easy Wraps | 23.17 | 0.7 | 12 | 33.10 | 1.93 |
| 3 | 14 | Subway | 11.09 | 2.4 | 18 | 4.62 | 0.62 |
| 4 | 14 | Farmacias Benavides | 31.69 | 3.2 | 28 | 9.90 | 1.13 |
| 5 | 15 | McDonald's | 15.26 | 1.7 | 46 | 8.98 | 0.33 |
| 6 | 15 | KFC | 27.92 | 1.6 | 30 | 17.45 | 0.93 |
| 7 | 16 | KFC | 22.97 | 2.2 | 38 | 10.44 | 0.60 |
| 8 | 16 | McDonald's | 11.16 | 2.3 | 21 | 4.85 | 0.53 |
| 9 | 16 | Demasiada Pasta | 18.32 | 3.1 | 17 | 5.91 | 1.08 |
| 10 | 16 | Easy Wraps | 18.31 | 3.5 | 29 | 5.23 | 0.63 |
| 11 | 16 | Burger King | 45.84 | 3.7 | 35 | 12.39 | 1.31 |
| 12 | 18 | Little Caesars | 10.17 | 1.6 | 13 | 6.36 | 0.78 |
| 13 | 18 | McDonald's | 44.41 | 0.7 | 22 | 66.78 | 2.02 |
| 14 | 18 | Paquete | 14.89 | 1.6 | 24 | 9.31 | 0.62 |
| 15 | 18 | Paquete | 15.77 | 2.3 | 26 | 6.86 | 0.61 |
| 16 | 18 | Little Caesars | 12.52 | 3.2 | 32 | 3.91 | 0.39 |

## Lo que se ve en los datos

1. **El pago base de comida y tienda sale de la distancia.** En los 14 pedidos de comida o tienda: **base ≈ 7.68 + 1.48 × km**, con correlación 0.98. Los pedidos nuevos 12, 13 y 16 caen justo en la fórmula. El tiempo no cuenta: un pedido lento paga lo mismo que uno rápido.
2. **Los paquetes pagan más de base.** Los pedidos 14 y 15 pagaron 14.89 y 15.77, unos 4.8 MXN más de lo que daría la fórmula de comida con la misma distancia. Son solo 2 pedidos, pero la diferencia es clara. A cambio, no tuvieron propina.
3. **Lo que cambia el resultado son los extras.** Las propinas son el 33 % de lo ganado y salieron en 6 de 16 pedidos. Las recompensas, en 5 de 16, y ninguna el 18.
4. **Pedidos sin extras: de 10 a 16 MXN.** Hubo 7 así (1, 3, 8, 12, 14, 15 y 16).
5. **Las propinas grandes son raras pero pesan mucho.** Solo los pedidos 11 (27.70) y 13 (36.00) suman el 58 % de todas las propinas. El 13 fue a 65 m del McDonald's y dejó 44.41: el mejor MXN/min de la muestra (2.02).
6. **El rendimiento por minuto varía mucho:** de 0.33 MXN/min (pedido 5, 46 min por 1.7 km) a 2.02 (pedido 13).
7. **Pedidos dobles:** el de 10 y 11 dio 64.15 MXN en 34 min (1.89 MXN/min). El de 15 y 16 dio 28.29 en 31 min (0.91 MXN/min). El doble no siempre rinde: depende de si hay propina.

## Distancia hasta la recolección

| km | Pedidos |
|---|---|
| 0.2 | 5, 10 |
| 0.3 | 2 |
| 0.4 | 14, 15 |
| **0.6** | **1, 6, 7, 8, 12, 13** |
| 0.7 | 4 |
| 1.0 | 3 |
| 1.9 | 9 |
| 2.0 | 16 |
| 2.2 | 11 |

- 0.6 km es la distancia más común (6 de 16) y 12 de 16 pedidos estaban a 1 km o menos.
- De las tres recolecciones de más de 1.5 km, dos son el segundo pedido de un doble (11 y 16). La aplicación parece medir la distancia desde donde estaba Alex, no desde la primera recolección.
- La distancia de recolección casi no tiene relación con el tiempo (0.03) ni con el total (0.24).

## Horario

| Hora de inicio | Pedidos | MXN |
|---|---|---|
| 12:00–14:59 | 5 | 70.83 |
| 15:00–16:59 | 4 | 113.96 |
| 17:00–18:59 | 7 | 149.84 |

- De 15:00 a 18:40 salieron 11 de los 16 pedidos y el 79 % del dinero.
- Ningún pedido empezó después de las 18:03 ni terminó después de las 18:37. Como no hay datos de conexión, no se sabe si después no hay pedidos o si Alex ya no estaba conectado.
- Sugerencia a confirmar: empezar hacia las 15:00 y probar algún día quedarse después de las 19:00.

## Calidad de los datos

En 9 de 16 pedidos el tiempo de entrega de la aplicación es 1 minuto mayor que la diferencia entre la hora de inicio y la de fin. Lo más probable es que la aplicación cuente los segundos y muestre las horas redondeadas.
