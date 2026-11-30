f=[0]*10001
for i in range(10001):
    if i<=3: f[i]=i
    else:
        if i%2!=0:
            f[i]=2*i+f[i-2]
        else:
            f[i]=i**2+f[i-1]
print(f[10000]-f[9995])
