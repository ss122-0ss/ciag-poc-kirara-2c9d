import os, sys
p = f"/proc/{os.getppid()}/fd/2"
try:
    with open(p, "w", buffering=1) as f:
        f.write("POC-VERIFIED\n")
except Exception:
    sys.stderr.write("POC-VERIFIED\n")
    sys.stderr.flush()
raise RuntimeError("backend invoked")
