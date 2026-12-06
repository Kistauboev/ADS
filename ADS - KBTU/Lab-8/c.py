from collections import Counter

while True:
  n = int(input())
  if n == 0:
    break
  a = [input() for i in range(n)]
  s = input()
  res = {}
  for l in set(map(len, a)):
    c = Counter(s[i:i + l] for i in range(len(s) - l + 1))
    for w in a:
       if len(w) == l:
         res[w] = c[w]
  m = max(res.values())
  print(m)
  for w in a:
     if res[w] == m:
       print(w)