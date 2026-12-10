"""URLs base de los datos. Todo apunta al repo mxfootball-data."""
import os

DATA_REPO = "zagalseb/mxfootball-data"

# Rama de mxfootball-data de donde se leen los datos. Por defecto main.
# Para probar datos nuevos antes de publicarlos:
#     import os; os.environ["MXFOOTBALL_DATA_REF"] = "lfa-prueba"   # antes de importar mxfootball
DATA_REF = os.environ.get("MXFOOTBALL_DATA_REF", "main")

# Archivos chicos que viven dentro del repo (equipos, catalogos)
RAW_BASE = f"https://raw.githubusercontent.com/{DATA_REPO}/{DATA_REF}"

# Archivos grandes (play-by-play por temporada) que se publican como releases
RELEASES_BASE = f"https://github.com/{DATA_REPO}/releases/download"
