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


def load_onefa_schedule(temporadas=None) -> pd.DataFrame:
    """Calendario y resultados de la ONEFA: una fila por partido.

    Args:
        temporadas: una temporada (2026), una lista ([2025, 2026]) o None para todas.

    Columnas: season, week, season_type ('regular' / 'postseason'), round
    (Cuartos de final, Semifinal, Final), week_order (orden para ordenar
    semanas y rondas), game_id, game_slug, date, kickoff, status, aprobado,
    home_team_id, away_team_id (los mismos id de load_onefa_teams), home_team,
    away_team, home_abbr, away_abbr, home_score, away_score, margin,
    winner_team_id, conference_game, venue, has_pbp (hay play-by-play),
    has_box (hay estadisticas del juego).

    No incluye juegos de prueba.
    """
    df = pd.read_parquet(f"{RAW_BASE}/onefa/schedule/onefa_schedule.parquet")
    if temporadas is not None:
        if isinstance(temporadas, (int, str)):
            temporadas = [temporadas]
        df = df[df["season"].isin([str(t) for t in temporadas])].reset_index(drop=True)
    return df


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
