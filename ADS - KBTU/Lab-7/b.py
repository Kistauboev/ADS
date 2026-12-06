n = int(input())
l = list(map(int, input().split()))
m = int(input())
r = list(map(int, input().split()))
res = []
i = j = 0
while i < n and j < m:
    if l[i] <= r[j]:
        res.append(l[i]); i += 1
    else:
        res.append(r[j]); j += 1
res.extend(l[i:])
res.extend(r[j:])
print(*res)