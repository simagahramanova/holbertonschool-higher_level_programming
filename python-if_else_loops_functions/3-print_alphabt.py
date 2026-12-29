#!/usr/bin/python3
for num in range(97, 123):
    print(f"{chr(num) if chr(num) not in ("q","e") else ""}", end="")
