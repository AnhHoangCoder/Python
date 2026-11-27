import sys

def palindrom(s):
    return len(s) >= 2 and s == s[::-1]

def main():
    tokens = sys.stdin.buffer.read().split()
    idx = 0

    n, m = map(int, tokens[idx:idx + 2])
    idx += 2

    a = []
    max_value = -1

    for _ in range(n):
        row = list(map(int, tokens[idx:idx + m]))
        idx += m

        for x in row:
            if palindrom(str(x)):
                max_value = max(max_value, x)

        a.append(row)

    if max_value == -1:
        print("NOT FOUND")
        return

    print(max_value)

    for i in range(n):
        for j in range(m):
            if a[i][j] == max_value:
                print(f"Vi tri [{i}][{j}]")

if __name__ == "__main__":
    main()
