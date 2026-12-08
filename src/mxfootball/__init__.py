"""mxfootball: datos de futbol americano en Mexico para Python.

Cada liga es un submodulo (mxfootball.onefa; despues mxfootball.lfa).
Las funciones mas usadas tambien se pueden importar desde la raiz:

    from mxfootball import load_onefa_teams
"""
from . import onefa
from .onefa import load_onefa_teams

__all__ = ["onefa", "load_onefa_teams"]
__version__ = "0.2.0"
