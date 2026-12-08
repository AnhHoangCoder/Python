import sys
from collections import deque

def count_components(n, adj, removed):
    seen = [False] * (n + 1)
    seen[removed] = True
    comp = 0

    for s in range(1, n + 1):
        if seen[s]:
            continue

        comp += 1
        q = deque([s])
        seen[s] = True
        while q:
            u = q.popleft()
            for w in adj[u]:
                if not seen[w]:
                    seen[w] = True
                    q.append(w)
    return comp

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        n, m = map(int, data[idx: idx + 2]); idx += 2
        adj = [[] for _ in range(n + 1)]
        for i in range(m):
            u = int(data[idx]); idx += 1
            v = int(data[idx]); idx += 1

            adj[u].append(v)
            adj[v].append(u)

        base = count_components(n, adj, 0)
        best_cnt = base
        best_v = 0
        res = [0] * (n + 1)
        for v in range(1, n + 1):
            c = count_components(n, adj, v)
            if c > best_cnt:
                best_cnt = c
                best_v = v
        out.append(str(best_v))
    print("\n".join(out))

if __name__ == "__main__":
    main()