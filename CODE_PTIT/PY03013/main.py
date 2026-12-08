import sys

def count(n):
    res = [0] * 10

    if n < 0:
        return res

    p = 1
    while p <= n:
        hight = n // (p * 10)
        cur = (n // p) % 10
        low = n % p

        for d in range(1, 10):
            res[d] += hight * p
            if d < cur:
                res[d] += p
            elif d == cur:
                res[d] += low + 1

        if hight >= 1:
            res[0] += (hight - 1) * p
            if cur > 0:
                res[0] += p
            else:
                res[0] += low + 1
        p *= 10
    res[0] += 1
    return res

def main():
    input = sys.stdin.readline

    for _ in range(int(input())):
        a, b = map(int, input().split())
        fa = count(a - 1)
        fb = count(b)

        print(" ".join(str(fb[d] - fa[d]) for d in range(10)))

if __name__ == "__main__":
    main()