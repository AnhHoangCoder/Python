
import sys

def main():
    tokens = sys.stdin.buffer.read().split()
    n = int(tokens[0])
    a = list(map(int, tokens[1:1 + n]))

    ans = float('inf')

    for k in range(1, min(a) + 1):
        s = 0
        valid = True

        for x in a:
            b = x // (k + 1) + 1

            if x // b != k:
                valid = False
                break

            s += b

        if valid:
            ans = min(ans, s)

    print(ans)

if __name__ == "__main__":
    main()
