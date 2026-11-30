f=[0]*1050
for i in range(1050):
    if i==1: f[i]=1
    else: f[i]=i**2+f[i-1]
print(f[1000]-f[997])
