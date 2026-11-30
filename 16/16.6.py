f=[0]*500
for i in range(499,0,-1):
    if i>400:f[i]=i**i
    else: f[i]=i+6+f[i+12]
print(f[72]-f[108])
