# core/kernel.py
from .permissions import PermissionEngine
from .sandbox import Sandbox
from .filesystem import VirtualFS
from .user_manager import UserManager
from .pkg_loader import PackageLoader
from .process_manager import ProcessManager
from pathlib import Path

class Kernel:
    def __init__(self, fs_root: str | Path, config_root: str | Path):
        self.fs = VirtualFS(fs_root)
        self.um = UserManager(config_root)
        self.pm = ProcessManager()
        self.pkg_loader = PackageLoader(Path(fs_root) / "app")
        self.current_user: dict | None = None

    def set_user(self, user: dict):
        self.current_user = user

    def run_pkg(self, app_name: str, admin: bool = False) -> str:
        if not self.current_user:
            raise RuntimeError("No user logged in")

        user = self.current_user
        if admin:
            base_admin = self.um.users["admin"]
            user = dict(base_admin)
            user["name"] = "admin"
            print(f"[KERNEL] adlaunch: running {app_name} as admin (uid=0)")

        pkg = self.pkg_loader.load(app_name)
        group = self.um.get_group(user["gid"])
        perms = PermissionEngine(user, group)
        sandbox = Sandbox(self.fs, perms, user, app_name)
        entry = pkg.entrypoint()
        return self.pm.spawn(user, entry, sandbox)


