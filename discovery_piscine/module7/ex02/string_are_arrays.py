#!/usr/bin/python3

import sys

if (len(sys.argv) != 2 or sys.argv[1].find("z") == -1):
    print("none")

else:
    for index in range(sys.argv[1].count("z")):
        print("z", end="")
    print()

    

