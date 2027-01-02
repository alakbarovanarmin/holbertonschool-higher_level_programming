#!/usr/bin/python3
import sys
length = len(sys.argv)
if __name__ == "__main__":
    if length != 1 and length != 2:
        print("{} arguments:".format(length - 1))
        for index in range(1, length):
            print("{}: {}".format(index, sys.argv[index]))
            index += 1
    elif length == 2:
        print("{} argument:".format(length - 1))
        for index in range(1, length):
            print("{}: {}".format(index, sys.argv[index]))
            index += 1
    else:
        print("{} arguments.".format(0))
