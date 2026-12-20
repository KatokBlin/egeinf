from ipaddress import*
net=ip_network('192.168.12.207/255.192.0.0',0)
ans=net[0]
for ip in net:
    b=bin(int(ip))[2::]
    if b.count('1')==b.count('0'):
        ans=ip
print(ans)
