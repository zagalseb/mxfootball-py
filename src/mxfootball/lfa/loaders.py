import pandas as pd

from ..config import RAW_BASE


def _filtrar_temporadas(df: pd.DataFrame, temporadas) -> pd.DataFrame:
    if temporadas is None:
        return df
    if isinstance(temporadas, (int, str)):
        temporadas = [temporadas]
    return df[df["season"].isin([str(t) for t in temporadas])].reset_index(drop=True)


def load_lfa_teams(activos: bool = False) -> pd.DataFrame:
    """Franquicias de la LFA: una fila por equipo, con su nombre y logo actuales.

    Args:
        activos: True para solo los equipos que siguen en la liga.

    Columnas: id (LFA-OSO), nombre, nombre_corto, abreviatura, ciudad, estado,
    logo_url, color_primario, color_secundario, estadio, primera_temporada,
    ultima_temporada, activo, aliases (nombres con los que aparece en las
    fuentes, separados por ';').

    Para el nombre o logo que un equipo tenia en otra temporada usa
    load_lfa_team_identities().
    """
    df = pd.read_parquet(f"{RAW_BASE}/lfa/teams/lfa_teams.parquet")
    if activos:
        df = df[df["activo"].fillna(False)].reset_index(drop=True)
    return df


def load_lfa_team_identities(temporada=None) -> pd.DataFrame:
    """Nombre, abreviatura y logo de cada franquicia por etapa (rebrandings).

    Args:
        temporada: un ano (2018) para quedarse con la identidad que cada equipo
            tenia esa temporada. None para todas las etapas.

    Columnas: team_id (id de load_lfa_teams), season_start, season_end (vacio =
    sigue vigente), abreviatura, nombre, nombre_corto, logo_url.

    Ejemplo: LFA-OSO fue Fundidores de Monterrey (FUN) 2017-2024 y es Osos de
    Monterrey (OSO) desde 2025.
    """
    df = pd.read_parquet(f"{RAW_BASE}/lfa/team_identities/lfa_team_identities.parquet")
    if temporada is not None:
        t = int(temporada)
        vigente = (df["season_start"] <= t) & (df["season_end"].isna() | (df["season_end"] >= t))
        df = df[vigente.fillna(False)].reset_index(drop=True)
    return df


def load_lfa_schedule(temporadas=None) -> pd.DataFrame:
    """Resultados de la LFA desde 2016: una fila por partido.

    Args:
        temporadas: una temporada (2026), una lista ([2024, 2025]) o None para todas.

    Columnas: season, league, week ('1', '2', ... y 'WC', 'QF', 'SF', 'F' en
    postemporada), week_order, season_type ('regular' / 'postseason'), round,
    date, game_id, status, home_team_id, away_team_id (los id de
    load_lfa_teams), home_team, away_team, home_abbr, away_abbr (con el nombre
    que el equipo tenia esa temporada), home_score, away_score, margin,
    winner_team_id, source.

    Por ahora `date` viene vacio y `week` solo esta en las temporadas ya
    confirmadas. No hubo temporada 2021.
    """
    df = pd.read_parquet(f"{RAW_BASE}/lfa/schedule/lfa_schedule.parquet")
    return _filtrar_temporadas(df, temporadas)


def load_lfa_draft(temporadas=None) -> pd.DataFrame:
    """Draft de la LFA: una fila por seleccion.

    Args:
        temporadas: un draft (2027), una lista o None para todos.

    Columnas: season, round, pick, team_id (id de load_lfa_teams), team,
    team_abbr, position, player_name, college (escuela como viene en la
    fuente), college_team_id (id de la escuela en load_onefa_teams; vacio si
    esta por confirmar).

    Ejemplo, picks por escuela de la ONEFA:
        load_lfa_draft(2027).merge(load_onefa_teams(), left_on="college_team_id", right_on="id")
    """
    df = pd.read_parquet(f"{RAW_BASE}/lfa/draft/lfa_draft.parquet")
    return _filtrar_temporadas(df, temporadas)
