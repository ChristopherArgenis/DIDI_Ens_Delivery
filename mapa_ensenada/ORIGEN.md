# Origen

Copiado del repositorio `ChristopherArgenis/Buses_Ensenada` (carpeta `osm/`, commit d5f3f28).
Datos © colaboradores de OpenStreetMap, licencia ODbL.

## ubicaciones.csv

Direcciones de los establecimientos de cada pedido, dictadas por el usuario. Se une con `pedidos/pedidos.csv` por la columna `pedido`.

- "Nuevo Ensenada" y "Nueva Ensenada" son la misma colonia, solo nombrada distinto; se guarda como la da el usuario. Sus códigos postales (22880 y 22800) son correctos los dos.
- Los nombres de calles en `ubicaciones.csv` se escriben como aparecen en `calles_ensenada.json` (decisión del usuario), para poder ubicarlos en el mapa.
- Columna `esquina`: otras calles a las que da el establecimiento además de `calle`. El pedido 5 (McDonald's Reforma) da a tres calles: el frente a Avenida Reforma, un lado a Avenida Diamante y la parte trasera a Boulevard Ramírez Méndez.
- Pedido 6 (KFC Ensenada 810): el usuario lo ubica como "el KFC de la Reforma", donde empieza el centro. Por eso se usa la calle larga del mapa, `Av. Juárez`, que llega hasta Avenida Reforma, y no el tramo corto `Avenida Juárez`.
