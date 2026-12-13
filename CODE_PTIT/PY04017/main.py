import sys

def advance(time):
    h, m = map(int, time.split(":"))
    return (h - 6) * 60 + m

class cyclist:
    def __init__(self, name, dv, end):
        self.name = name
        self.dv = dv
        a = "".join(x[0] for x in self.name.upper().split())
        b = "".join(x[0] for x in self.dv.upper().split())
        self.id = b + a

        self.minutes = advance(end)
        self.v = (120 * 60 * 2 + self.minutes) // (2 * self.minutes)

    def __str__(self):
        return f"{self.id} {self.name} {self.dv} {self.v} Km/h"

def main():
    input = sys.stdin.readline

    a = []
    for _ in range(int(input())):
        name = input().strip()
        dv = input().strip()
        end = input().strip()
        a.append(cyclist(name, dv, end))

    a.sort(key= lambda x : x.minutes)
    for x in a:
        print(x)

if __name__ == "__main__":
    main()