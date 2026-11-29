import sys

def main():
    input = sys.stdin.readline

    t = int(input())

    for _ in range(t):
        n = int(input())
        a = []

        for _ in range(n):
            l, r = map(int, input().split())
            a.append((l, r))

        a.sort(key=lambda x : x[1])

        cnt = 0
        last = float('-inf')

        for l, r in a:
            if l >= last:
                last = r
                cnt += 1

        print(cnt)

if __name__ == "__main__":
    main()