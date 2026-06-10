# core/filesystem.py
import posixpath
from pathlib import Path

class VirtualFS:
    def __init__(self, root: str | Path):
        self.root = Path(root).resolve()

    def resolve(self, path: str, base: Path | None = None) -> Path:
        # forza stile POSIX
        clean = path.replace("\\", "/").strip()

        # normalizza POSIX
        norm = posixpath.normpath(clean)

        # "." → path corrente
        if norm == ".":
            return base or self.root

        # path assoluto virtuale
        if clean.startswith("/"):
            real = (self.root / norm.lstrip("/")).absolute()

        else:
            # path relativo
            base = base or self.root
            real = (base / norm).absolute()

        # impedisce escape dalla root
        if not str(real).startswith(str(self.root)):
            raise PermissionError("Path traversal detected")

        return real

    def read(self, path: str) -> str:
        p = self.resolve(path)
        return p.read_text()

    def write(self, path: str, content: str) -> None:
        p = self.resolve(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content)
