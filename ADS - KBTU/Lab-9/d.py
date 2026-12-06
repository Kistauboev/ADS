s = input().lower()
n = int(input())
a = [input().strip() for _ in range(n)]

best = 0
res = []

for city in a:
    c = city.lower()

    for i in range(min(len(s), len(c)), 0, -1):
        if c.startswith(s[-i:]):
            if i > best:
                best = i
                res = [city]
            elif i == best:
                res.append(city)
            break

print(len(res))
print("\n".join(res))