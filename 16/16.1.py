f=[0]*1050
for i in range(1050):
    if i<=1: f[i]=1
    else: f[i]=f[i-1]-f[i-2]+5
print(f[1040]-f[1015])
