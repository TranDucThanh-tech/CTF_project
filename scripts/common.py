import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Challenge:
    def __init__(self, folder, filename):
        self.proc = subprocess.Popen(
            [sys.executable, "-u", filename],
            cwd=ROOT / "challenges" / folder,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
        )

    def readline(self):
        line = self.proc.stdout.readline()
        if not line:
            raise EOFError("chuong trinh de bai da dong")
        return line.strip()

    def read_until(self, marker):
        data = ""
        while not data.endswith(marker):
            ch = self.proc.stdout.read(1)
            if not ch:
                raise EOFError(f"khong thay {marker!r}, nhan duoc: {data!r}")
            data += ch
        return data

    def send_after(self, marker, value):
        self.read_until(marker)
        self.proc.stdin.write(f"{value}\n")
        self.proc.stdin.flush()

    def ask(self, modulus):
        """Lua chon 1: tra ve target % modulus."""
        self.send_after(">> ", 1)
        self.send_after("modulus here: ", modulus)
        return int(self.readline())

    def close(self):
        self.proc.kill()
        self.proc.wait()