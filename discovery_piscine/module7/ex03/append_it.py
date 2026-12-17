#!/usr/bin/python3

import sys

if (len(sys.argv) == 1):
    print("none")

else:
    for para in sys.argv[1:]:
        if (para.find("ism") == -1):
            new_para = para + "ism"
            print(new_para)
        else:
            pass

