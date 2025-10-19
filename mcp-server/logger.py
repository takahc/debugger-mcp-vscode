import json
from logging import getLogger, config
from pathlib import Path

src_dir = Path(__file__).resolve().parent

with open(src_dir/"logger_config.json", 'r') as f:
    log_conf = json.load(f)

config.dictConfig(log_conf)

# ここからはいつもどおり
logger = getLogger(__name__)
