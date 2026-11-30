import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()

    t = int(data[0])
    idx = 1
    out = []
    dirs = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]

    for _ in range(t):
        xA, yA, xB, yB = map(int, data[idx: idx + 4]); idx += 4

        n = int(data[idx]); idx += 1

        dist = {}

        for _ in range(n):
            x, y1, y2 = map(int, data[idx: idx + 3]); idx += 3
            for y in range(y1, y2 + 1):
                dist[(x, y)] = -1

        A, B = (xA, yA), (xB, yB)
        dist[A] = 0
        queue = deque([A])

        while queue:
            cur = queue.popleft()
            if cur == B:
                break
            x, y = cur
            d = dist[cur] + 1
            for dx, dy in dirs:
                nxt = (x + dx, y + dy)
                if dist.get(nxt) == -1:
                    dist[nxt] = d
                    queue.append(nxt)

        out.append(str(dist[B]))
    print("\n".join(out))

if __name__ == "__main__":
    main()