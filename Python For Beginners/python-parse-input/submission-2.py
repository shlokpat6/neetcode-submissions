from typing import List

def read_integers() -> List[int]:
    vals = input().split(",")
    for x in range(len(vals)):
        vals[x] = int(vals[x])
    return vals

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
