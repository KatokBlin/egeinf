def f(st,fi):
    if st>fi:return 0
    if st==fi:return 1
    return f(st+1,fi)+f(st+bin(st).count('1'),fi)
print(f(5,40))
