import os
e=os.getenv
I=e('MAKEFUN_INPUT_DIR','/input');n,=os.listdir(I);a=open(I+'/'+n).read().split()[1:];h=open(e('MAKEFUN_OUTPUT_DIR','/output')+'/'+n[:-2]+'out','w')
while a:
 R,C=map(int,a[:2]);w=C+1;p='#'*w;s=p+'#'.join(a[2:R+2])+p;a=a[R+2:];f={s.find('S')};e=s.find('E');d=0;v=f
 while f and e not in f:d+=1;f={p+o for p in f for o in(1,-1,w,-w)if s[p+o]!='#'}-v;v|=f
 print(d*(e in f)or-1,file=h)
