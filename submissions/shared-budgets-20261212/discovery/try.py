# SCRIPT: try.py
from math import cos,pi
for scale in [1,2,3,5,10]:
 def wave(p):
  v=[round(scale*cos(2*pi*j/p)) for j in range(p)]
  return [sum(x*v[(i+d)%p] for i,x in enumerate(v)) for d in range(700)]
 a,b,c=map(wave,[132,186,310])
 K=[3*x+5*y+2*z for x,y,z in zip(a,b,c)]
 H=sorted(range(1,31),key=K.__getitem__)[:12]
 base=18*K[0]+2*(sum(K[1:132])-sum(K[i] for i in H))
 tail=2*sum(max(0,x) for x in K[132:319])
 print(scale,K[0],H,base,tail,base+tail,next((i for i in range(132,700) if base+2*sum(max(0,x) for x in K[132:i+1])>=0),None))
