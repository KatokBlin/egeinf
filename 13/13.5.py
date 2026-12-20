from ipaddress import*
net=ip_network('10.22.44.0/255.255.252.0',0)
ans=0
for ip in net:
    b=bin(int(ip))[2::]
    if b.count('1')%2==0:
        ans+=1
print(ans-2)
