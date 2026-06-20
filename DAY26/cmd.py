import os

path = "."

for item in os.listdir(path):
    if os.path.isdir(item):
        print(item)