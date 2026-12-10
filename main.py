import os,bisect as b
g=os.getenv
d=g('MAKEFUN_INPUT_DIR','/input')
n=os.listdir(d)[0]
a=[*map(int,open(d+'/'+n).read().split())]
p=1;o=[]
while p<len(a):
 k=a[p];p+=1;c=[]
 for v in a[p:p+k]:
  j=b.bisect_left(c,v);c[j:j+1]=v,
 p+=k;o+=[len(c)]
print(*o,sep='\n',file=open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w'))
# bisect tails
