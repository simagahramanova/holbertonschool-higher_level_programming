#!/usr/bin/python3
string=""
for i in range (90, 64, -1):
    if i % 2==0:
        string+=chr(i)
    else:
        string+=chr(i+33)
print("{}".format(string))
  
