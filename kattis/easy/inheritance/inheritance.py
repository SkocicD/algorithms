def k(n, o):
    if n <= p:
        if n and not p % n:
            a.append(n)
        k(n+2*o, o*10)
        k(n+4*o, o*10)


p = int(input())
a = []
k(0, 1)
print('\n'.join(map(str, sorted(a))))
