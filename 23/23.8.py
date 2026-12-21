def f(st,fi):
    if st<fi or st==9:return 0
    if st==fi:return 1
    return f(st-1,fi)+f(st-3,fi)+f(st//2,fi)
print(f(19,12)*f(12,3))
