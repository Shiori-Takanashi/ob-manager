from config.paths import ROOT, OUT, OUT_FILE, DEBUG, DEBUG_FILE
from common.dubug_log import log_debug


def main():
    print("=== Debugging config/paths.py ===")
    print(f"{ROOT}")
    print(f"{OUT}")
    print(f"{OUT_FILE}")
    print(f"{DEBUG}")
    print(f"{DEBUG_FILE}")


if __name__ == "__main__":
    main()
