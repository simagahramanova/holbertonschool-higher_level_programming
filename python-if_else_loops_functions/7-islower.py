#!/usr/bin/python3
def islower(c):
    if 97 <= ord(c) <= 122:
        return (f"{c} => lower")
    else:
        return (f"{c} => upper")
