#!/usr/bin/python3

import sys

if (len(sys.argv) == 1):
    print("none")

else:
    print(f"parameters: {len(sys.argv) - 1}")
    for para in sys.argv[1:]:
        print(f"{para} : {len(para)}")

    
