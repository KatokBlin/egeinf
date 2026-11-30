f=[0]*5000
for i in range(5000):
    if i<=5: f[i]=4**4
    else:
        f[i]=4*f[i-4]+4
print(f[4048]//f[4036])
