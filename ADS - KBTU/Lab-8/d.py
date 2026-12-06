n = int(input())
a = list(map(int, input().split()))
res = ''
t = 0
for i in range(n):
  res += chr((a[i] - t) // 2 ** i + 97)
  t = a[i]
print(res)