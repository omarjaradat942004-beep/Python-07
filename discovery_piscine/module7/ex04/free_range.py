#!/usr/bin/python3

import sys

if (len(sys.argv) != 3 or sys.argv[1] >= sys.argv[2]):
    print("none")

else:
    lst = []
    for index in range(int(sys.argv[1]),int(sys.argv[2]) + 1):
        lst.append(index)
    print(lst)


        

