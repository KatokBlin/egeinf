f=[0]*43000
g=[0]*43000
for n in range(43000):
    if n<=9:
        g[n]=3*n
    else:
        g[n]=g[n-4]+2
for n in range(43000):
    f[n]=g[n-1]+g[n-3]
print(f[42999])
