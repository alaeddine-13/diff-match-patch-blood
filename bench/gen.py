import random, sys
R=random.Random(1234)
src='/home/claude/dmp/python3/tests/'
s1=open(src+'speedtest1.txt',encoding='utf-8',newline='').read()
s2=open(src+'speedtest2.txt',encoding='utf-8',newline='').read()
def w(n,t):
    assert all(ord(c)<0x10000 and c not in '\x1e\x1f' for c in t)
    open('data/'+n,'w',encoding='utf-8',newline='').write(t)
w('s1',s1); w('s2',s2)
lines=(s1+s2).splitlines(True)
l1=''.join(R.choice(lines) for _ in range(3000))
a=list(l1)
for _ in range(600):
    i=R.randrange(len(a)); k=R.choice('ids'); n=R.randint(1,12)
    if k=='i': a[i:i]=list(R.choice(lines)[:n])
    elif k=='d': del a[i:i+n]
    else: a[i:i+n]=list(R.choice(lines)[:n])
w('l1',l1); w('l2',''.join(a))
p=list(s1)
for i in range(len(p)):
    if R.random()<0.01: p[i]=R.choice('abcdefgh ')
w('pert',''.join(p))
q=[]
while len(q)<200:
    n=R.randint(8,32); i=R.randrange(len(s1)-n); pat=list(s1[i:i+n])
    for _ in range(R.randint(1,3)): pat[R.randrange(n)]=R.choice('qzxj#')
    pat=''.join(pat)
    q.append(f'{max(0,i+R.randint(-60,60))}\x1f{pat}')
open('data/queries','w',newline='').write('\x1e'.join(q))
