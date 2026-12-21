from ipaddress import*
ip1,ip2='76.155.48.2','76.155.48.0'
k=0
for mask in range(33):
    n1=ip_network(f'{ip1}/{mask}',0)
    if n1[0]==ip_address(ip2):
        k+=1
print(k)
