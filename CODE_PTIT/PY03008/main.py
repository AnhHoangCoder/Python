import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    deg = [0] * (n + 1)

    for i in range(n - 1):
        u = int(data[1 + 2 * i])
        v = int(data[2 + 2 * i])
        deg[u] += 1
        deg[v] += 1

    if n == 2:
        print("No")
    else:
        print("Yes" if max(deg) == n - 1 else "No")

if __name__ == "__main__":
    main()