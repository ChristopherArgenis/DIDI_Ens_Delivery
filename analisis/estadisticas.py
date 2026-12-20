"""Estadísticas descriptivas de los pedidos de Alex.

Uso: python3 analisis/estadisticas.py
Lee pedidos/pedidos.csv y pedidos/extras_atipicos.csv, y escribe en analisis/:
- pedidos_derivados.csv: columnas calculadas por pedido.
- resumen_dias.csv: actividad por día.
- linea_tiempo.png: pedidos de cada día en el tiempo.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
SALIDA = RAIZ / "analisis"

p = pd.read_csv(RAIZ / "pedidos" / "pedidos.csv")
extras = pd.read_csv(RAIZ / "pedidos" / "extras_atipicos.csv")
p = p.merge(extras, on="pedido", how="left")

for c in ["recompensas_pedido", "agradecimiento", "propina_efectivo"]:
    p[c] = p[c].fillna(0)

p["inicio"] = pd.to_datetime(p["fecha"] + " " + p["hora_inicio"])
p["fin"] = pd.to_datetime(p["fecha"] + " " + p["hora_fin"])
p["min_reloj"] = (p["fin"] - p["inicio"]).dt.total_seconds() / 60
p["dif_min_app_vs_reloj"] = p["tiempo_entrega_min"] - p["min_reloj"]
p["km_total"] = p["distancia_recoleccion_km"] + p["distancia_entrega_km"]
p["mxn_por_km"] = p["total"] / p["km_total"]
p["mxn_por_min"] = p["total"] / p["tiempo_entrega_min"]
p["min_por_km"] = p["tiempo_entrega_min"] / p["km_total"]
p["pct_base"] = 100 * p["total_generado_pedido"] / p["total"]
p["pct_recompensa"] = 100 * p["recompensas_pedido"] / p["total"]
p["pct_agradecimiento"] = 100 * p["agradecimiento"] / p["total"]
p["marca"] = p["establecimiento"].str.replace(r"\s*\(.*\)$", "", regex=True).str.replace(r"-.*$", "", regex=True).str.strip()
p["tipo"] = p["establecimiento"].eq("Paquete").map({True: "paquete", False: "comida/tienda"})
p["hora_del_dia"] = p["inicio"].dt.hour
p["dia_semana"] = p["inicio"].dt.day_name()

dias = []
for fecha, g in p.sort_values("inicio").groupby("fecha"):
    # Tiempo ocupado: unión de intervalos (los simultáneos no se cuentan dos veces).
    ocupado, esperas, fin_prev = 0.0, [], None
    ini_actual = fin_actual = None
    for _, r in g.iterrows():
        if fin_actual is None or r["inicio"] > fin_actual:
            if fin_actual is not None:
                ocupado += (fin_actual - ini_actual).total_seconds() / 60
                esperas.append((r["inicio"] - fin_actual).total_seconds() / 60)
            ini_actual, fin_actual = r["inicio"], r["fin"]
        else:
            fin_actual = max(fin_actual, r["fin"])
    ocupado += (fin_actual - ini_actual).total_seconds() / 60
    lapso = (g["fin"].max() - g["inicio"].min()).total_seconds() / 60
    total = g["total"].sum()
    dias.append({
        "fecha": fecha,
        "pedidos": len(g),
        "primer_inicio": g["inicio"].min().strftime("%H:%M"),
        "ultimo_fin": g["fin"].max().strftime("%H:%M"),
        "lapso_min": lapso,
        "ocupado_min": ocupado,
        "espera_min": lapso - ocupado,
        "esperas_entre_pedidos_min": ", ".join(f"{e:.0f}" for e in esperas),
        "pct_ocupado": 100 * ocupado / lapso,
        "km": g["km_total"].sum(),
        "total_mxn": total,
        "agradecimiento_mxn": g["agradecimiento"].sum(),
        "recompensas_mxn": g["recompensas_pedido"].sum(),
        "mxn_por_hora_ocupado": total / ocupado * 60,
        "mxn_por_hora_lapso": total / lapso * 60,
    })
d = pd.DataFrame(dias)

p.drop(columns=["inicio", "fin"]).round(2).to_csv(SALIDA / "pedidos_derivados.csv", index=False)
d.round(2).to_csv(SALIDA / "resumen_dias.csv", index=False)

fig, ax = plt.subplots(figsize=(10, 3.2), dpi=150)
fechas = sorted(p["fecha"].unique())
for i, f in enumerate(fechas):
    g = p[p["fecha"] == f].sort_values("inicio")
    for j, (_, r) in enumerate(g.iterrows()):
        x0 = r["inicio"].hour + r["inicio"].minute / 60
        x1 = r["fin"].hour + r["fin"].minute / 60
        dy = 0.18 if (g["inicio"] == r["inicio"]).sum() > 1 and j % 2 else 0
        ax.barh(i + dy, x1 - x0, left=x0, height=0.3, color="#2a6f97")
        ax.text(x0, i + dy + 0.22, str(r["pedido"]), fontsize=7)
ax.set_yticks(range(len(fechas)), fechas)
ax.set_xlabel("Hora del día")
ax.set_title("Pedidos de Alex por día (barras = tiempo de entrega)")
ax.invert_yaxis()
ax.grid(axis="x", alpha=0.3)
fig.tight_layout()
fig.savefig(SALIDA / "linea_tiempo.png")

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 50)
print(p[["pedido", "fecha", "marca", "total", "km_total", "tiempo_entrega_min", "min_reloj",
         "mxn_por_km", "mxn_por_min", "min_por_km", "pct_base", "pct_recompensa", "pct_agradecimiento"]].round(2))
print(d.round(1).T)
print("\nTotales:", p["total"].sum().round(2), "MXN;", p["km_total"].sum().round(1), "km")
print("Medias:\n", p[["total", "total_generado_pedido", "km_total", "tiempo_entrega_min", "mxn_por_km", "mxn_por_min", "min_por_km"]].describe().round(2))
print("Correlaciones (Pearson):\n", p[["total_generado_pedido", "km_total", "distancia_recoleccion_km", "distancia_entrega_km", "tiempo_entrega_min", "total"]].corr().round(2))
print("Pedidos con agradecimiento:", (p["agradecimiento"] > 0).sum(), "| con recompensa:", (p["recompensas_pedido"] > 0).sum())
print(p.groupby("marca")["total"].agg(["count", "sum", "mean"]).round(2))
import numpy as np
# Fórmula del pago base: comida/tienda entre semana; luego cuánto se aparta cada grupo.
p["sabado"] = p["dia_semana"].eq("Saturday")
ref = p[(p["tipo"] == "comida/tienda") & ~p["sabado"]]
b = np.polyfit(ref["km_total"], ref["total_generado_pedido"], 1)
print("Comida entre semana (%d): base = %.2f + %.2f * km, r = %.2f" % (len(ref), b[1], b[0], ref["km_total"].corr(ref["total_generado_pedido"])))
p["base_sobre_formula"] = p["total_generado_pedido"] - (b[1] + b[0] * p["km_total"])
print(p.groupby(["tipo", "sabado"])["base_sobre_formula"].agg(["count", "mean"]).round(2))
print(p.groupby(p["hora_inicio"].str[:2])["total"].agg(["count", "sum"]))

p.drop(columns=["inicio", "fin"]).round(2).to_csv(SALIDA / "pedidos_derivados.csv", index=False)
