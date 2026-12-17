import sys

if len(sys.argv) < 2:
  print("Usage: python bin2hex.py <file.bin>")
  sys.exit(1)

try:
  with open(sys.argv[1], "rb") as f:
    data = f.read()
except FileNotFoundError:
  print(f"Error: File '{sys.argv[1]}' not found.")
  sys.exit(1)

for i in range(0, len(data), 16):
  chunk = " " .join(f"{b:02X}" for b in data[i:i + 16])
  print(f"{i:04X}: {chunk}")
