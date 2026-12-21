# Reporte de los pedidos 1 a 19 (14, 15, 16, 18 y 19 de diciembre de 2026)

Datos: `pedidos/pedidos.csv` y `pedidos/extras_atipicos.csv`. Se recalcula con `python3 analisis/estadisticas.py`, que también genera `pedidos_derivados.csv`, `resumen_dias.csv` y `linea_tiempo.png`.

Con 19 pedidos en 5 días todo esto es descriptivo: sirve para ver patrones a confirmar, no para concluir.

![Línea de tiempo](linea_tiempo.png)

## Límites de los datos

- **Jornada:** la aplicación no da la hora de conexión ni de desconexión, y no se va a tener. El día se mide del inicio del primer pedido al fin del último. El tiempo entre pedidos es tiempo libre de Alex.
- **Trayectos:** el "tiempo de entrega" cubre todo el pedido: ir al establecimiento, esperar y llevarlo. No se puede separar en tramos.
- **Kilómetros:** son las distancias que da la aplicación (recolección + entrega), no lo recorrido en realidad.

## Totales

| Concepto | MXN | % |
|---|---|---|
| Total generado del pedido (base) | 241.54 | 52 % |
| Recompensas de la plataforma | 85.00 | 18 % |
| Agradecimiento del cliente | 141.99 | 30 % |
| **Total en la aplicación** | **468.53** | 100 % |
| Propina en efectivo (atípica, pedido 6) | 40.00 | aparte |

19 pedidos (17 de comida o tienda y 2 de paquetería), 41.9 km. Promedio por pedido: 24.66 MXN (mediana 18.32), 2.2 km, 25 min.

## Por día

"Repartiendo" es la suma del tiempo de entrega. Los pedidos dobles (10 y 11; 15 y 16) cuentan una sola vez.

| Día | Pedidos | Primer inicio – último fin | Repartiendo | Tiempo libre | Esperas entre pedidos (min) | Total MXN | MXN/h repartiendo |
|---|---|---|---|---|---|---|---|
| Lun 14 | 4 | 12:25–17:19 | 84 min | 210 min | 62, 27, 121 | 77.09 | 55.1 |
| Mar 15 | 2 | 14:58–18:15 | 76 min | 121 min | 121 | 43.18 | 34.1 |
| Mié 16 | 5 | 15:51–18:37 | 108 min | 58 min | 40, 13, 5 | 116.60 | 64.8 |
| Vie 18 | 5 | 14:35–18:05 | 89 min | 121 min | 28, 39, 54 | 97.76 | 65.9 |
| Sáb 19 | 3 | 16:07–18:30 | 46 min | 97 min | 6, 91 | 133.90 | 174.7 |
| **Total** | **19** | | **403 min (6.72 h)** | **607 min** | | **468.53** | **69.8** |

## Contra el salario mínimo 2026

Solo cuenta el tiempo repartiendo. Ensenada está en la Zona Libre de la Frontera Norte: **440.87 MXN diarios**, que con una jornada de 8 h son **55.11 MXN/h** (resto del país: 315.04 diarios, 39.38 MXN/h).

| Día | MXN/h repartiendo | % del mínimo por hora |
|---|---|---|
| Lun 14 | 55.06 | 100 % |
| Mar 15 | 34.09 | 62 % |
| Mar 15, con propina en efectivo | 65.67 | 119 % |
| Mié 16 | 64.78 | 118 % |
| Vie 18 | 65.90 | 120 % |
| Sáb 19 | 174.65 | 317 % |
| **Total** | **69.76** | **127 %** |
| **Total, con propina en efectivo** | 75.71 | 137 % |

- Por el mínimo, esas 6.72 h valen 370.15 MXN. Alex ganó 468.53 con la aplicación (98.38 más) y 508.53 contando la propina en efectivo.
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
| 17 | 19 | Cenaduria Tlaquepaque | 23.66 | 2.0 | 18 | 11.83 | 1.31 |
| 18 | 19 | CHONG EXPRESS | 76.12 | 2.1 | 16 | 36.25 | 4.76 |
| 19 | 19 | CHONG EXPRESS | 34.12 | 1.8 | 14 | 18.96 | 2.44 |

## Lo que se ve en los datos

1. **El pago base entre semana sale de la distancia.** En los 14 pedidos de comida o tienda de lunes a viernes: **base ≈ 7.68 + 1.48 × km**, con correlación 0.98. El tiempo no cuenta.
2. **El sábado la base sube unos 8 MXN.** Los 3 pedidos del sábado 19 pagaron 8.03, 8.19 y 8.03 MXN más de lo que da la fórmula: un aumento casi fijo por pedido. Es un solo sábado, así que hay que confirmarlo con más fines de semana.
3. **Los paquetes pagan unos 4.8 MXN más de base** que la comida entre semana (2 pedidos, sin propina).
4. **Lo que más cambia el resultado son los extras.** Las propinas son el 30 % de lo ganado (8 de 19 pedidos) y las recompensas el 18 % (7 de 19). El pedido 18 juntó 40 de recompensa y 17.15 de propina: 76.12 MXN en 16 min.
5. **El sábado fue el mejor día por hora:** 174.65 MXN por hora repartiendo, casi el triple que entre semana. Lo explican la base más alta, 45 MXN de recompensas y propinas en 2 de 3 pedidos.
6. **CHONG EXPRESS:** 2 pedidos, los dos con propina, 110.24 MXN en total. Little Caesars: 3 pedidos, ninguno con extras, 11.28 MXN de promedio.
7. **Pedidos dobles:** el de 10 y 11 dio 64.15 MXN en 34 min (1.89 MXN/min); el de 15 y 16, 28.29 en 31 min (0.91 MXN/min). Depende de si hay propina.

## Distancia hasta la recolección

| km | Pedidos |
|---|---|
| 0.2 | 5, 10 |
| 0.3 | 2 |
| 0.4 | 14, 15 |
| **0.6** | **1, 6, 7, 8, 12, 13** |
| 0.7 | 4, 19 |
| 0.8 | 17 |
| 0.9 | 18 |
| 1.0 | 3 |
| 1.9 | 9 |
| 2.0 | 16 |
| 2.2 | 11 |

- 0.6 km sigue siendo la distancia más común (6 de 19) y 15 de 19 pedidos estaban a 1 km o menos.
- De las tres recolecciones de más de 1.5 km, dos son el segundo pedido de un doble (11 y 16).

## Horario

Cada pedido cuenta en la hora en que empezó.

| Hora de inicio | Pedidos | Cuáles | MXN | Promedio por pedido |
|---|---|---|---|---|
| 12:00–12:59 | 1 | 1 | 11.14 | 11.14 |
| 13:00–13:59 | 1 | 2 | 23.17 | 23.17 |
| 14:00–14:59 | 3 | 3, 5, 12 | 36.52 | 12.17 |
| 15:00–15:59 | 2 | 7, 13 | 67.38 | 33.69 |
| 16:00–16:59 | 4 | 4, 14, 17, 18 | **146.36** | **36.59** |
| **17:00–17:59** | **5** | 6, 8, 9, 15, 16 | 85.69 | 17.14 |
| 18:00–18:59 | 3 | 10, 11, 19 | 98.27 | 32.76 |

- La hora con más pedidos es de 17:00 a 17:59 (5), y es la más constante: hubo pedidos ahí 4 de los 5 días. La que más dinero dio es de 16:00 a 16:59, por el pedido 18 (76.12).
- De 16:00 a 18:59 salieron 12 de los 19 pedidos.
- De 15:00 a 18:40 salieron 14 de los 19 pedidos y el 85 % del dinero.
- Ningún pedido empezó después de las 18:17 ni terminó después de las 18:37. Como no hay datos de conexión, no se sabe si después no hay pedidos o si Alex ya no estaba conectado.
- Sugerencia a confirmar: empezar hacia las 15:00, trabajar los sábados y probar algún día quedarse después de las 19:00.

## Calidad de los datos

En 11 de 19 pedidos el tiempo de entrega de la aplicación es 1 minuto mayor que la diferencia entre la hora de inicio y la de fin. Lo más probable es que la aplicación cuente los segundos y muestre las horas redondeadas.
