#!/usr/bin/python3
import sys
index = 1
length = len(sys.argv)
if __name__ == "__main__":
    if length != 0:
        for argumets in range(length):
            print("{} arguments:".format(length))
            print("{}: {}".format(index, arguments))
            index += 1
    else:
        print("{} arguments.".format(0))