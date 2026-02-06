import sys

VALUES = {
    "A": 10,
    "B": 15,
    "C": 20,
    "D": 25,
    "E": 30
}

if len(sys.argv) != 2:
    sys.exit(1)

param = sys.argv[1]

if param not in VALUES:
    sys.exit(2)

# Output ONLY the value
print(VALUES[param])
