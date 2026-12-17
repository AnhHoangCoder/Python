import sys

class Invoice:
    def __init__(self, id, name, qtt, pri, dcnt):
        self.id = id
        self.name = name
        self.qtt = qtt
        self.pri = pri
        self.dcnt = dcnt
        self.total = qtt * pri - dcnt

    def __str__(self):
        return f"{self.id} {self.name} {self.qtt} {self.pri} {self.dcnt} {self.total}"

def main():
    input = sys.stdin.readline
    a = []
    for _ in range(int(input())):
        id = input().strip()
        name = input().strip()
        qtt = int(input())
        pri = int(input())
        dcnt = int(input())
        a.append(Invoice(id, name, qtt, pri, dcnt))

    a.sort(key= lambda x: -x.total)
    for x in a:
        print(x)

if __name__ == "__main__":
    main()