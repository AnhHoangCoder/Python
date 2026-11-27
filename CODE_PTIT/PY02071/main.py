import sys

def solve(remain, maxV, st, res):
    if remain == 0:
        res.append("(" + " ".join(map(str, st)) + ")")
        return

    for i in range(min(remain, maxV), 0, -1):
        st.append(i)
        solve(remain - i, i, st, res)
        st.pop()

def main():
    tokens = sys.stdin.buffer.read().split()
    t = int(tokens[0])
    for i in range(1, t + 1):
        n = int(tokens[i])
        st = []
        res = []
        solve(n, n, st, res)
        print(len(res))
        print(" ".join(res))

if __name__ == "__main__":
    main()