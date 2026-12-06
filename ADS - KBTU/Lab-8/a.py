n = int(input())
a = [input() for i in range(2 * n)]
res = set(a)
t = 0
for s in a:
  h = 0
  p = 1
  for c in s:
    h = (h + (ord(c) - 47) * p) % 1000000007
    p = p * 11 % 1000000007
    if str(h) in res:
      print(f'Hash of string "{s}" is {h}')
      t += 1
      if t == n:
        break