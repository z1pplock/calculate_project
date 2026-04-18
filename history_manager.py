import json
import os


class HistoryManager:
    """Класс для управления историей вычислений"""
    
    def __init__(self, data_dir):
        os.makedirs(data_dir, exist_ok=True)
        
        self.file_path = os.path.join(data_dir, 'history.json')
        self.pinned_path = os.path.join(data_dir, 'pinned.json')
        self.max_size = 50
        self.items = []
        self.pinned = []
        self.load()
        self.load_pinned()
    
    def add(self, expression, result):
        entry = f"{expression} = {result}"
        self.items.append(entry)
        if len(self.items) > self.max_size:
            self.items.pop(0)
        self.save()
    
    def clear(self):
        self.items = []
        self.save()
    
    def get_all(self):
        return list(self.items)
    
    def get_last_result(self):
        if not self.items:
            return None
        last = self.items[-1]
        try:
            return last.split('=')[-1].strip()
        except IndexError:
            return None
    
    def save(self):
        try:
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(self.items, f, ensure_ascii=False)
        except Exception as e:
            print(f"History save error: {e}")
    
    def load(self):
        try:
            if os.path.exists(self.file_path):
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    self.items = json.load(f)
        except Exception as e:
            print(f"History load error: {e}")
            self.items = []
    
    def pin(self, item):
        """Закрепить результат"""
        try:
            result = item.split('=')[-1].strip()
            if result not in self.pinned:
                self.pinned.append(result)
                self.save_pinned()
                return True
        except:
            pass
        return False
    
    def unpin(self, index):
        """Открепить результат"""
        if 0 <= index < len(self.pinned):
            self.pinned.pop(index)
            self.save_pinned()
    
    def get_pinned(self):
        return list(self.pinned)
    
    def save_pinned(self):
        try:
            with open(self.pinned_path, 'w', encoding='utf-8') as f:
                json.dump(self.pinned, f, ensure_ascii=False)
        except Exception as e:
            print(f"Pinned save error: {e}")
    
    def load_pinned(self):
        try:
            if os.path.exists(self.pinned_path):
                with open(self.pinned_path, 'r', encoding='utf-8') as f:
                    self.pinned = json.load(f)
        except Exception as e:
            print(f"Pinned load error: {e}")
            self.pinned = []