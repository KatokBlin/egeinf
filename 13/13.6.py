from ipaddress import*
net=ip_network('112.160.0.0/255.240.0.0',0)
ans=0
for ip in net:
    b=bin(int(ip))[2::]
    if b.count('1')%5==0:
        ans+=1
print(ans)
