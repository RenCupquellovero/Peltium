class Builtins:
    def __init__(self, shell):
        self.shell = shell

    def cd(self, path="."):
        new = self.shell.fs.resolve(path, base=self.shell.cwd)

        # impedisci di uscire dalla root virtuale
        try:
            new.relative_to(self.shell.fs.root)
        except ValueError:
            print("Cannot go above /")
            return

        if not new.is_dir():
            print("Not a directory")
            return

        self.shell.cwd = new


    def ls(self, path="."):
        p = self.shell.fs.resolve(path, base=self.shell.cwd)
        for item in p.iterdir():
            print(item.name)

    def exit(self):
        self.shell.running = False

    def help(self):
        print("Built-in commands: cd, ls, exit, help")
        print("External commands: any app in /app/")
