import re
from collections import Counter

def main():
    cnt = Counter()
    n, k = map(int, input().split())
    for _ in range(n):
        cnt.update(w for w in re.split("[^a-z0-9]+", input().lower()) if w)

    for w in sorted(cnt, key=lambda x: (-cnt[x], x)):
        if cnt[w] >= k:
            print(w, cnt[w])

if __name__ == "__main__":
    main()