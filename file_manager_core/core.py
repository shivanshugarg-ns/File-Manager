import os
from pathlib import Path
from .logger import log_action   # 👈 NEW import

class FileManager:
    def __init__(self, base_dir=None):
        self.current_dir = Path(base_dir or os.getcwd())

    @log_action
    def list_dir(self):
        return [item.name for item in self.current_dir.iterdir()]

    @log_action
    def change_dir(self, path):
        new_path = (self.current_dir / path).resolve()
        if new_path.exists() and new_path.is_dir():
            self.current_dir = new_path
        else:
            raise FileNotFoundError("Folder not found!")

    @log_action
    def create_file(self, name, content=""):
        file_path = self.current_dir / name
        file_path.write_text(content)

    @log_action
    def delete_file(self, name):
        file_path = self.current_dir / name
        if file_path.exists():
            file_path.unlink()
        else:
            raise FileNotFoundError("File not found!")

    @log_action
    def create_dir(self, name):
        (self.current_dir / name).mkdir(exist_ok=True)

    @log_action
    def delete_dir(self, name):
        dir_path = self.current_dir / name
        if dir_path.exists():
            dir_path.rmdir()
        else:
            raise FileNotFoundError("Folder not found!")

    @log_action
    def rename(self, old, new):
        (self.current_dir / old).rename(self.current_dir / new)
