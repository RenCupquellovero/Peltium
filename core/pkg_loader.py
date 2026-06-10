import json
import importlib.util
from pathlib import Path

class Package:
    def __init__(self, path: Path, manifest: dict):
        self.path = path
        self.manifest = manifest

    def _load_module(self, rel: str):
        full = self.path / rel
        spec = importlib.util.spec_from_file_location(full.stem, full)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    def entrypoint(self):
        mod = self._load_module(self.manifest["entry"])
        return getattr(mod, "main")

    def installer(self):
        inst = self.manifest.get("installer")
        if not inst:
            return None
        mod = self._load_module(inst)
        return getattr(mod, "install")

class PackageLoader:
    def __init__(self, root: str | Path):
        self.root = Path(root)

    def load(self, name: str) -> Package:
        pkg_path = self.root / name
        manifest = json.loads((pkg_path / "manifest.json").read_text())
        return Package(pkg_path, manifest)
