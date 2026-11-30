f=[0]*11000
for i in range(11000-1,0,-1):
    if i>10000: f[i]=i
    else: f[i]=5*f[i+3]
print(f[4625]//f[4640])
