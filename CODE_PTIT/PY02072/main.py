import sys

def main():
    tokens = sys.stdin.buffer.read().split()
    n = int(tokens[0])
    a = list(map(int, tokens[1: 1 + n]))

    ans = 0
    cnt = 0

    maxValue = max(a)

    for x in a:
        if x == maxValue:
            cnt += 1
            ans = max(ans, cnt)
        else:
            cnt = 0

    print(ans)

if __name__ == "__main__":
    main()