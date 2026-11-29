import sys
import heapq

def solve(n, x, y, z):
    INF = float('inf')
    dist = [INF] * (2 * n + 1)

    pq = [(0, 0)]
    dist[0] = 0

    while pq:
        cost, u = heapq.heappop(pq)

        if cost != dist[u]:
            continue

        if u == n:
            return cost

        if u + 1 <= 2 * n:
            v = u + 1
            new_cost = cost + x

            if new_cost < dist[v]:
                dist[v] = new_cost
                heapq.heappush(pq, (new_cost, v))

        if u > 0:
            v = u - 1
            new_cost = cost + y

            if new_cost < dist[v]:
                dist[v] = new_cost
                heapq.heappush(pq, (new_cost, v))

        if u > 0 and 2 * u <= 2 * n:
            v = 2 * u
            new_cost = cost + z

            if new_cost < dist[v]:
                dist[v] = new_cost
                heapq.heappush(pq, (new_cost, v))
    return dist[n]

def main():
    input = sys.stdin.readline

    t = int(input())
    for _ in range(t):
        n = int(input())
        x, y, z = map(int, input().split())

        print(solve(n, x, y, z))

if __name__ == "__main__":
    main()