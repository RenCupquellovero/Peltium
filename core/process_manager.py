import uuid

class VirtualProcess:
    def __init__(self, user: dict, entry, sandbox):
        self.pid = uuid.uuid4().hex
        self.user = user
        self.entry = entry
        self.sandbox = sandbox

    def run(self):
        self.entry(self.sandbox)

class ProcessManager:
    def __init__(self):
        self.processes: dict[str, VirtualProcess] = {}

    def spawn(self, user: dict, entry, sandbox) -> str:
        proc = VirtualProcess(user, entry, sandbox)
        self.processes[proc.pid] = proc
        proc.run()
        return proc.pid
