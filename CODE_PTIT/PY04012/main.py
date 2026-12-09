import sys

class Student:
    def __init__(self, id, name, lop):
        self.id = id
        self.name = name
        self.lop = lop
        self.point = 10

    def __str__(self):
        p = max(0, self.point)
        s = f"{self.id} {self.name} {self.lop} {p}"
        if p == 0:
            s += " KDDK"
        return s

def main():
    input = sys.stdin.readline

    t = int(input())
    dist = {}
    for _ in range(t):
        id = input().strip()
        name = input().strip()
        lop = input().strip()
        dist[id] = Student(id, name, lop)

    for _ in range(t):
        a, b = input().split()
        for x in b:
            if x == 'v':
                dist[a].point -= 2
            elif x == 'm':
                dist[a].point -= 1

    for s in dist.values():
        print(s)

if __name__ == "__main__":
    main()