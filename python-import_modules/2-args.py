#!/usr/bin/python3
import sys
index = []
length = len(sys.argv)
if __name__ == "__main__":
    if length != 0:
        for argumets in range(length):
            index += 1
            print("{} arguments:".format(length))
            print("{}: {}".format(index, arguments))
    else:
        print("{} arguments.".format(0))