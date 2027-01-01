#!/usr/bin/python3
for num in range(11):
    if num < 10:
        print('0' + str(num), end = ",")
    else:
        print(num, end = ",")