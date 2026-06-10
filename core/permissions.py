# core/permissions.py
import os

class PermissionEngine:
    def __init__(self, user, group):
        # "val": copie immutabili dei permessi
        self._user_perms = tuple(user.get("permissions", []))
        self._group_perms = tuple(group.get("permissions", []))

    def can(self, perm: str) -> bool:
        up = self._user_perms
        gp = self._group_perms

        # wildcard globale
        if "*" in up or "*" in gp:
            return True

        # permesso esatto
        if perm in up or perm in gp:
            return True

        # permesso directory → accesso ricorsivo
        try:
            action, path = perm.split(":", 1)
        except ValueError:
            return False

        path = os.path.normpath(path)

        for p in up + gp:
            if not p.startswith(action + ":"):
                continue

            base = os.path.normpath(p.split(":", 1)[1])

            if path == base or path.startswith(base + "/"):
                return True

        return False
