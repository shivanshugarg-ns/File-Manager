import json
from pathlib import Path

class StatePersistence:
    def __init__(self, filepath="data/state.json"):
        self.filepath = Path(filepath)
        self.filepath.parent.mkdir(exist_ok=True)

    def load_state(self):
        if not self.filepath.exists():
            return {"last_dir": None, "history": []}
        return json.loads(self.filepath.read_text())

    def save_state(self, state):
        self.filepath.write_text(json.dumps(state, indent=4))
