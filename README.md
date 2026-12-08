# mxfootball

Datos de futbol americano en Mexico para Python. Cada liga es un submodulo:
`mxfootball.onefa` (ya disponible) y despues `mxfootball.lfa`.
Los datos viven en [`mxfootball-data`](https://github.com/zagalseb/mxfootball-data).
Inspirado en `sportsdataverse-py`.

## Instalar

```bash
pip install mxfootball
```

En Colab, en la primera celda:

```python
!pip install -q mxfootball
```

## Usar

```python
from mxfootball import load_onefa_teams
# o: from mxfootball.onefa import load_onefa_teams

teams = load_onefa_teams()
teams[["id", "nombre_corto", "abreviatura", "color_primario"]].head()
```

## Funciones

| Funcion | Devuelve |
|---|---|
| `load_onefa_teams()` | DataFrame con los equipos de la ONEFA (una fila por equipo) |
| `load_onefa_team_seasons(temporadas=None)` | Liga, conferencia y grupo de cada equipo por temporada (desde 2018) |
| `load_onefa_schedule(temporadas=None, league="ONEFA")` | Calendario y resultados desde 2018, una fila por partido. `league="CONADEIP"` para los juegos de CONADEIP 2018-2019 |
| `load_onefa_pbp(temporadas, preview=False)` | Play-by-play de la ONEFA, una fila por jugada. `preview=True` incluye juegos todavia no aprobados |

Las siguientes (rosters, box scores) se agregan con el mismo patron: `load_<liga>_<dato>()`.

### Calendario

```python
from mxfootball import load_onefa_schedule, load_onefa_teams

sched = load_onefa_schedule(2026)
teams = load_onefa_teams()
sched.merge(teams[["id", "logo_url"]], left_on="home_team_id", right_on="id")
```

### Play-by-play

```python
from mxfootball import load_onefa_pbp

pbp = load_onefa_pbp(2026)
pbp[["game_slug", "period", "clock", "pos_team", "down", "distance",
     "yardline_100", "type_text", "yards", "net_yards", "text"]].head()
```

`yards` es lo que avanzo la jugada y `net_yards` el cambio de linea de scrimmage
hasta la siguiente (definicion de PFF). Reglas: [docs/net_yards.md](https://github.com/zagalseb/mxfootball-data/blob/main/docs/net_yards.md).

## Actualizar

```bash
pip install --upgrade mxfootball
```

Los datos se leen de GitHub cada vez que corres la funcion, asi que un cambio en
`mxfootball-data` aparece sin reinstalar el paquete. Solo hay que actualizar el
paquete cuando salen funciones nuevas.

## Antes se llamaba `onefa-py`

`from onefa import load_onefa_teams` pasa a ser `from mxfootball import load_onefa_teams`.
