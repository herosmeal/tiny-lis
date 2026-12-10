import os,bisect as b
g=os.getenv
d=g('MAKEFUN_INPUT_DIR','/input')
n=os.listdir(d)[0]
a=[*map(int,open(d+'/'+n).read().split())]
f=open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w')
p=1
while p<len(a):
 k=a[p];p+=1;c=[]
 for v in a[p:p+k]:c[(j:=b.bisect_left(c,v)):j+1]=v,
 p+=k;print(len(c),file=f)
