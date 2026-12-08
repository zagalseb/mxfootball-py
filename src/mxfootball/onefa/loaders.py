import pandas as pd

from ..config import RAW_BASE


def load_onefa_teams() -> pd.DataFrame:
    """Equipos de la ONEFA: una fila por equipo.

    Columnas: id, nombre, nombre_corto, abreviatura, institucion, ciudad,
    estado, conferencia, logo_url, logo_oscuro_url, color_primario,
    color_primario_texto, color_secundario, color_secundario_texto,
    estadio, estadio_lat, estadio_lng.
    """
    return pd.read_parquet(f"{RAW_BASE}/onefa/teams/onefa_teams.parquet")
