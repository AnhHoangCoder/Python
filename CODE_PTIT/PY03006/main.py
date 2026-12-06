import re
from collections import Counter

def main():
    cnt = Counter()
    for _ in range(int(input())):
        line = re.sub(r"\d", "", input().lower())
        cnt.update(w for w in re.split("[^a-z0-9]+", line) if w)

    for w in sorted(cnt, key=lambda x: (-cnt[x], x)):
        print(w, cnt[w])

if __name__ == "__main__":
    main()