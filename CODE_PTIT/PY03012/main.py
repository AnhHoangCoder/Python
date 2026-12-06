import sys

class Student:
    def __init__(self, name, cnt_AC, cnt_submit):
        self.name = name
        self.cnt_AC = cnt_AC
        self.cnt_submit = cnt_submit

    def __str__(self):
        return f"{self.name} {self.cnt_AC} {self.cnt_submit}"

def main():
    input = sys.stdin.readline

    t = int(input())
    a = []
    for _ in range(t):
        name = input().strip()
        cnt_AC, cnt_submit = map(int, input().split())
        a.append(Student(name, cnt_AC, cnt_submit))

    for s in sorted(a, key=lambda x: (-x.cnt_AC, x.cnt_submit, x.name)):
        print(s)


if __name__ == "__main__":
    main()