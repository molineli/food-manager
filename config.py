from pathlib import Path

# 项目根目录
ROOT_DIR = Path(__file__).parent

class DatabaseConfig:
    LOCAL_FOOD_DB_PATH = ROOT_DIR / "database" / "local_food_db.json"

class SetupConfig:
    """
    初始配置文件
    """
    SETUP_CONFIG_PATH = ROOT_DIR / "config" / "setup.json"

class SettingsConfig:
    