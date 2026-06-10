# shell/cli.py
from .builtins import Builtins

class Shell:
    def __init__(self, kernel):
        self.kernel = kernel
        self.fs = kernel.fs
        self.cwd = self.fs.root
        self.running = True
        self.builtins = Builtins(self)

    def login(self):
        print("Peltium Login")
        u = input("User: ")
        p = input("Pass: ")
        user = self.kernel.um.authenticate(u, p)
        if not user:
            print("Login failed")
            return False
        self.kernel.set_user(user)
        print(f"Welcome {u}")
        return True

    def loop(self):
        while self.running:
            try:
                prompt_path = self.cwd.relative_to(self.fs.root)
                prompt = f"{prompt_path or '/'}> "
            except ValueError:
                prompt = "/> "

            line = input(prompt).strip()
            if not line:
                continue

            cmd, *args = line.split()

            # built-in?
            if hasattr(self.builtins, cmd):
                getattr(self.builtins, cmd)(*args)
                continue

            # adlaunch <app>
            if cmd == "adlaunch":
                if not args:
                    print("Usage: adlaunch <app>")
                    continue
                app = args[0]
                app_dir = self.fs.root / "app" / app
                if app_dir.exists() and app_dir.is_dir():
                    try:
                        self.kernel.run_pkg(app, admin=True)
                    except Exception as e:
                        print(f"App error (admin): {e}")
                else:
                    print(f"App not found: {app}")
                continue

            # external app: /app/[cmd]
            app_dir = self.fs.root / "app" / cmd
            if app_dir.exists() and app_dir.is_dir():
                try:
                    self.kernel.run_pkg(cmd)
                except Exception as e:
                    print(f"App error: {e}")
                continue

            print(f"Command not found: {cmd}")
