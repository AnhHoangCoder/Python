import sys

class Student:
    def __init__(self, sid, name, a, b):
        self.id = sid
        self.name = name
        self.dtb = ((a if a <= 10 else a / 10) + (b if b <= 10 else b / 10)) / 2
        if self.dtb >= 9.5: #Đề bịp 
            self.type = "XUAT SAC"
        elif self.dtb >= 8:
            self.type = "DAT"
        elif self.dtb >= 5:
            self.type = "CAN NHAC"
        else:
            self.type = "TRUOT"

    def __str__(self):
        return f"{self.id} {self.name} {round(self.dtb, 2):.2f} {self.type}"

def main():
    n = int(input())
    a = []
    for i in range(1, n + 1):
        name = input()
        dlt = float(input())
        dth = float(input())
        a.append(Student(f"TS0{str(i)}", name, dlt, dth))

    for x in sorted(a, key=lambda x: -x.dtb):
        print(x)

if __name__ == "__main__":
    main()