import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    a = data[1: 1 + n]

    stack = []
    ans = 0
    for s in a:
        x = int(s)
        cnt = 1
        while stack and stack[-1][0] < x:
            ans += stack.pop()[1]

        if stack:
            if stack[-1][0] == x:
                ans += stack[-1][1]
                cnt += stack.pop()[1]
                if stack:
                    ans += 1
            else:
                ans += 1
        stack.append([x, cnt])
    print(ans)

if __name__ == "__main__":
    main()