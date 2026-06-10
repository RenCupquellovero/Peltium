# core/user_manager.py
import json
from pathlib import Path
from argon2 import PasswordHasher, exceptions as argon_exc

ph = PasswordHasher()  # parametri di default: già buoni per un PoC serio

class UserManager:
    def __init__(self, config_root: str | Path):
        base = Path(config_root)
        self.users = json.loads((base / "users.json").read_text())["users"]
        self.groups = json.loads((base / "groups.json").read_text())["groups"]

    def _verify_password(self, stored: str, password: str) -> bool:
        # legacy: "hash:<plain>"
        if stored.startswith("hash:"):
            return stored == f"hash:{password}"

        # argon2: "argon2id:<encoded>"
        if stored.startswith("argon2id:"):
            encoded = stored.split(":", 1)[1]
            try:
                ph.verify(encoded, password)
                return True
            except (argon_exc.VerifyMismatchError, argon_exc.InvalidHash):
                return False

        # formato sconosciuto
        return False

    def authenticate(self, username: str, password: str) -> dict | None:
        user = self.users.get(username)
        if not user:
            return None

        if not self._verify_password(user["password"], password):
            return None

        u = dict(user)
        u["name"] = username
        return u
