k=1044*2016
I=4*1024*1024*8
i=I//k
print(2**i)

k=480*768
I=60*1024*8
I=I*4//3
i=I//k
print(2**i)

k=480*768
I=200*1024*8
i=(I-k//5*2)//k
print(2**i)

k=1024*1200
I=2*1024*1024*8
i=(I-k*2)//k
print(2**i)

from math import*
k=1024*960
n=ceil(log2(2048))
v=96468992
t=280
I=k*n
print(t*v//I)

from math import*
I1=3840*2160*17
I2=1280*720*5
print((I1-I2)*120//8//1024)

k=2560*1440
I=k*22
ks=1920*1080
Is=ks*20
print((I-Is)*130//8//1024)

t=150
i=8
kan=2
d=32000
v=1600
print(t*i*kan*d//v//60)

t=3*60
i=16
d=48000
kan=4
v=3200
print(t*i*kan*d//v//60//60)

t=56*60
v=86000
kan=2
i=7*8
d=4000
print(t*v/(kan*i*d)/60)

kan=1
d=96000
i=24
t=75*60+45
z=256*1024*8
v=209715200
print((kan*d*i*t+z)//v)

kan=2
d=56000
i=15
t=27*60+27
v=367217532
n=28
Izv=kan*d*i*t
Imin=v*332
print((Imin-Izv)//(n*1024*8)+1)
