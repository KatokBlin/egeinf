f=[0]*6000
for i in range(6000):
    if i==1: f[i]=1
    else:
        f[i]=(i+1)*f[i-1]
print(f[5037]//f[5034])
