# setup.py
import json
import zipfile
import urllib.request
from pathlib import Path
from argon2 import PasswordHasher

ph = PasswordHasher()

CONFIG_DIR = Path("config")
FS_APP_DIR = Path("fs/app")
FS_HOME_DIR = Path("fs/home")
USERS_FILE = CONFIG_DIR / "users.json"
GROUPS_FILE = CONFIG_DIR / "groups.json"
SYSTEM_FILE = CONFIG_DIR / "system.json"
OTA_FILE = CONFIG_DIR / "OTA"

STORE_URL = "https://github.com/LwkRenCup/Peltium-Store/releases/download/v0.1.0/store.zip"

def ask(prompt, default=None):
    val = input(f"{prompt} ").strip()
    return val if val else default

def yesno(prompt, default="n"):
    val = input(f"{prompt} [y/N] ").strip().lower()
    if not val:
        val = default
    return val == "y"

def create_groups():
    print("\n=== Creating groups.json ===")

    groups = {
        "groups": {
            "admins": {
                "gid": 0,
                "permissions": ["*"]
            },
            "users": {
                "gid": 1000,
                "permissions": []
            }
        }
    }

    GROUPS_FILE.write_text(json.dumps(groups, indent=4))
    print("groups.json written.")

def create_users():
    print("\n=== Create Main User ===")
    username = ask("Choose username:", "user")
    password = ask("Choose password:")
    encoded = ph.hash(password)

    print("\nUser permission level:")
    print("1) Full system access (admin)")
    print("2) Restricted to home directory only")
    choice = ask("Choose 1 or 2:", "2")

    if choice == "1":
        uid = 0
        gid = 0
        perms = ["*"]
    else:
        uid = 1000
        gid = 1000
        perms = [
            f"fs.read:/home/{username}",
            f"fs.write:/home/{username}"
        ]

    # crea home directory
    home_path = FS_HOME_DIR / username
    home_path.mkdir(parents=True, exist_ok=True)

    # crea admin user automatico
    print("\n=== Creating Admin User (for adlaunch) ===")
    admin_pass = ask("Choose admin password:", "admin")
    admin_encoded = ph.hash(admin_pass)

    admin_home = FS_HOME_DIR / "admin"
    admin_home.mkdir(parents=True, exist_ok=True)

    users = {
        "users": {
            username: {
                "uid": uid,
                "gid": gid,
                "password": f"argon2id:{encoded}",
                "permissions": perms
            },
            "admin": {
                "uid": 0,
                "gid": 0,
                "password": f"argon2id:{admin_encoded}",
                "permissions": ["*"]
            }
        }
    }

    USERS_FILE.write_text(json.dumps(users, indent=4))
    print(f"User '{username}' created.")
    print("Admin user 'admin' created.")

def install_store():
    print("\n=== Installing Official App Store ===")

    FS_APP_DIR.mkdir(parents=True, exist_ok=True)
    store_dir = FS_APP_DIR / "store"
    store_dir.mkdir(exist_ok=True)

    zip_path = Path("store.zip")

    print(f"Downloading store from {STORE_URL} ...")
    urllib.request.urlretrieve(STORE_URL, zip_path)

    print("Extracting...")
    with zipfile.ZipFile(zip_path, "r") as z:
        z.extractall(store_dir)

    zip_path.unlink()
    print("Store installed in fs/app/store.")

def create_system_config(store_enabled, ota_enabled):
    print("\n=== Writing system.json ===")

    system = {
        "store_preinstalled": store_enabled,
        "ota_enabled": ota_enabled,
        "ota_stub": True
    }

    SYSTEM_FILE.write_text(json.dumps(system, indent=4))
    print("system.json written.")

    if ota_enabled:
        OTA_FILE.write_text("OTA ENABLED (stub)\n")
        print("OTA stub created at config/OTA")

def main():
    print("Peltium Setup Wizard")
    print("====================")

    CONFIG_DIR.mkdir(exist_ok=True)
    FS_HOME_DIR.mkdir(parents=True, exist_ok=True)

    create_groups()
    create_users()

    store = yesno("Do you want the official App Store preinstalled?")
    if store:
        install_store()

    ota = yesno("Enable OTA system? (stub only for now)")
    create_system_config(store, ota)

    print("\nSetup complete.")
    print("You can now run: python main.py")

if __name__ == "__main__":
    main()
