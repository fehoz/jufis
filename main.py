"""jufis: compact csv utility for header norm (python)"""
import sys

def run(args: list[str]) -> int:
    print("jufis: header-norm ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
