from .core import FileManager
from .persistence import StatePersistence

class CLI:
    def __init__(self):
        self.state_store = StatePersistence()
        state = self.state_store.load_state()
        self.fm = FileManager(state.get("last_dir"))
        self.history = state.get("history")

    def save_state(self):
        state = {
            "last_dir": str(self.fm.current_dir),
            "history": self.history
        }
        self.state_store.save_state(state)

    def run(self):
        print("Welcome to File Manager Robot!")
        print("Type 'help' for commands.")

        while True:
            cmd = input(f"{self.fm.current_dir}> ").strip()

            if cmd in ("quit", "exit"):
                self.save_state()
                print("Bye bye!")
                break

            if cmd == "help":
                print("Commands:")
                print("  show                     - show files and folders in current place")
                print("  go <path>                - go to another folder")
                print("  newfile <name>           - create a new file")
                print("  delfile <name>           - delete a file")
                print("  newfolder <name>         - create a new folder")
                print("  delfolder <name>         - delete a folder (must be empty)")
                print("  rename <old> <new>       - rename file or folder")
                print("  quit                     - exit the program")
                continue

            # show = ls
            if cmd == "show":
                for item in self.fm.list_dir():
                    print(item)

            # go = cd
            elif cmd.startswith("go "):
                path = cmd.split(" ", 1)[1]
                try:
                    self.fm.change_dir(path)
                    self.history.append(str(self.fm.current_dir))
                except Exception as e:
                    print(f"Error: {e}")

            # newfile = touch
            elif cmd.startswith("newfile "):
                name = cmd.split(" ", 1)[1]
                try:
                    self.fm.create_file(name)
                except Exception as e:
                    print(f"Error: {e}")

            # delfile = rm
            elif cmd.startswith("delfile "):
                name = cmd.split(" ", 1)[1]
                try:
                    self.fm.delete_file(name)
                except Exception as e:
                    print(f"Error: {e}")

            # newfolder = mkdir
            elif cmd.startswith("newfolder "):
                name = cmd.split(" ", 1)[1]
                try:
                    self.fm.create_dir(name)
                except Exception as e:
                    print(f"Error: {e}")

            # delfolder = rmdir
            elif cmd.startswith("delfolder "):
                name = cmd.split(" ", 1)[1]
                try:
                    self.fm.delete_dir(name)
                except Exception as e:
                    print(f"Error: {e}")

            # rename = mv
            elif cmd.startswith("rename "):
                parts = cmd.split(" ")
                if len(parts) == 3:
                    old, new = parts[1], parts[2]
                    try:
                        self.fm.rename(old, new)
                    except Exception as e:
                        print(f"Error: {e}")
                else:
                    print("Usage: rename <old> <new>")

            else:
                print("Unknown command, type 'help'")
