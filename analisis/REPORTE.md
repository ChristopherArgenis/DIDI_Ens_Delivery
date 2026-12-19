# Reporte de los pedidos 1 a 11 (14 al 16 de diciembre de 2026)

Datos: `pedidos/pedidos.csv` y `pedidos/extras_atipicos.csv`. Se recalcula con `python3 analisis/estadisticas.py`, que también genera `pedidos_derivados.csv`, `resumen_dias.csv` y `linea_tiempo.png`.

Con 11 pedidos todo esto es descriptivo: sirve para ver patrones a confirmar, no para concluir.

![Línea de tiempo](linea_tiempo.png)

## Límites de los datos

- **Tiempo conectado:** la aplicación no da la hora de conexión ni de desconexión. Lo único medible es el lapso entre el inicio del primer pedido y el fin del último. El tiempo antes del primer pedido y después del último no se conoce.
- **Trayectos:** el "tiempo de entrega" cubre todo el pedido: ir al establecimiento, esperar la comida y llevarla. No se puede separar en tramos.
- **Kilómetros:** son las distancias que da la aplicación (recolección + entrega), no lo recorrido en realidad.

## Totales

| Concepto | MXN | % |
|---|---|---|
| Total generado del pedido (base) | 123.78 | 52 % |
| Recompensas de la plataforma | 40.00 | 17 % |
| Agradecimiento del cliente | 73.09 | 31 % |
| **Total en la aplicación** | **236.87** | 100 % |
| Propina en efectivo (atípica, pedido 6) | 40.00 | aparte |

26.6 km en total, 11 pedidos. Promedio por pedido: 21.53 MXN (mediana 18.32), 2.4 km, 27.6 min.

## Por día: ocupado contra esperando

"Ocupado" es la suma del tiempo de entrega; los pedidos 10 y 11, simultáneos, cuentan una sola vez (de 18:03 a 18:37). "Esperando" es el resto del lapso.

| Día | Pedidos | Lapso | Ocupado | Esperando | Esperas entre pedidos (min) | % ocupado | Total MXN | MXN/h ocupado | MXN/h del lapso |
|---|---|---|---|---|---|---|---|---|---|
| 14 dic | 4 | 12:25–17:19 (294 min) | 84 min | 210 min | 62, 27, 121 | 29 % | 77.09 | 55.1 | 15.7 |
| 15 dic | 2 | 14:58–18:15 (197 min) | 76 min | 121 min | 121 | 39 % | 43.18 | 34.1 | 13.2 |
| 16 dic | 5 | 15:51–18:37 (166 min) | 108 min | 58 min | 40, 13, 5 | 65 % | 116.60 | 64.8 | 42.1 |
| **Total** | 11 | 657 min | 268 min | 389 min | | 41 % | 236.87 | 53.0 | 21.6 |

- El 16 fue el mejor día por mucho: más pedidos en menos tiempo, esperas cortas y el doble pedido.
- Casi 6 de cada 10 minutos del lapso fueron de espera. Las esperas largas (121 min, dos veces) fueron a media tarde: 14:51–16:52 el 14 y 15:44–17:45 el 15.
- De las 17:00 a las 18:40 hubo pedidos los tres días, con esperas cortas. Es la franja más constante en esta muestra.

## Por pedido

| Pedido | Establecimiento | Total | km | Min | MXN/km | MXN/min | Min/km |
|---|---|---|---|---|---|---|---|
| 1 | Little Caesars | 11.14 | 2.2 | 29 | 5.06 | 0.38 | 13.2 |
| 2 | Easy Wraps | 23.17 | 0.7 | 12 | 33.10 | 1.93 | 17.1 |
| 3 | Subway | 11.09 | 2.4 | 18 | 4.62 | 0.62 | 7.5 |
| 4 | Farmacias Benavides | 31.69 | 3.2 | 28 | 9.90 | 1.13 | 8.8 |
| 5 | McDonald's | 15.26 | 1.7 | 46 | 8.98 | 0.33 | 27.1 |
| 6 | KFC | 27.92 | 1.6 | 30 | 17.45 | 0.93 | 18.8 |
| 7 | KFC | 22.97 | 2.2 | 38 | 10.44 | 0.60 | 17.3 |
| 8 | McDonald's | 11.16 | 2.3 | 21 | 4.85 | 0.53 | 9.1 |
| 9 | Demasiada Pasta | 18.32 | 3.1 | 17 | 5.91 | 1.08 | 5.5 |
| 10 | Easy Wraps | 18.31 | 3.5 | 29 | 5.23 | 0.63 | 8.3 |
| 11 | Burger King | 45.84 | 3.7 | 35 | 12.39 | 1.31 | 9.5 |

## Lo que se ve en los datos

1. **El pago base casi solo depende de la distancia.** Entre el total generado del pedido y los km totales la correlación es 0.97. Ajuste lineal: **base ≈ 7.80 + 1.43 × km**. Todos los pedidos pagaron de base entre 8.77 y 13.31. El pago base no depende del tiempo (correlación 0.20): un pedido lento paga lo mismo que uno rápido.
2. **Lo que cambia el resultado son los extras.** La base varía poco (desviación de 1.32 MXN); el total varía mucho (10.60). Las propinas son el 31 % de lo ganado y salen en 5 de 11 pedidos. Las recompensas, en otros 5. Solo el pedido 11 tuvo las dos.
3. **Pedidos sin extras: unos 11 MXN.** Los pedidos 1, 3 y 8 se quedaron en 11.09–11.16.
4. **El tiempo es lo que más pesa en el rendimiento.** Hay pedidos de 0.33 MXN/min (el 5: 46 min por 1.7 km) y de 1.93 MXN/min (el 2: 12 min). El 5 y el 7 tardaron más de 17 min por km, posiblemente por esperar en el establecimiento. Esto no se puede confirmar con los datos que da la aplicación.
5. **Los pedidos dobles rinden.** Los pedidos 10 y 11 juntos dieron 64.15 MXN en 34 min, es decir 1.89 MXN/min, el mejor rendimiento de la muestra.
6. **Establecimientos repetidos:** KFC (Ensenada 810) dos veces, con propina las dos (27.92 y 22.97). Easy Wraps dos veces, en sucursales distintas. McDonald's dos veces, en sucursales distintas, sin propina las dos.

## Calidad de los datos

En 7 de 11 pedidos (2, 3, 4, 7, 8, 10 y 11), el tiempo de entrega que da la aplicación es 1 minuto mayor que la diferencia entre las horas de inicio y fin. Lo más probable es que la aplicación cuente los segundos y muestre las horas redondeadas. Se guardan los dos datos tal como vienen.

## Para sugerirle a Alex (a confirmar con más datos)

- Conectarse sobre todo de 17:00 a 18:40, que es donde menos esperó.
- Aceptar pedidos dobles cuando los establecimientos y los clientes queden en línea.
- Mientras más pedidos haya, más se podrá medir: qué establecimientos hacen esperar, a qué hora salen las recompensas y dónde hay más propinas.

## Datos que ayudarían

- Hora de conexión y de desconexión de cada día, para medir el tiempo conectado real.
- Zona o colonia de entrega, para usar el mapa de `mapa_ensenada/`.
- Pedidos que se rechazaron, si la aplicación los muestra.

## Contra el salario mínimo 2026

Ensenada está en la Zona Libre de la Frontera Norte (ZLFN). Salario mínimo 2026: **440.87 MXN diarios** en la ZLFN y 315.04 en el resto del país. Por hora se toma una jornada de 8 h: 55.11 MXN/h (ZLFN) y 39.38 MXN/h (general).

| Medida de Alex (14–16 dic) | MXN/h | % del mínimo ZLFN por hora |
|---|---|---|
| Por hora del lapso (10.95 h), solo aplicación | 21.63 | 39 % |
| Por hora del lapso, con la propina en efectivo | 25.28 | 46 % |
| Por hora ocupada (4.47 h), solo aplicación | 53.03 | 96 % |
| Por hora ocupada, con la propina en efectivo | 61.99 | 112 % |

- Por día: 77.09, 43.18 y 116.60 MXN, contra 440.87 del mínimo diario (17 %, 10 % y 26 %). Los tres días juntos (236.87) son el 18 % de tres días de salario mínimo (1,322.61).
- Al ritmo del lapso, llegar a 440.87 en un día tomaría unas 20 h. Al ritmo de las horas ocupadas, unas 8.3 h de entregas continuas.
- Son ingresos brutos: no se descuentan gasolina, desgaste del vehículo ni datos del celular, y no incluyen prestaciones. El tiempo conectado real es mayor que el lapso, así que el pago real por hora es menor que el de la tabla.

Fuentes: [Expansión](https://expansion.mx/economia/2026/01/05/salario-minimo-2026), [EY](https://www.ey.com/content/dam/ey-unified-site/ey-com/es-mx/technical/tax/documents/ey-law-flash-incremento-salarios-minimos-2026.pdf), [IDC](https://idconline.mx/laboral/2025/12/09/ya-es-oficial-el-monto-de-los-salarios-minimos-del-2026).
