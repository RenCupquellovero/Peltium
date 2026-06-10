# Peltium — the OS that isn’t an OS

Peltium is a small, self‑contained environment that behaves like an operating system without actually being one.  
It provides users, groups, permissions, a virtual filesystem, isolated applications, an app launcher, and an optional app store.  
It runs entirely in Python, but it is structured enough to be used as a minimal OS‑like workspace.

Peltium is designed to be practical and usable, not just experimental.

---

## What Peltium Is

Peltium offers:

- a virtual filesystem with strict isolation  
- a permission‑based sandbox  
- user and group management  
- an admin account for privileged actions  
- an application execution system  
- installable apps stored in `/app/<id>`  
- per‑user home directories  
- a setup wizard that initializes everything  
- an optional official App Store  
- an OTA system placeholder for future updates  

It is not a kernel or a VM, but it behaves close enough for many tasks.

---

## Dependencies

Peltium keeps requirements minimal:

- Python 3.10 or newer  
- `argon2-cffi` for password hashing  
- Internet connection only if you choose to install the official Store during setup  

Install the only dependency:

```bash
pip install argon2-cffi
```

---

## Implemented Features

### Users & Groups
- Main user (admin or restricted)
- Automatic admin user for privileged commands
- Home directories created automatically
- Group definitions stored in JSON
- Configurable permission sets

### Security
- Argon2id password hashing
- Permission‑based sandboxing
- POSIX‑style virtual filesystem (even on Windows)
- Path traversal protection
- App‑level isolation
- UID/GID switching for app execution

### Virtual Filesystem
- `/app/<id>` for installed apps  
- `/home/<user>` for user data  
- Normalized POSIX paths across platforms  
- Safe path resolution and root isolation  

### Application System
- Execution of apps inside the sandbox  
- Admin‑level execution via `adlaunch`  
- Optional official App Store (downloaded from GitHub)  
- Store installs apps into the virtual FS  

### Setup Wizard
- Creates users, groups, and home directories  
- Lets you choose permission level for the main user  
- Installs the Store if selected  
- Enables OTA stub if selected  
- Generates all required config files  

---

## Upcoming Features

- Real OTA updates with signatures and rollback  
- Signed app packages  
- Network permission model  
- Process simulation and IPC  
- Improved CLI (history, autocomplete, built‑in utilities)
- User switching without having to reboot Peltium
- More built‑in commands  

---

## Known Missing Things

Peltium includes a kernel‑like core, a sandbox, a VFS, an app store, a permission engine, and multi‑user support.

But somehow, despite all that, i built the os without a `cat` command.  


---

## License

I chose GPLv3 for this project, as i think that it is the best license for this project.
