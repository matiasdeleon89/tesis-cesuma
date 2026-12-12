"""Utilidades compartidas por los notebooks de la tesis.

Rutas, fechas de corte, lista de predictores, métricas, pruebas estadísticas
y estilo de figuras. Todo lo que se repite entre notebooks vive aquí para que
los modelos se evalúen exactamente bajo las mismas condiciones.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

# --------------------------------------------------------------------------
# Rutas
# --------------------------------------------------------------------------
RAIZ = Path(__file__).resolve().parents[1]
RAW = RAIZ / "datos" / "raw"
PROC = RAIZ / "datos" / "procesados"
RES = RAIZ / "resultados"
for _p in (PROC, RES):
    _p.mkdir(parents=True, exist_ok=True)

SEMILLA = 2026

# --------------------------------------------------------------------------
# Período y división cronológica (Capítulo 3, apartado 3.5)
# --------------------------------------------------------------------------
INICIO = pd.Timestamp("2023-01-01")
CORTE = pd.Timestamp("2026-11-30")  # último mes completo disponible
FIN_TRAIN = pd.Timestamp("2024-12-31")
FIN_VALID = pd.Timestamp("2025-12-31")

# --------------------------------------------------------------------------
# Predictores (idénticos para los cuatro modelos)
# --------------------------------------------------------------------------
REZAGOS = [1, 7, 14, 28]
VENTANAS = [7, 14, 28]
NUMERICAS = [f"lag_{k}" for k in REZAGOS] + [f"media_{w}" for w in VENTANAS]
DIAS = ["lun", "mar", "mie", "jue", "vie", "sab", "dom"]
DUMMIES_DIA = [f"dia_{d}" for d in DIAS[1:]]          # referencia: lunes
DUMMIES_MES = [f"mes_{m:02d}" for m in range(2, 13)]   # referencia: enero
PREDICTORES = NUMERICAS + DUMMIES_DIA + DUMMIES_MES + ["feriado"]

# Grupos para la importancia de variables (las dummies se permutan juntas)
GRUPOS = {**{c: [c] for c in NUMERICAS},
          "dia_semana": DUMMIES_DIA, "mes": DUMMIES_MES, "feriado": ["feriado"]}

NOMBRES_MODELOS = {
    "baseline": "Baseline estacional",
    "conteo": "Regresión de conteo",
    "rf": "Random forest",
    "gb": "Gradient boosting",
}


def cargar_panel() -> pd.DataFrame:
    """Panel circuito-día con predictores (generado en el notebook 03)."""
    return pd.read_parquet(PROC / "panel_circuito_dia.parquet")


def particiones(panel: pd.DataFrame):
    """Devuelve (train, valid, test, train_valid) respetando el orden temporal."""
    f = panel["fecha"]
    train = panel[f <= FIN_TRAIN]
    valid = panel[(f > FIN_TRAIN) & (f <= FIN_VALID)]
    test = panel[(f > FIN_VALID) & (f <= CORTE)]
    train_valid = panel[f <= FIN_VALID]
    return train, valid, test, train_valid


# --------------------------------------------------------------------------
# Métricas
# --------------------------------------------------------------------------
def mae(y, yhat) -> float:
    return float(np.mean(np.abs(np.asarray(y) - np.asarray(yhat))))


def rmse(y, yhat) -> float:
    return float(np.sqrt(np.mean((np.asarray(y) - np.asarray(yhat)) ** 2)))


def resumen_metricas(y, yhat) -> dict:
    return {"MAE": mae(y, yhat), "RMSE": rmse(y, yhat),
            "media_obs": float(np.mean(y)), "media_pred": float(np.mean(yhat))}


# --------------------------------------------------------------------------
# Pruebas estadísticas
# --------------------------------------------------------------------------
def wilcoxon_unilateral(err_a, err_b) -> dict:
    """H1: los errores absolutos de A son menores que los de B.

    Prueba de rangos con signo de Wilcoxon (aproximación normal, se descartan
    las diferencias nulas). Devuelve el estadístico Z, el p unilateral, el
    número efectivo de pares y el tamaño del efecto r = |Z| / sqrt(n).
    """
    d = np.asarray(err_a, float) - np.asarray(err_b, float)
    d = d[d != 0]
    n = d.size
    rangos = stats.rankdata(np.abs(d))
    w_pos = rangos[d > 0].sum()
    media = n * (n + 1) / 4
    # corrección por empates
    _, cuentas = np.unique(np.abs(d), return_counts=True)
    var = n * (n + 1) * (2 * n + 1) / 24 - (cuentas ** 3 - cuentas).sum() / 48
    z = (w_pos - media) / np.sqrt(var)
    p = stats.norm.cdf(z)  # unilateral: A < B implica W+ pequeño, Z negativo
    return {"n": int(n), "W+": float(w_pos), "Z": float(z), "p": float(p),
            "r": float(abs(z) / np.sqrt(n))}


def holm(pvalores) -> np.ndarray:
    """Ajuste de Holm (1979) para comparaciones múltiples."""
    p = np.asarray(pvalores, float)
    orden = np.argsort(p)
    m = p.size
    ajust = np.empty(m)
    acumulado = 0.0
    for i, idx in enumerate(orden):
        acumulado = max(acumulado, (m - i) * p[idx])
        ajust[idx] = min(1.0, acumulado)
    return ajust


def diebold_mariano(loss_a, loss_b, h: int = 1, rezagos: int | None = None) -> dict:
    """Prueba de Diebold y Mariano (1995) con varianza HAC (Newey-West).

    `loss_a` y `loss_b` son series diarias de pérdida (p. ej., MAE diario de
    cada modelo). H1 unilateral: la pérdida de A es menor que la de B.
    """
    d = np.asarray(loss_a, float) - np.asarray(loss_b, float)
    T = d.size
    if rezagos is None:
        rezagos = int(np.floor(4 * (T / 100) ** (2 / 9)))
    dc = d - d.mean()
    gamma0 = np.dot(dc, dc) / T
    s = gamma0
    for k in range(1, rezagos + 1):
        gk = np.dot(dc[k:], dc[:-k]) / T
        s += 2 * (1 - k / (rezagos + 1)) * gk
    dm = d.mean() / np.sqrt(s / T)
    # corrección de Harvey, Leybourne y Newbold (1997) para muestras finitas
    hln = np.sqrt((T + 1 - 2 * h + h * (h - 1) / T) / T)
    est = dm * hln
    p = stats.t.cdf(est, df=T - 1)
    return {"T": int(T), "dif_media": float(d.mean()), "DM": float(est),
            "p": float(p), "rezagos_HAC": int(rezagos)}


# --------------------------------------------------------------------------
# Figuras (paleta categórica validada; orden fijo por modelo)
# --------------------------------------------------------------------------
COLORES = {"baseline": "#2a78d6", "conteo": "#eb6834", "rf": "#1baf7a", "gb": "#eda100"}
TINTA = "#0b0b0b"
TINTA_2 = "#52514e"
GRILLA = "#e4e3df"


def estilo_figuras():
    import matplotlib as mpl
    mpl.rcParams.update({
        "font.family": "Arial", "font.size": 10, "axes.titlesize": 10,
        "axes.labelsize": 10, "axes.edgecolor": TINTA_2, "axes.labelcolor": TINTA,
        "xtick.color": TINTA_2, "ytick.color": TINTA_2, "axes.grid": True,
        "grid.color": GRILLA, "grid.linewidth": 0.6, "axes.axisbelow": True,
        "axes.spines.top": False, "axes.spines.right": False,
        "lines.linewidth": 1.6, "legend.frameon": False, "figure.dpi": 110,
        "savefig.dpi": 300, "savefig.bbox": "tight", "figure.facecolor": "white",
    })


def guardar_tabla(df: pd.DataFrame, carpeta: Path, nombre: str, decimales: int = 3):
    carpeta.mkdir(parents=True, exist_ok=True)
    df.round(decimales).to_csv(carpeta / f"{nombre}.csv", index=True, encoding="utf-8")
