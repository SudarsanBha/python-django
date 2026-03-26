from pathlib import Path

path = Path("filesanddirectories")
print(path.exists())

path = Path("emails")
print(path.mkdir())
print(path.exists())
print(path.rmdir())

path = Path()
print(path.glob('*.py'))
for file in path.glob("*.py"):
    print(file)

print(path.glob('*.xls'))