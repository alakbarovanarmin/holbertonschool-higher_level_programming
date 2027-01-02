#!/usr/bin/python3
import hidden_4
if __name__ == "__main__":
    for index in range(len(dir(hidden_4))):
        if dir(hidden_4)[index].startswith("__"):
            continue
        else:
            print("{}".format(dir(hidden_4)[index]))
