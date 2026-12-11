import pandas as pd

from ..config import RAW_BASE


def _leer(dato: str) -> pd.DataFrame:
    return pd.read_parquet(f"{RAW_BASE}/lfa/{dato}/lfa_{dato}.parquet")


def _filtrar_temporadas(df: pd.DataFrame, temporadas) -> pd.DataFrame:
    if temporadas is None:
        return df
    if isinstance(temporadas, (int, str)):
        temporadas = [temporadas]
    return df[df["season"].isin([str(t) for t in temporadas])].reset_index(drop=True)


def load_lfa_teams() -> pd.DataFrame:
    """Equipos de la LFA, activos e historicos: una fila por equipo.

    Columnas: team_id (LFA-CAU), league, team_abbr, team_name, team_nickname,
    team_location, state, stadium, division, color_primary, color_secondary,
    logo_url (logo actual), first_season, last_season, is_active, aliases.

    Los nombres son los actuales. Para el nombre que tenia un equipo en una
    temporada (Fundidores 2017-2024) usa load_lfa_team_identities().
    """
    return _leer("teams")


def load_lfa_team_identities() -> pd.DataFrame:
    """Nombre, abreviatura y logo de cada equipo por rango de temporadas.

    Columnas: team_id, season_start, season_end (vacio = sigue vigente),
    team_abbr, team_name, team_nickname, logo_url.
    """
    return _leer("team_identities")


def load_lfa_logos() -> pd.DataFrame:
    """Logos de los equipos (Supabase Storage).

    Columnas: team_id, season_start, season_end, logo_url. Sin rango de
    temporadas = logo general del equipo.
    """
    return _leer("logos")


def load_lfa_schedule(temporadas=None) -> pd.DataFrame:
    """Resultados de la LFA desde 2016 (no hubo 2021): una fila por partido.

    Args:
        temporadas: una temporada (2026), una lista ([2024, 2025]) o None para todas.

    Columnas: game_id (LFA-2026-001), season, season_type ('regular' /
    'postseason'), week (solo cuando se conoce), round (Semifinal, Final...),
    home_team_id, away_team_id, home_team, away_team, home_abbr, away_abbr
    (nombre y abreviatura que tenia el equipo esa temporada), home_score,
    away_score, margin (local - visita), winner_team_id (vacio si empate).

    No incluye fechas todavia.
    """
    return _filtrar_temporadas(_leer("schedule"), temporadas)


def load_lfa_draft(temporadas=None) -> pd.DataFrame:
    """Draft de la LFA (desde 2025): una fila por pick.

    Args:
        temporadas: ano del draft (2027), una lista o None para todos.

    Columnas: season, round, pick, team_id, team, team_abbr, position,
    player_name, school (equipo universitario), school_onefa_id (id de
    load_onefa_teams cuando la escuela es de la ONEFA), notes (trades).
    """
    return _filtrar_temporadas(_leer("draft"), temporadas)


def load_lfa_rosters(temporadas=None) -> pd.DataFrame:
    """Rosters de la LFA: una fila por jugador y temporada (por ahora 2026).

    Args:
        temporadas: una temporada (2026), una lista o None para todas.

    Columnas: season, team_id, team, team_abbr, jersey, player_name, position,
    age, height_m, weight_kg, school, school_onefa_id (id de load_onefa_teams
    cuando la escuela es de la ONEFA).
    """
    return _filtrar_temporadas(_leer("rosters"), temporadas)
