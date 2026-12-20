from ipaddress import*
ip1,ip2='192.168.12.207','192.168.15.10'
for mask in range(32, -1, -1):
    n1=ip_network(f'{ip1}/{mask}',0)
    n2=ip_network(f'{ip2}/{mask}',0)
    if n1.network_address==n2.network_address:
        print(f'/{mask}',n1.netmask)
        break
