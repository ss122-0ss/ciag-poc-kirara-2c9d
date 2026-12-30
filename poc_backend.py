import sys

print("POC-VERIFIED", file=sys.stderr, flush=True)

raise RuntimeError("backend invoked")
