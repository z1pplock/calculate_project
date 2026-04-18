class CalculatorMemory:
    """Класс для работы с памятью калькулятора"""
    
    def __init__(self):
        self.value = 0.0
    
    def clear(self):
        self.value = 0.0
    
    def store(self, value):
        try:
            self.value = float(value)
            return True
        except (ValueError, TypeError):
            return False
    
    def recall(self):
        return self.value
    
    def add(self, value):
        try:
            self.value += float(value)
            return True
        except (ValueError, TypeError):
            return False
    
    def subtract(self, value):
        try:
            self.value -= float(value)
            return True
        except (ValueError, TypeError):
            return False