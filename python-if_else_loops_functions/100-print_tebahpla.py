#!/usr/bin/python3
string = ""
for i in range (90, 64, -1):
    if i % 2 == 0:
        string += chr(i+32)
    else:
        string += chr(i)
print("{}".format(string), end ="")
  
