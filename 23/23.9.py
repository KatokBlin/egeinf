def f(st,fi):
    if st>fi or st==14:return 0
    if st==fi:return 1
    return f(st+1,fi)+f(st*2,fi)+f(st*3,fi)
print(f(2,39))
