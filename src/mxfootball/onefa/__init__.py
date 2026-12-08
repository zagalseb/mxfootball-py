"""Datos de la ONEFA."""
from .loaders import load_onefa_pbp, load_onefa_schedule, load_onefa_team_seasons, load_onefa_teams

__all__ = ["load_onefa_teams", "load_onefa_team_seasons", "load_onefa_schedule", "load_onefa_pbp"]
