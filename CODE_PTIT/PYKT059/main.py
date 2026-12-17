import sys

def dfs(u, visited, adj):
    visited[u] = True

    for v in adj[u]:
        if not visited[v]:
            dfs(v, visited, adj)
            
def main():
    data = sys.stdin.read().split()
    idx = 0

    n, m, x = map(int, data[idx: idx + 3]); idx += 3
    adj = [[] for _ in range(n + 1)]
    for _ in range(m):
        u, v = map(int, data[idx: idx + 2]); idx += 2
        adj[u].append(v)
        adj[v].append(u)

    visited = [False] * (n + 1)
    dfs(x, visited, adj)

    for i in range(1, n + 1):
        if not visited[i]:
            print(i)

if __name__ == "__main__":
    main()