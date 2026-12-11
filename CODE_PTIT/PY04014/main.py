import sys
from decimal import Decimal, ROUND_HALF_UP


class Student:
    def __init__(self, ma, name, diem):
        if len(diem) != 10:
            raise ValueError("Can dung 10 diem mon hoc")
        self.ma = ma
        self.name = name
        self.diem = diem
        self.tb = self.tinh_tb()
        self.rank = self.xep_loai()

    def tinh_tb(self):
        m1, m2, m3, m4, m5, m6, m7, m8, m9, m10 = self.diem
        tb = (m1 * 2 + m2 * 2 + m3 + m4 + m5 + m6 + m7 + m8 + m9 + m10) / 12
        return tb.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)

    def xep_loai(self):
        if self.tb >= 9:
            return "XUAT SAC"
        elif self.tb >= 8:
            return "GIOI"
        elif self.tb >= 7:
            return "KHA"
        elif self.tb >= 5:
            return "TB"
        return "YEU"

    def __str__(self):
        return f"{self.ma} {self.name} {self.tb:.1f} {self.rank}"


def main():
    lines = [line.strip() for line in sys.stdin if line.strip()]
    n = int(lines[0])

    ds = []
    for i in range(n):
        ma = f"HS{i + 1:02d}"
        name = lines[1 + 2 * i]
        diem = list(map(Decimal, lines[2 + 2 * i].split()))
        ds.append(Student(ma, name, diem))

    ds.sort(key=lambda s: -s.tb)

    for s in ds:
        print(s)


if __name__ == "__main__":
    main()