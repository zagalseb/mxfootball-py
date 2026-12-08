"""URLs base de los datos. Todo apunta al repo mxfootball-data."""

DATA_REPO = "zagalseb/mxfootball-data"

# Archivos chicos que viven dentro del repo (equipos, catalogos)
RAW_BASE = f"https://raw.githubusercontent.com/{DATA_REPO}/main"

# Archivos grandes (play-by-play por temporada) que se publican como releases
RELEASES_BASE = f"https://github.com/{DATA_REPO}/releases/download"
