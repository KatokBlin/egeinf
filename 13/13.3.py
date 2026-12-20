from ipaddress import*
net=ip_network('98.71.254.171/255.248.0.0',0)
for ip in net:
    b=bin(int(ip))
    if b.count('1')%7==0:
        print(ip)
        break
