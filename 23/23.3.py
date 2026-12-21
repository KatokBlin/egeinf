def f(st,fi,b=0):
    if st>fi or b>3:return 0
    if st==fi:return 1 if b==3 else 0
    if '1' in str(st):
        return f(int(str(st).replace('1','3')),fi,b+1)+f(st+1,fi,b)
    else:
        return f(st+1,fi,b)
print(f(11,94))
