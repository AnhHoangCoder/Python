import sys

def main():
    data = iter(map(int, sys.stdin.read().split()))
    n = next(data)
    m = next(data)

    adj = [[False] * (n + 1) for _ in range(n + 1)]
    for _ in range(m):
        u, v = next(data), next(data)
        adj[u][v] = adj[v][u] = True

    side = [False] * (n + 1)
    for v in range(1, n + 1):
        side[v] = (v == 1 or adj[1][v])

    for u in range(1, n + 1):
        for v in range(u + 1, n + 1):
            if adj[u][v] != (side[u] == side[v]):
                print("NO")
                return

    print("YES")

if __name__ == "__main__":
    main()