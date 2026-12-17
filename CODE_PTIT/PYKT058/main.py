import sys

def dfs(u, adj, visited, deleted):
    visited[u] = True

    for v in adj[u]:
        if v == deleted or visited[v]:
            continue

        dfs(v, adj, visited, deleted)

def main():
    data = sys.stdin.read().split()

    t = int(data[0])
    idx = 1

    for _ in range(t):
        n, m, u, v = map(int, data[idx: idx + 4]); idx += 4

        adj = [[] for _ in range(n + 1)]
        for _ in range(m):
            x, y = map(int, data[idx: idx + 2]); idx += 2
            adj[x].append(y)

        ans = 0

        for x in range(1, n + 1):
            if x == u or x == v:
                continue

            visited = [False] * (n + 1)
            dfs(u, adj, visited, x)

            if not visited[v]:
                ans += 1

        print(ans)

if __name__ == "__main__":
    main()