import json
import os


class ConfigManager:
    """Менеджер конфигурации приложения"""
    
    DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
    CONFIG_FILE = os.path.join(DATA_DIR, 'config.json')
    
    DEFAULT_CONFIG = {
        "theme": "dark",
        "language": "ru",
        "sound": False,
        "mode": "scientific",
        "window_geometry": "785x700"
    }
    
    def __init__(self):
        os.makedirs(self.DATA_DIR, exist_ok=True)
        self.config = self.load()
    
    def load(self):
        """Загрузка конфигурации"""
        try:
            if os.path.exists(self.CONFIG_FILE):
                with open(self.CONFIG_FILE, 'r', encoding='utf-8') as f:
                    loaded = json.load(f)
                    for key, value in self.DEFAULT_CONFIG.items():
                        if key not in loaded:
                            loaded[key] = value
                    return loaded
        except Exception as e:
            print(f"Config load error: {e}")
        return self.DEFAULT_CONFIG.copy()
    
    def save(self):
        """Сохранение конфигурации"""
        try:
            with open(self.CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Config save error: {e}")
    
    def get(self, key, default=None):
        return self.config.get(key, default)
    
    def set(self, key, value):
        self.config[key] = value
        self.save()
    
    def get_data_path(self, filename):
        """Получить путь к файлу данных"""
        return os.path.join(self.DATA_DIR, filename)