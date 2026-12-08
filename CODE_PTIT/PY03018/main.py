import sys
from collections import deque

def main():
    data = sys.stdin.read().split()
    t = int(data[0])
    idx = 1
    out = []

    for _ in range(t):
        n, m = map(int, data[idx: idx + 2]); idx += 2
        a = []
        for _ in range(n):
            a.append(list(map(int, data[idx: idx + m])))
            idx += m

        dist = [[-1] * m for _ in range(n)]
        dist[0][0] = 0
        q = deque([(0, 0)])

        while q:
            i, j = q.popleft()
            cur = dist[i][j]

            if i == n - 1 and j == m - 1:
                break

            for di, dj in ((1, 0), (0 , 1), (1, 1)):
                ni, nj = i + di, j + dj
                if ni >= n or nj >= m:
                    continue

                d = abs(a[i][j] - a[ni][nj])
                if d == 0:
                    continue

                ti, tj = i + di * d, j + dj * d
                if ti < n and tj < m and dist[ti][tj] == -1:
                    dist[ti][tj] = cur + 1
                    q.append((ti, tj))
        
        out.append(str(dist[n - 1][m - 1]))
    print("\n".join(out))

if __name__ == "__main__":
    main()