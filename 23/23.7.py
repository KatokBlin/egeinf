def f(st,fi):
    if st>fi:return 0
    if st==fi:return 1
    if '1' in str(st):
        return f(int(str(st).replace('1','3')),fi)+f(st+1,fi)
    else:
        return f(st+1,fi)
print(f(10,84))
