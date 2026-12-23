from pathlib import Path

names = ["papers", "papers/shopping.txt", "papers/2025", "shopping.txt"]

print(f"I am in: {Path.cwd().name}")
for name in names:
    path = Path(name)
    if path.is_dir():
        print(f"{name}: folder")
    elif path.is_file():
        print(f"{name}: file")
    else:
        print(f"{name}: missing")
