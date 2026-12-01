import sys

def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def main():
    data = sys.stdin.buffer.read().split()

    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        n = int(data[idx]); idx += 1
        a = set()

        for _ in range(n):
            a.add((int(data[idx]), int(data[idx + 1])))
            idx += 2

        a = sorted(a)

        if len(a) < 3:
            out.append("0.000")
            continue

        lower = []
        for p in a:
            while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
                lower.pop()
            lower.append(p)

        upper = []
        for p in reversed(a):
            while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
                upper.pop()
            upper.append(p)

        hull = lower[:-1] + upper[:-1]

        s = 0
        k = len(hull)

        for i in range(k):
            x1, y1 = hull[i]
            x2, y2 = hull[(i + 1) % k]
            s += x1 * y2 - x2 * y1

        out.append(f"{abs(s) / 2:.3f}")
    print("\n".join(out))

if __name__ == "__main__":
    main()