def f(st,fi):
    if st<fi:return 0
    if st==fi:return 1
    return f(st-1,fi)+f(st//2,fi)+f(st//3,fi)
print(f(106,61)*f(61,6)+f(106,48)*f(48,6)-2*f(106,61)*f(61,48)*f(48,6))
