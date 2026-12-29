#!/usr/bin/python3
def islower(c):
    if 97 <= ord(c) <= 122:
        print(f"{c} => lower")
    else:
        print(f"{c} => upper")
