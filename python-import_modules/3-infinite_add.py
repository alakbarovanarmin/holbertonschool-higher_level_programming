#!/usr/bin/python3
import sys
total = 0
n_numbers = len(sys.argv)
if __name__ == "__main__":
    for num in range(1, n_numbers):
        total += int(sys.argv[num])
    print("{}".format(total))
