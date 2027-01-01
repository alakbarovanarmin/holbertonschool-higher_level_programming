#!/usr/bin/python3
for a in range(10):
    for b in range(10):
            if "{}{}".format(a,b) < "{}{}".format(b, a):
                if a != 9:
                    print("{}{}".format(a,b), end=", ")
                else:
                    print("{}{}".format(a,b))


