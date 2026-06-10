# core/sandbox.py
from datetime import datetime
import uuid
import posixpath

class Sandbox:
    _protected = {
        "write", "read", "log",
        "_perms", "_user", "fs",
        "log_path", "home"
    }

    def __init__(self, fs, perms, user, app_name):
        super().__setattr__("fs", fs)
        super().__setattr__("_perms", perms)
        super().__setattr__("_user", {
            "name": user["name"],
            "uid": user["uid"],
            "gid": user["gid"],
        })
        super().__setattr__("app_name", app_name)

        ts = datetime.now().strftime("%Y-%m-%d__%H-%M-%S")
        h = uuid.uuid4().hex[:8]
        super().__setattr__("log_path", f"/logs/{ts}-{app_name}-{h}.log")

        super().__setattr__("home", f"/home/{self._user['name']}")
        super().__setattr__("_frozen", True)

        # DEBUG opzionale:
        # print("[SANDBOX] Loaded from:", __file__)

    def __setattr__(self, name, value):
        if getattr(self, "_frozen", False) and name in self._protected:
            raise AttributeError(f"Cannot override protected attribute '{name}'")
        super().__setattr__(name, value)

    # -----------------------------
    #   NUOVA NORMALIZZAZIONE
    # -----------------------------
    def _normalize(self, path: str) -> str:
        # forza slash unix
        path = path.replace("\\", "/").strip()

        # deve essere assoluto
        if not path.startswith("/"):
            raise PermissionError("Path must be absolute")

        # normalizza stile POSIX
        norm = posixpath.normpath(path)

        # normpath può dare "." → mappiamo a "/"
        if norm == ".":
            norm = "/"

        # deve restare nello spazio virtuale
        if not norm.startswith("/"):
            raise PermissionError("Path traversal detected")

        return norm

    # -----------------------------
    #   LOGGING
    # -----------------------------
    def _log(self, level: str, msg: str):
        uid = self._user["uid"]
        line = f"[SANDBOX:{level}][uid={uid}] {msg}\n"
        real = self.fs.resolve(self.log_path)
        real.parent.mkdir(parents=True, exist_ok=True)
        with real.open("a", encoding="utf-8") as f:
            f.write(line)
        print(line, end="")

    # -----------------------------
    #   READ
    # -----------------------------
    def read(self, path: str):
        path = self._normalize(path)
        perm = f"fs.read:{path}"
        if not self._perms.can(perm):
            self._log("DENY", f"read {path} (missing {perm})")
            raise PermissionError("Access denied")
        self._log("ALLOW", f"read {path}")
        return self.fs.read(path)

    # -----------------------------
    #   WRITE
    # -----------------------------
    def write(self, path: str, content: str):
        path = self._normalize(path)
        perm = f"fs.write:{path}"
        if not self._perms.can(perm):
            self._log("DENY", f"write {path} (missing {perm})")
            raise PermissionError("Access denied")
        self._log("ALLOW", f"write {path}")
        self.fs.write(path, content)

    # -----------------------------
    #   APP LOG
    # -----------------------------
    def log(self, msg: str):
        uid = self._user["uid"]
        print(f"[APP uid={uid}] {msg}")
