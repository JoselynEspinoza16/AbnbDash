
import re
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent.parent  

DEFAULTS = [
    (BASE_DIR / "data" / "listingsBarcelona_sample.csv", "Barcelona"),
    (BASE_DIR / "data" / "listingsAmsterdam_sample.csv", "Amsterdam"),
    (BASE_DIR / "data" / "listingsMilan_sample.csv", "Milan"),
    (BASE_DIR / "data" / "listingsGrecia_sample.csv", "Atenas"),
    (BASE_DIR / "data" / "listingsMadrid_sample.csv", "Madrid"),
]


def _to_float_price(val):
    """Convierte precios a float en formatos EU/US y rangos."""
    if pd.isna(val):
        return np.nan

    s = str(val).strip()
    if not s:
        return np.nan

    # Normalizaciones mínimas
    s = (
        s.replace("\u00A0", " ")
         .replace("\u202F", " ")
         .replace("–", "-")
         .replace("—", "-")
    )

    # Extrae números y posibles guiones
    s = re.sub(r"[^\d,.\-\s]", "", s)

    # Si es rango: "120-150"
    if "-" in s and not s.startswith("-"):
        nums = re.findall(r"\d+(?:[.,]\d+)?", s)
        if len(nums) >= 2:
            a = nums[0].replace(",", ".")
            b = nums[1].replace(",", ".")
            try:
                return (float(a) + float(b)) / 2
            except:
                pass

    # Quita separadores de miles
    s = s.replace(" ", "").replace("'", "")

    # Si tiene coma decimal => cambiar a punto
    if "," in s and s.count(",") == 1 and s.split(",")[1].isdigit():
        s = s.replace(".", "").replace(",", ".")

    # Si tiene muchos puntos => puntos como miles → eliminar
    elif s.count(".") > 1:
        s = s.replace(".", "")

    try:
        return float(s)
    except:
        return np.nan



def _bathrooms_from_text(txt):
    """Convierte 'bathrooms_text' a número (ej. '1.5 shared baths' -> 1.5)"""
    if pd.isna(txt):
        return np.nan
    s = str(txt).lower()
    if "half" in s and not re.search(r"\d+(\.\d+)?", s):
        return 0.5
    m = re.search(r"(\d+(?:\.\d+)?)", s)
    return float(m.group(1)) if m else np.nan

# FUNCIÓN PRINCIPAL DE LIMPIEZA / ESTANDARIZACIÓN

def limpiar_estandarizar(df: pd.DataFrame, ciudad: str) -> pd.DataFrame:
    d = df.copy()

    # Ciudad e ID
    d["ciudad"] = ciudad
    if "id" not in d.columns:
        d["id"] = np.arange(len(d)) + 1

    # Precio
    d["price"] = d.get("price", np.nan)
    d["price"] = d["price"].map(_to_float_price)
    FACTOR_EUROS = 0.80
    if d["price"].notna().any():
        d["price"] = d["price"] * FACTOR_EUROS

    # Barrio estandarizado
    if "neighbourhood_cleansed" in d.columns:
        d["barrio_std"] = d["neighbourhood_cleansed"]
    elif "neighbourhood" in d.columns:
        d["barrio_std"] = d["neighbourhood"]
    else:
        d["barrio_std"] = np.nan

    # Tipo de habitación
    if "room_type" in d.columns:
        d["room_type"] = (
            d["room_type"].astype(str).str.strip().replace({"nan": np.nan})
        )
    else:
        d["room_type"] = np.nan

    # Capacidad
    d["accommodates"] = pd.to_numeric(
        d.get("accommodates", np.nan), errors="coerce"
    )

    # Baños numéricos
    if "bathrooms_text" in d.columns:
        d["bathrooms_num"] = d["bathrooms_text"].map(_bathrooms_from_text)
    else:
        d["bathrooms_num"] = pd.to_numeric(
            d.get("bathrooms", np.nan), errors="coerce"
        )

    # Coordenadas
    d["latitude"] = pd.to_numeric(
        d.get("latitude", np.nan), errors="coerce"
    )
    d["longitude"] = pd.to_numeric(
        d.get("longitude", np.nan), errors="coerce"
    )

    # Conteo de amenities
    if "amenities" in d.columns:
        def _count_amenities(x):
            s = str(x)
            if s in ("nan", "", "[]"):
                return 0
            items = re.split(r"[,\|]", s.strip("[]"))
            return sum(1 for a in items if a.strip())

        d["amenities_count"] = d["amenities"].apply(_count_amenities)
    else:
        d["amenities_count"] = np.nan

    # Precio por persona
    d["price_per_person"] = np.where(
        (d["accommodates"] >= 1) & d["price"].notna(),
        d["price"] / d["accommodates"],
        np.nan,
    )

    # Superhost numérico (1 si es superhost, 0 si no, NaN si no hay dato)
    if "host_is_superhost" in d.columns:
        d["superhost_numeric"] = (
            d["host_is_superhost"]
            .astype(str)
            .str.strip()
            .str.lower()
            .map({"t": 1.0, "true": 1.0, "f": 0.0, "false": 0.0})
        )
    else:
        d["superhost_numeric"] = np.nan

    # Seleccion de columnas finales
    cols = [
        "id",
        "ciudad",
        "barrio_std",
        "room_type",
        "accommodates",
        "bathrooms_num",
        "price",
        "price_per_person",
        "amenities_count",
        "latitude",
        "longitude",
        "superhost_numeric",
        # columnas originales si existen:
        "property_type",
        "host_is_superhost",
        "cancellation_policy",
        "instant_bookable",
        "review_scores_rating",
        "number_of_reviews",
        "bed_type",
        "neighbourhood_group_cleansed",
        "require_guest_profile_picture",
        "require_guest_phone_verification",
        "host_response_time",
        "host_identity_verified",
        "has_availability",
        "source",
    ]
    keep = [c for c in cols if c in d.columns]
    return d[keep]

def recortar_outliers_por_ciudad(
    df: pd.DataFrame, col="price", p_low=0.01, p_high=0.99
):
    limpio = []
    for ciudad, g in df.groupby("ciudad", dropna=False):
        # Si hay pocos datos, no recortamos
        if g[col].notna().sum() < 50:
            limpio.append(g)
            continue
        low, high = g[col].quantile(p_low), g[col].quantile(p_high)
        g_filtrado = g[
            (g[col].isna()) | ((g[col] >= low) & (g[col] <= high))
        ]
        limpio.append(g_filtrado)
    return pd.concat(limpio, ignore_index=True)

@st.cache_data(show_spinner=False)
def load_data(defaults=DEFAULTS):
    partes = []
    warnings = []

    for raw_path, city in defaults:
    
        p = Path(raw_path)

        if not p.exists():
            warnings.append(f"No se encontró el archivo de **{city}**: {p}")
            continue

        df_raw = None
        try:
            df_raw = pd.read_csv(p, low_memory=False)
        except UnicodeDecodeError:
            try:
                df_raw = pd.read_csv(p, low_memory=False, encoding="latin-1")
            except Exception as e:
                warnings.append(f"Error de lectura en **{city}**: {e}")
                continue
        except Exception as e:
            warnings.append(f"Error leyendo **{city}**: {e}")
            continue

        partes.append(limpiar_estandarizar(df_raw, city))

    if not partes:
        return pd.DataFrame(), warnings

    df_all = pd.concat(partes, ignore_index=True)

    # Quitar duplicados por (ciudad, id) si existen
    if {"ciudad", "id"}.issubset(df_all.columns):
        df_all = (
            df_all.sort_values(["ciudad", "id"])
                  .drop_duplicates(subset=["ciudad", "id"], keep="first")
        )

    # Recortar outliers de precio
    if "price" in df_all.columns:
        df_all = recortar_outliers_por_ciudad(
            df_all, col="price", p_low=0.01, p_high=0.99
        )

    return df_all, warnings