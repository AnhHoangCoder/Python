import sys

def main():
    input = sys.stdin.readline

    res = []
    for _ in range(int(input())):
        s = "".join(c for c in input() if c in "()")
        idx = 0
        stack = []
        tmp = []
        for c in s:
            if c == '(':
                idx += 1
                stack.append(idx)
                tmp.append(idx)
            else:
                tmp.append(stack.pop())

        res.append(" ".join(map(str, tmp)))
    print("\n".join(res))

if __name__ == "__main__":
    main()