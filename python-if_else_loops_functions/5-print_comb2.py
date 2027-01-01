#!/usr/bin/python3
for num in range(100):
    if num < 10:
        print("0{}".format(num), sep = ", ")
    else:
        print("{}".format(num), sep = ", ")