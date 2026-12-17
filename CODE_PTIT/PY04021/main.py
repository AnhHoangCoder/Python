import sys

class Player:
    def __init__(self, id, name, cin, cout):
        self.id = id
        self.name = name
        self.time = self.toMinutes(cout) - self.toMinutes(cin)

    @staticmethod
    def toMinutes(s):
        h, m = map(int, s.split(":"))
        return h * 60 + m

    def __str__(self):
        return f"{self.id} {self.name} {self.time // 60} gio {self.time % 60} phut"

def main():
    input = sys.stdin.readline
    a = []
    for _ in range(int(input())):
        id = input().strip()
        name = input().strip()
        cin = input().strip()
        cout = input().strip()
        a.append(Player(id, name, cin, cout))

    a.sort(key= lambda x: -x.time)
    for x in a:
        print(x)

if __name__ == "__main__":
    main()