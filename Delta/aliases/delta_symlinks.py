#!/usr/bin/python3
import os
import csv


with open("games/ToAddBack.txt", 'r') as f:
    data = csv.reader(f)
    print("hi")
    for row in data:
        os.symlink(f"../../scalable/games/{row[1]}", f"games/{row[0]}")
        print(f"Created link for aliases/games/{row[0]}, at scalable/games/{row[1]}")
