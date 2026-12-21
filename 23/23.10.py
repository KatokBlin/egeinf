def f(st,fi):
    if st<fi or st==73:return 0
    if st==fi:return 1
    return f(st-3,fi)+f(st-8,fi)+f(st//2,fi)
print(f(76,41)*f(41,12))
