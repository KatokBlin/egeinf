from ipaddress import*
net=ip_network('136.36.240.16/255.255.255.248',0)
ans=0
for ip in net:
    b=bin(int(ip))[2::]
    if '101' not in b:
        ans+=1
print(ans)
