A = input()
B = input()

print((B + B).find(A) if A in B + B[:-1] else -1)