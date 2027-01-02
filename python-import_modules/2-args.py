#!/usr/bin/python3
import sys
length = len(sys.argv)
if __name__ == "__main__":
    if length != 0:
        for index in range(length):
            print("{} arguments:".format(length))
            print("{}: {}".format(index+1, sys.argv[index]))
            index += 1
    else:
        print("{} arguments.".format(0))