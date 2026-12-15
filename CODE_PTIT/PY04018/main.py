import sys

class Teacher:
    def __init__(self, id, name, admission, newScore, technicalScore):
        self.id = id
        self.name = name
        self.admission = admission
        self.adm = self.admissionScore()
        self.sj = self.subject()
        self.newScore = newScore
        self.tech = technicalScore

    def admissionScore(self):
        tmp = self.admission[1]
        if tmp == "1":
            return 2.0
        elif tmp == "2":
            return 1.5
        elif tmp == "3":
            return 1.0
        else:
            return 0.0

    def subject(self):
        tmp = self.admission[0]
        if tmp == "A":
            return "TOAN"
        elif tmp == "B":
            return "LY"
        else:
            return "HOA"

    def totalScore(self):
        return self.newScore * 2.0 + self.tech + self.adm

    def res(self):
        tmp = self.totalScore()
        return "TRUNG TUYEN" if tmp >= 18.0 else "LOAI"

    def __str__(self):
        return f"{self.id} {self.name} {self.sj} {self.totalScore():.1f} {self.res()}"

def main():
    input = sys.stdin.readline

    a = []
    for i in range(1, int(input()) + 1):
        id = f"GV{i:02d}"
        name = input().strip()
        admission = input().strip()
        newScore = float(input())
        technicalScore = float(input())
        a.append(Teacher(id, name, admission, newScore, technicalScore))

    a.sort(key= lambda x : -x.totalScore())
    for x in a:
        print(x)

if __name__ == "__main__":
    main()