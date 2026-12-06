n = int(input())
a = list(map(int, input().split()))
res = [0] * n
i, j = 0, n - 1
for k in range(n - 1, -1, -1):
    if a[i] * a[i] > a[j] * a[j]:
        res[k] = a[i] * a[i]; 
        i += 1
    else:
        res[k] = a[j] * a[j]; 
        j -= 1
print(*res)