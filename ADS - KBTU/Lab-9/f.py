s = input()
p = input()

pi = [0] * len(p)

for i in range(1, len(p)):
    j = pi[i - 1]
    while j and p[i] != p[j]:
        j = pi[j - 1]
    if p[i] == p[j]:
        j += 1
    pi[i] = j

res = []
j = 0

for i in range(len(s)):
    while j and s[i] != p[j]:
        j = pi[j - 1]
    if s[i] == p[j]:
        j += 1
    if j == len(p):
        res.append(i - len(p) + 2)
        j = pi[j - 1]

print(len(res))
print(*res)