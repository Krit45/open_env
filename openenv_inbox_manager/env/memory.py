class Memory:
    def __init__(self):
        self.history = []
        self.structured = {}

    def add(self, entry):
        self.history.append(entry)

    def update(self, key, value):
        self.structured[key] = value

    def get_context(self):
        return {
            "history": self.history[-5:],
            "structured": self.structured
        }
