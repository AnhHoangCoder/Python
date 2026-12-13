import sys

class Customer:
    def __init__(self, id, name, idx_old, idx_new):
        self.id = id
        self.name = name
        self.idx_old = idx_old
        self.idx_new = idx_new
        self.total = self.total_amount()

    def total_amount(self):
        a = self.idx_new - self.idx_old
        if a <= 50:
            base = a * 100
            tmp = 2
        elif a <= 100:
            base = 50 * 100 + (a - 50) * 150
            tmp = 3
        else:
            base = 50 * 100 + 50 * 150 + (a - 100) * 200
            tmp =5

        return (base * (100 + tmp) + 50) // 100

    def __str__(self):
        return f"{self.id} {self.name} {self.total}"

def main():
    input = sys.stdin.readline

    t = int(input())
    a = []
    for i in range(1, t + 1):
        id = f"KH{i:02d}"
        name = input().strip()
        idx_old = int(input())
        idx_new = int(input())

        a.append(Customer(id, name, idx_old, idx_new))

    a.sort(key= lambda x: -x.total)

    for x in a:
        print(x)

if __name__ == "__main__":
    main()