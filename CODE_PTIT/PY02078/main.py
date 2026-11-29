import sys

def main():
    input = sys.stdin.readline

    t = int(input())
    for _ in range(t):
        n = int(input())
        a = []
        b = []

        for _ in range(n):
            x, y = map(float, input().split())
            a.append(x)
            b.append(y)

        dp = [1] * n

        for i in range(n):
            for j in range(i):
                if a[i] > a[j] and b[i] < b[j]:
                    dp[i] = max(dp[i], dp[j] + 1)

        print(max(dp))

if __name__ == "__main__":
    main()