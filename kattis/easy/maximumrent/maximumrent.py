#!/usr/bin/python3
a, b, m, s = map(int, open(0).read().split())
print(max([a*x+b*(m-x) for x in range(max(s-m, 1), m)]))
