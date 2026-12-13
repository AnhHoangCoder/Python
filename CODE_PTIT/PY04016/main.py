import sys
from datetime import datetime

class Customer:
    def __init__(self, id, name, number, date_in, date_out, fee):
        self.id = id
        self.name = name
        self.number = number
        self.cnt = count_days(date_in, date_out)
        self.fee = fee
        self.total = self.total_amount()

    def total_amount(self):
        tmp = self.number[0]
        if tmp == '1':
            pri = 25
        elif tmp == '2':
            pri = 34
        elif tmp == '3':
            pri = 50
        else:
            pri = 80

        return self.cnt * pri + self.fee

    def __str__(self):
        return f"{self.id} {self.name} {self.number} {self.cnt} {self.total}"

def count_days(date_in, date_out):
    d1 = datetime.strptime(date_in, "%d/%m/%Y")
    d2 = datetime.strptime(date_out, "%d/%m/%Y")
    return (d2 - d1).days + 1

def main():
    input = sys.stdin.readline

    a = []
    t = int(input())
    for i in range(1, t + 1):
        id = f"KH{i:02d}"
        name = input().strip()
        number = input().strip()
        date_in = input().strip()
        date_out = input().strip()
        fee = int(input())
        a.append(Customer(id, name, number, date_in, date_out, fee))

    a.sort(key= lambda x: -x.total)
    for x in a:
        print(x)

if __name__ == "__main__":
    main()