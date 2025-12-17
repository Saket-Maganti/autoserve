import importlib
from app.core.logger import log

PLUGIN_PATH = "app.plugins"

def load_plugin(plugin_name: str):
    try:
        module = importlib.import_module(f"{PLUGIN_PATH}.{plugin_name}")
        return module.run
    except Exception as e:
        log.error(f"Plugin load failed: {plugin_name} | {e}")
        raise
