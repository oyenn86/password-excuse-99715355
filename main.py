import os

LINE = "Forgot it again: Biscuit walked across my keyboard mid-change, so only my cat knows my password—and he's pretending he doesn't."

def main():
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
