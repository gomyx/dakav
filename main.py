"""dakav - alpha form for color values, in Python"""
import sys

def run(args: list[str]) -> int:
    print("dakav: alpha-form ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
