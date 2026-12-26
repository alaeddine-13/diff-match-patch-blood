import random,sys
R=random.Random(int(sys.argv[1])); cases=[]
def text():
    mode=R.randrange(4)
    al=R.choice(['ab','abc \n','abcdefgh .\n\r-','aé %ñ\n\t .,AB12'])
    if mode==0: return ''.join(R.choice(al) for _ in range(R.randrange(0,12)))
    if mode==1: return ''.join(R.choice(al) for _ in range(R.randrange(0,120)))
    lines=[''.join(R.choice(al.replace('\n','') or 'a') for _ in range(R.randrange(0,14)))+'\n' for _ in range(R.randrange(1,9))]
    return ''.join(R.choice(lines) for _ in range(R.randrange(1,60 if mode==3 else 20)))
def mutate(s):
    a=list(s)
    for _ in range(R.randrange(0,9)):
        i=R.randrange(len(a)+1); k=R.choice('idrm'); n=R.choice([1,1,2,3,8,40,90])
        junk=[R.choice('abxyz \n.é') for _ in range(n)]
        if k=='i': a[i:i]=junk
        elif k=='d': del a[i:i+n]
        elif k=='r': a[i:i+n]=junk
        else: a[i:i]=a[R.randrange(len(a)+1):][:n]
    return ''.join(a)
for _ in range(int(sys.argv[2])):
    a=text(); b=mutate(a) if R.random()<0.85 else text(); c=mutate(a)
    if a and R.random()<0.8:
        i=R.randrange(len(a)); p=list(a[i:i+R.randrange(1,32)])
        for _ in range(R.randrange(0,4)):
            if p: p[R.randrange(len(p))]=R.choice('abxq')
        p=''.join(p)
    else: p=''.join(R.choice('abc') for _ in range(R.randrange(0,10)))
    cases.append('\x1f'.join([a,b,c,p,str(R.randrange(0,len(a)+20)),R.choice('01')]))
open('data/fuzz','w',encoding='utf-8',newline='').write('\x1e'.join(cases))
