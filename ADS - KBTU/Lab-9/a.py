A = input()
B = input()

if B in A:
    print(1)
else:
    s = A
    count = 1

    while len(s) < len(B) + len(A):
        s += A
        count += 1

        if B in s:
            print(count)
            break
    else:
        print(-1)