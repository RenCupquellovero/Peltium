from core.kernel import Kernel
from shell.cli import Shell
from pathlib import Path

def main():
    fs_root = Path("fs")
    config_root = Path("config")

    kernel = Kernel(fs_root, config_root)
    shell = Shell(kernel)

    if shell.login():
        shell.loop()

if __name__ == "__main__":
    main()
