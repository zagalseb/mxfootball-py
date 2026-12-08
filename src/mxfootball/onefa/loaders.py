import warnings

import pandas as pd

from ..config import RAW_BASE, RELEASES_BASE


def load_onefa_teams() -> pd.DataFrame:
    """Equipos de la ONEFA: una fila por equipo.

    Columnas: id, nombre, nombre_corto, abreviatura, institucion, ciudad,
    estado, conferencia, logo_url, logo_oscuro_url, color_primario,
    color_primario_texto, color_secundario, color_secundario_texto,
    estadio, estadio_lat, estadio_lng.
    """
    return pd.read_parquet(f"{RAW_BASE}/onefa/teams/onefa_teams.parquet")


def _filtrar_temporadas(df: pd.DataFrame, temporadas) -> pd.DataFrame:
    if temporadas is None:
        return df
    if isinstance(temporadas, (int, str)):
        temporadas = [temporadas]
    return df[df["season"].isin([str(t) for t in temporadas])].reset_index(drop=True)


def load_onefa_schedule(temporadas=None, league="ONEFA") -> pd.DataFrame:
    """Calendario y resultados de la ONEFA desde 2018: una fila por partido.

    Args:
        temporadas: una temporada (2026), una lista ([2024, 2025]) o None para todas.
        league: "ONEFA" (por defecto), "CONADEIP" (los equipos que jugaron ahi
            en 2018-2019) o None para ambas.

    Columnas:
        season, league, conferencia (14 Grandes, Nacional, Jacinto Licea, Liga Mayor...),
        nivel (1 = conferencia principal, 2 = Nacional), week, week_order, season_type
        ('regular' / 'postseason'), round (Wild Card, Cuartos de final, Semifinal, Final),
        date, time, game_id y game_slug (solo juegos capturados), status, aprobado,
        home_team_id, away_team_id (los id de load_onefa_teams), home_team, away_team,
        home_abbr, away_abbr, home_score, away_score, margin, winner_team_id,
        home_conferencia, away_conferencia, home_grupo, away_grupo, conference_game,
        group_game, venue, neutral, notes, has_pbp, has_box,
        source ('covercero' = capturado; 'historico' = Liga Mayor WIKI).

    No incluye juegos de prueba. No hay temporada 2020.
    """
    df = pd.read_parquet(f"{RAW_BASE}/onefa/schedule/onefa_schedule.parquet")
    if league is not None:
        df = df[df["league"] == league]
    return _filtrar_temporadas(df.reset_index(drop=True), temporadas)


def load_onefa_team_seasons(temporadas=None) -> pd.DataFrame:
    """Liga, conferencia y grupo de cada equipo en cada temporada desde 2018.

    Columnas: season, team_id (id de load_onefa_teams), league (ONEFA / CONADEIP),
    conferencia, nivel (1 = principal, 2 = Nacional), grupo.
    """
    df = pd.read_parquet(f"{RAW_BASE}/onefa/team_seasons/onefa_team_seasons.parquet")
    return _filtrar_temporadas(df, temporadas)


def load_onefa_pbp(temporadas, preview: bool = False) -> pd.DataFrame:
    """Play-by-play de la ONEFA: una fila por jugada.

    Args:
        temporadas: una temporada (2026) o una lista ([2025, 2026]).
        preview: True lee la version de prueba, que incluye juegos finales
            todavia no aprobados (columna ``aprobado``). Por defecto solo
            juegos aprobados.

    Columnas principales: season, week, game_id, game_slug, drive_number,
    period, clock, pos_team, def_pos_team, down, distance, yardline_100,
    play_type, type_text, text, yards, net_yards, yds_penalty, kick_yards,
    return_yards, touchdown, first_down, turnover, penalty_*, jugadores
    (passer_player_name, rusher_player_name, receiver_player_name, ...).

    `yards` es lo que avanzo la jugada y `net_yards` el cambio de linea de
    scrimmage hasta la siguiente jugada (definicion de PFF). Reglas completas:
    https://github.com/zagalseb/mxfootball-data/blob/main/docs/net_yards.md
    """
    if isinstance(temporadas, (int, str)):
        temporadas = [temporadas]
    tag = "onefa_pbp_preview" if preview else "onefa_pbp"
    partes = []
    for t in temporadas:
        url = f"{RELEASES_BASE}/{tag}/onefa_pbp_{t}.parquet"
        try:
            partes.append(pd.read_parquet(url))
        except Exception as e:  # temporada sin archivo publicado
            warnings.warn(f"No hay play-by-play publicado para {t} ({tag}): {e}")
    if not partes:
        return pd.DataFrame()
    return pd.concat(partes, ignore_index=True)
