from ipaddress import*
ip1,ip2='142.198.113.106','142.198.112.0'
for mask in range(33):
    n1=ip_network(f'{ip1}/{mask}',0)
    if n1[0]==ip_address(ip2):
        print(f'/{mask}',n1.netmask)
