import sys
import re

def main():
    text = sys.stdin.read().lower()
    ans = []
    for part in re.split(r"[.?!]", text):
        s = " ".join(part.split())
        if any(c.isalnum() for c in s):
            ans.append(s[:1].upper() + s[1:])
    print("\n".join(ans))

if __name__ == "__main__":
    main()