import re
from collections import Counter

cnt = Counter()
for _ in range(int(input())):
    cnt.update(w for w in re.split("[^a-z0-9]+", input().lower()) if w)

for w in sorted(cnt, key=lambda x: (-cnt[x], x)):
    print(w, cnt[w])