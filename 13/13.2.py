from ipaddress import*
net=ip_network('102.162.200.51/255.255.255.0',0)
print(sum(net[-2].packed))
