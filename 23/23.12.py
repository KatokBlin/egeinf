def f(st,fi):
    if st>fi or st==28 or st==36:return 0
    if st==fi:return 1
    return f(st+1,fi)+f(st+5,fi)+f(st*3,fi)
print(f(2,18)*f(18,49)+f(2,30)*f(30,49)-f(2,18)*f(18,30)*f(30,49))
