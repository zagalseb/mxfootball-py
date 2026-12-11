"""mxfootball: datos de futbol americano en Mexico para Python.

Cada liga es un submodulo (mxfootball.onefa, mxfootball.lfa).
Las funciones tambien se pueden importar desde la raiz:

    from mxfootball import load_onefa_teams, load_lfa_rosters
"""
from . import lfa, onefa
from .lfa import (
    load_lfa_draft,
    load_lfa_logos,
    load_lfa_rosters,
    load_lfa_schedule,
    load_lfa_team_identities,
    load_lfa_teams,
)
from .onefa import load_onefa_pbp, load_onefa_schedule, load_onefa_team_seasons, load_onefa_teams

__all__ = [
    "onefa", "lfa",
    "load_onefa_teams", "load_onefa_team_seasons", "load_onefa_schedule", "load_onefa_pbp",
    "load_lfa_teams", "load_lfa_team_identities", "load_lfa_logos",
    "load_lfa_schedule", "load_lfa_draft", "load_lfa_rosters",
]
__version__ = "0.6.0"
