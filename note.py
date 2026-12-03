en
conf t
no ip domain-lookup
hostname ST-R2

int g0/0
ip add 192.168.195.254 255.255.255.0
no sh

int s0/0/0
ip add 172.26.253.21 255.255.255.252
no sh
exit


router ospf 34
network 172.26.253.20 0.0.0.3 area 0
network 192.168.195.0 0.0.0.255 area 0
passive-interface g0/0

ip dhcp excluded-address 192.168.195.1 192.168.195.14
ip dhcp excluded-address 192.168.195.73 192.168.195.254

ip dhcp pool kekhalozat
network 192.168.195.0 255.255.255.0
default-router 192.168.195.254
dns-server 192.168.195.254

end
wr


#######################################################
en
conf t
no ip domain-lookup

int s0/0/0
ip add 172.26.253.22 255.255.255.252
clock rate 64000
no sh

int g0/0
ip add 172.24.193.237 255.255.255.252
no sh
exit

router ospf 34
network 172.24.193.236 0.0.0.3 area 0
network 172.26.253.20 0.0.0.3 area 0

end
wr


#######################################################
en
conf t
no ip domain-lookup

int s0/0/0
ip add 172.23.179.133 255.255.255.252
no sh

int g0/0
ip add 172.24.193.238 255.255.255.252
no sh
exit

router ospf 34
network 172.24.193.236 0.0.0.3 area 0
network 172.23.179.132 0.0.0.3 area 0

end
wr

#######################################################

en
conf t
no ip domain-lookup

int g0/0
ip add 10.160.255.254 255.255.0.0
no sh

int s0/0/0
ip add 172.23.179.134 255.255.255.252
clock rate 64000
no sh
exit

router ospf 34
network  172.23.179.132 0.0.0.3 area 0
network 10.160.0.0 0.0.255.255 area 0
passive-interface g0/0
exit



ip dhcp excluded-address 10.160.0.1 10.160.1.146
ip dhcp excluded-address 10.160.2.53 10.160.255.254

ip dhcp pool zoldhalozat
network 10.160.0.0 255.255.0.0
default-router 10.160.255.254
dns-server 10.160.255.254
end 
wr



#######################################################
en
conf t
no ip domain-lookup

int g0/0
ip add 192.168.44.254 255.255.255.0
no sh


int g0/1
ip add 172.20.43.253 255.255.255.252
no sh


ip dhcp excluded-address 192.168.44.1 192.168.44.60
ip dhcp excluded-address 192.168.44.86 192.168.44.254

ip dhcp pool jobbhalozat
network 192.168.44.0 255.255.255.0
default-router 192.168.44.254
dns-server 192.168.44.254

ip route 172.18.159.248 255.255.255.252 172.20.43.254
ip route 172.17.175.4 255.255.255.252 172.20.43.254
ip route 10.64.0.0 255.255.0.0 172.20.43.254

end
wr


#######################################################
en
conf t

no ip domain-lookup

int s0/0/0
ip add 172.18.159.249 255.255.255.252
no sh 

int g0/1
ip add 172.20.43.254 255.255.255.252
no sh

ip route 172.17.175.4 255.255.255.252 172.18.159.250
ip route 10.64.0.0 255.255.0.0 172.18.159.250
ip route 192.168.44.0 255.255.255.0 172.20.43.253

end
wr

#######################################################
en
conf t

no ip domain-lookup

int g0/1
ip add 172.17.175.5 255.255.255.252
no sh

int s0/0/0
ip add 172.18.159.250 255.255.255.252
clock rate 64000
no sh
exit

ip route 10.64.0.0 255.255.0.0 172.17.175.6
ip route 172.20.43.252 255.255.255.252 172.18.159.249
ip route 192.168.44.0 255.255.255.0 172.18.159.249

end 
wr

#######################################################

en
conf t

no ip domain-lookup

int g0/1
ip add 172.17.175.5 255.255.255.252
no sh

int s0/0/0
ip add 172.18.159.250 255.255.255.252
clock rate 64000
no sh
exit

ip route 10.64.0.0 255.255.0.0 172.17.175.6
ip route 172.20.43.252 255.255.255.252 172.18.159.249
ip route 192.168.44.0 255.255.255.0 172.18.159.249

end 
wr



#######################################################
en
conf t
no ip domain-lookup

int g0/0
ip add 10.64.255.254 255.255.0.0
no sh

int g0/1
ip add 172.17.175.6 255.255.255.252
no sh

ip route 172.18.159.248 255.255.255.252 172.17.175.5
ip route 172.20.43.252 255.255.255.252 172.17.175.5
ip route 192.168.44.0 255.255.255.0 172.17.175.5

ip dhcp excluded-address 10.64.0.1 10.64.6.190
ip dhcp excluded-address 10.64.7.61 10.64.255.254

ip dhcp pool balhalozat
network 10.64.0.0 255.255.0.0
default-router 10.64.255.254
dns-server 10.64.255.254
end
wr



#######################################################
en
conf t
no ip domain-lookup

vtp mode client
vtt domain EGER
vtp password sarga75




int g0/2
switchport mode trunk
exit

int f0/1
sw mo acc
sw acc vlan 573

int f0/2
sw mo acc
sw acc vlan 670

int f0/3
sw mo acc
sw acc vlan 985
exit

int vlan 985
ip add 10.10.0.3 255.255.0.0
no sh
end
wr
#######################################################
en
conf t
no ip domain-lookup

vtp mode client
vtp domain EGER
vtp password sarga75



int g0/1
switchport mode trunk
exit

int g0/2
switchport mode trunk
exit

int f0/1
sw mo acc
sw acc vlan 573

int f0/2
sw mo acc
sw acc vlan 670

int f0/3
sw mo acc
sw acc vlan 985
exit

int vlan 670
ip add 10.10.0.2 255.255.0.0
no sh
end
wr
#######################################################
en
conf t
no ip domain-lookup

vtp mode server
vtp domain EGER
vtp password sarga75

vlan 670
name TANAR
vlan 985
name BESZERZES
vlan 573
name OKTATO

int g0/1
switchport mode trunk
exit

int f0/1
sw mo acc
sw acc vlan 573

int f0/2
sw mo acc
sw acc vlan 670

int f0/3
sw mo acc
sw acc vlan 985
exit

int vlan 1
ip add 10.10.0.1 255.255.0.0
no sh
end
wr
