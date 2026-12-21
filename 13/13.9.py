from ipaddress import*
ip1,ip2='154.201.208.17','154.201.192.0'
for mask in range(33):
    n1=ip_network(f'{ip1}/{mask}',0)
    n2=ip_network(f'{ip2}/{mask}',0)
    if n1.network_address==n2.network_address:
        print(f'/{mask}',n1.netmask)
