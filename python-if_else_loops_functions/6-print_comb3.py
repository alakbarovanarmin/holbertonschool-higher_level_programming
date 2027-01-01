#!/usr/bin/python3
for a in range(10):
    for b in range(10):
        if "{}{}".format(a,b) < "{}{}".format(b, a):
            print("{}{}".format(a,b), end = ", " if a < 8 else "\n")
