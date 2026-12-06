import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    a = data[1:1 + n]
    a = list(map(int, a))


    vals = sorted(set(a))
    rank = {v: i + 1 for i, v in enumerate(vals)}
    size = len(vals)
    tree = [0] * (size + 1)

    cnt = 0
 
    for x in reversed(a):
        r = rank[x] - 1         
        while r > 0:
            cnt += tree[r]
            r &= r - 1
        r = rank[x]
        while r <= size:
            tree[r] += 1
            r += r & -r

    print(cnt)

main()