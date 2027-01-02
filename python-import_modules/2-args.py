#!/usr/bin/python3
import sys
index = []
length = len(sys.argv)
if __name__ == "__main__":
    if length != 0:
        for argumets in length:
            index += 1
            print("{} arguments:".format(length))
            print("{}: {}".format(index, sys.argv[index-1]))
    else:
        print("{} arguments.".format(0))