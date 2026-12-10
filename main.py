import os
from bisect import*
i=os.listdir('/input')[0]
a=map(int,open('/input/'+i).read().split());n=next
f=open('/output/'+i[:-2]+'out','w')
for _ in[0]*n(a):
 b=[]
 for _ in[0]*n(a):
  k=bisect_left(b,x:=n(a));b[k:k+1]=[x]
 print(len(b),file=f)
