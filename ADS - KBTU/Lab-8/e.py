s = input()
n = len(s)
a = sorted(s[i:] for i in range(n))
res = n * (n + 1) // 2
for i in range(1, n):
  l = a[i - 1]
  r = a[i]
  j = 0
  while j < len(l) and j < len(r) and l[j] == r[j]:
    j += 1
    res -= j
print(res)