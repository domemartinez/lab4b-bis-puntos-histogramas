from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

matplotlib.use("Agg")

SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


ventas = pd.read_csv("data/ventas_express.csv")

print("==== Forma y tipos ===")
print(ventas.shape)
print(ventas.dtypes)
print("=== Faltantes ===")
print(ventas.isna().sum())
print("=== Primeras filas =====")
print(ventas.head())
print("=== Cobertura ===")
print("Por tienda:\n", ventas["tienda"].value_counts())
print("Por tipo_dia:\n", ventas["tipo_dia"].value_counts())

# A. Tablas resumen (incluye std como pide la rúbrica)
resumen_tienda = (
    ventas.groupby("tienda")["ventas"]
    .agg(["count", "mean", "median", "std", "min", "max"])
    .sort_values("median", ascending=False)
    .round(1)
)

resumen_tipo = (
    ventas.groupby("tipo_dia")["ventas"]
    .agg(["count", "mean", "median", "std", "min", "max"])
    .sort_values("median", ascending=False)
    .round(1)
)

print("=== Resumenes por tienda ====")
print(resumen_tienda)
print("===== Resumen por Tipo de dia ====")
print(resumen_tipo)
print("==== Global ===")
print(ventas["ventas"].describe().round(1))

# B. Grafico de Puntos
# orden por medianas - para facilitar la comparacion
orden = (
    ventas.groupby("tienda")["ventas"]
    .median()
    .sort_values(ascending=False)
    .index.tolist()
)

posicion = {tienda: i for i, tienda in enumerate(orden)}
print(posicion)
x = ventas["tienda"].map(posicion).to_numpy(dtype=float)

# jitter reproducible
rng = np.random.default_rng(7)
jitter = rng.uniform(-0.16, 0.16, size=len(ventas))

# Puntos por tienda (con mediana marcada)
fig, ax = plt.subplots(figsize=(7, 4))
ax.scatter(
    x + jitter,
    ventas["ventas"],
    s=30,
    color="#4582D9",
    alpha=0.65,
    edgecolor="white",
    linewidth=0.4,
)
for i, tienda in enumerate(orden):
    med = ventas.loc[ventas["tienda"] == tienda, "ventas"].median()
    ax.hlines(med, i - 0.28, i + 0.28, colors="#8a6d1f", linewidth=2.4)
ax.set_xticks(range(len(orden)))
ax.set_xticklabels(orden)
ax.set_ylim(0, 4000)
ax.set_title("Ventas diarias por tienda - piloto express (30 dias)")
ax.set_xlabel("Tienda")
ax.set_ylabel("Ventas diarias (USD)")
ax.legend(
    handles=[
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#4582D9", alpha=0.65, markersize=7, label="Día"),
        Line2D([0], [0], color="#8a6d1f", lw=2.4, label="Mediana"),
    ],
    loc="upper right",
)
guardar(fig, "puntos_ventas_tienda")

# Los mismos puntos coloreados por tipo de dia (2 grupos)
colores = ventas["tipo_dia"].map({"Laborable": "#6771C7", "Fin de semana": "#3FDE2F"})
fig, ax = plt.subplots(figsize=(7, 4))
ax.scatter(
    x + jitter,
    ventas["ventas"],
    s=30,
    c=colores,
    alpha=0.65,
    edgecolor="white",
    linewidth=0.4,
)
ax.set_xticks(range(len(orden)))
ax.set_xticklabels(orden)
ax.set_ylim(0, 4000)
ax.set_title("Ventas diarias por tienda y tipo de día")
ax.set_xlabel("Tienda")
ax.set_ylabel("Ventas diarias (USD)")
ax.legend(
    handles=[
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#6771C7", markersize=7, label="Laborable"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="#3FDE2F", markersize=7, label="Fin de semana"),
    ],
    title="Tipo de día",
    loc="upper right",
)
guardar(fig, "puntos_ventas_tipo_dia")

# C. Histogramas (10, 20 y 40 con mismos límites; 20 con media y mediana)
valores = ventas["ventas"]
limites = (valores.min(), valores.max())
media, mediana = valores.mean(), valores.median()

for bins, nombre in [(10, "hist_bins10"), (20, "hist_bins20"), (40, "hist_bins40")]:
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(valores, bins=bins, range=limites, color="#6771C7", edgecolor="white")
    if bins == 20:
        ax.axvline(media, color="#872116", linewidth=1.8, label=f"Media: {media:,.0f} USD")
        ax.axvline(mediana, color="#C4DE5B", linewidth=1.8, linestyle="--", label=f"Mediana: {mediana:,.0f} USD")
        ax.legend(loc="upper right")
    ax.set_title(f"Distribucion de ventas diarias ({bins} intervalos)")
    ax.set_xlabel("Ventas diarias en USD")
    ax.set_ylabel("Dias")
    ax.set_xlim(0, 4000)
    guardar(fig, nombre)

# El histograma se separa por tipo de dia
fig, axes = plt.subplots(1, 2, figsize=(9, 4), sharex=True, sharey=True)
for ax, grupo, color in zip(axes, ["Laborable", "Fin de semana"], ["#6771C7", "#3FDE2F"]):
    datos = ventas.loc[ventas["tipo_dia"] == grupo, "ventas"]
    ax.hist(datos, bins=20, range=limites, color=color, edgecolor="white")
    ax.axvline(datos.median(), color="black", linewidth=1.2, linestyle="--", label=f"Mediana: {datos.median():,.0f}")
    ax.set_title(f"{grupo} (n = {len(datos)})")
    ax.set_xlabel("Ventas diarias (USD)")
    ax.legend(loc="upper right")
axes[0].set_ylabel("Dias")
axes[0].set_xlim(0, 4000)
axes[0].set_ylim(0, 30)
fig.suptitle("Ventas diarias por tipo de dia (20 intervalos)", fontsize=12)
guardar(fig, "hist_por_tipo_dia")

# D. Verificación de conteos y atípicos
for b in (10, 20, 40):
    counts, _ = np.histogram(valores, bins=b, range=limites)
    print(f"Bins {b}: zeros={(counts == 0).sum()}, max={counts.max()}, counts={counts.tolist()}")

print("\n=== Mínimo / Máximo / Laborable más alto ===")
print(ventas.loc[[valores.idxmin(), valores.idxmax()]][["fecha", "tienda", "tipo_dia", "ventas"]])
lab_max = ventas[ventas["tipo_dia"] == "Laborable"]["ventas"].idxmax()
print(ventas.loc[[lab_max]][["fecha", "tienda", "tipo_dia", "ventas"]])