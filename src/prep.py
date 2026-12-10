"""Carga y limpieza de recetas e interacciones de Food.com."""

import ast
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

RANDOM_STATE = 42
NUTRI_COLS = [
    "calorias",
    "grasa_total",
    "azucar",
    "sodio",
    "proteina",
    "grasa_saturada",
    "carbohidratos",
]

MIN_MINUTOS = 1
MAX_MINUTOS = 7 * 24 * 60
MIN_PASOS = 1
MIN_INGREDIENTES = 1
MIN_NUTRICION = 0
MAX_CALORIAS = 5000
MAX_PDV = 5000

COLUMNAS_BASE = ["id", "name", "minutes", "n_steps", "n_ingredients"]
COLUMNAS_LISTAS = ["tags", "ingredients"]
COLUMNAS_RECETAS = COLUMNAS_BASE + NUTRI_COLS + COLUMNAS_LISTAS


def _leer_recetas(ruta_datos):
    columnas = COLUMNAS_BASE + COLUMNAS_LISTAS + ["nutrition"]
    recetas = pd.read_csv(
        Path(ruta_datos) / "RAW_recipes.csv",
        usecols=columnas,
        converters={col: ast.literal_eval for col in COLUMNAS_LISTAS + ["nutrition"]},
    )
    nutricion = pd.DataFrame(
        recetas.pop("nutrition").tolist(), columns=NUTRI_COLS, index=recetas.index
    )
    recetas["ingredients"] = recetas["ingredients"].map(
        lambda ingredientes: [" ".join(item.lower().split()) for item in ingredientes]
    )
    return recetas.join(nutricion)[COLUMNAS_RECETAS]


def _filtros_recetas(recetas):
    return {
        f"Minutos < {MIN_MINUTOS}": recetas["minutes"].ge(MIN_MINUTOS),
        f"Minutos > {MAX_MINUTOS}": recetas["minutes"].le(MAX_MINUTOS),
        f"Pasos < {MIN_PASOS}": recetas["n_steps"].ge(MIN_PASOS),
        f"Ingredientes < {MIN_INGREDIENTES}": recetas["n_ingredients"].ge(MIN_INGREDIENTES),
        f"Nutrición < {MIN_NUTRICION} o faltante": recetas[NUTRI_COLS].ge(MIN_NUTRICION).all(axis=1),
        f"Calorías > {MAX_CALORIAS}": recetas["calorias"].le(MAX_CALORIAS),
        f"Algún % PDV > {MAX_PDV}": recetas[NUTRI_COLS[1:]].le(MAX_PDV).all(axis=1),
    }


def _leer_interacciones(ruta_datos):
    return pd.read_csv(
        Path(ruta_datos) / "RAW_interactions.csv", usecols=["recipe_id", "rating"]
    )


def _agrupar_ratings(interacciones):
    validas = interacciones.loc[interacciones["rating"].between(1, 5)]
    return validas.groupby("recipe_id", as_index=False).agg(
        rating_promedio=("rating", "mean"),
        n_resenas=("rating", "size"),
    )


def cargar_ratings(ruta_datos="data") -> pd.DataFrame:
    """Devuelve la media y el número de calificaciones válidas por receta."""
    return _agrupar_ratings(_leer_interacciones(ruta_datos))


def _unir_ratings(recetas, ratings):
    recetas = recetas.merge(
        ratings, left_on="id", right_on="recipe_id", how="left", validate="one_to_one"
    ).drop(columns="recipe_id")
    recetas["n_resenas"] = recetas["n_resenas"].fillna(0).astype("int64")
    return recetas


def cargar_recetas(ruta_datos="data", muestra=None, usar_cache=True) -> pd.DataFrame:
    """Devuelve las recetas limpias, con una muestra reproducible si se solicita."""
    ruta_datos = Path(ruta_datos)
    cache = ruta_datos / "recetas_limpias.pkl"
    if usar_cache and cache.is_file():
        recetas = pd.read_pickle(cache)
    else:
        recetas = _leer_recetas(ruta_datos)
        filtros = pd.DataFrame(_filtros_recetas(recetas))
        recetas = recetas.loc[filtros.all(axis=1)].drop_duplicates(subset="id")
        recetas = _unir_ratings(recetas, cargar_ratings(ruta_datos))
        if usar_cache:
            # Publicar el pickle completo para que otra lectura no lo encuentre a medias.
            with TemporaryDirectory(dir=ruta_datos) as carpeta:
                temporal = Path(carpeta) / cache.name
                recetas.to_pickle(temporal)
                temporal.replace(cache)

    if muestra is not None:
        recetas = recetas.sample(n=muestra, random_state=RANDOM_STATE).reset_index(drop=True)
    return recetas
