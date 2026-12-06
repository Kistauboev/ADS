from collections import Counter
from bisect import bisect_left

s = input()
n = len(s)
q = int(input())
a = sorted(s[i:] for i in range(n))
out = []
for i in range(q):
  l, r = map(int, input().split())
  t = s[l - 1:r]
  out.append(bisect_left(a, t + '{') - bisect_left(a, t))
print("\n".join(map(str, out)))