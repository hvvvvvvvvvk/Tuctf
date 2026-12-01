#!/usr/bin/env python3
"""Local practice reverse-engineering challenge.
The program checks a flag you type. Find the flag without guessing."""
import sys

T = [0x0e, 0xfe, 0x46, 0x1b, 0xe8, 0xaa, 0x41, 0xd2, 0x8d, 0x31, 0x09, 0x75, 0x42, 0xdd, 0x9f, 0x53, 0xdb, 0x72, 0xc1, 0xc0, 0x90, 0x04, 0xd0, 0x86, 0x1d, 0xc8, 0x70, 0xfd, 0x92, 0xe6, 0xdb, 0x86, 0x0c]

def check(s):
    if len(s) != len(T):
        return False
    acc = 0x5a
    for i, ch in enumerate(s):
        v = ((ord(ch) ^ acc) + i * 3) & 0xff
        if v != T[i]:
            return False
        acc = (acc + ord(ch)) & 0xff
    return True

if __name__ == "__main__":
    guess = input("Enter the flag: ").strip()
    print("Correct!" if check(guess) else "Wrong.")
