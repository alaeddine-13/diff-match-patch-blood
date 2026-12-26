import sys, time
sys.path.insert(0,'/home/claude/dmp/python3')
from diff_match_patch import diff_match_patch
wl,D,warm,samples,mins,out=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),sys.argv[6]
rd=lambda n:open(D+'/'+n,encoding='utf-8',newline='').read()
d=diff_match_patch(); d.Diff_Timeout=0
s1,s2,l1,l2,pert=map(rd,['s1','s2','l1','l2','pert'])
qs=[(int(a),b) for a,b in (r.split('\x1f') for r in rd('queries').split('\x1e'))]
patches=d.patch_make(s1,s2)
ld=d.diff_main(l1,l2,True); lp=d.patch_make(l1,ld)
def apply(t):
    r,f=d.patch_apply(patches,t); return r+'\n'+''.join('T' if x else 'F' for x in f)
def codec():
    a=d.diff_toDelta(ld); b=d.diff_fromDelta(l1,a); t=d.patch_toText(lp); u=d.patch_fromText(t)
    return d.diff_toDelta(b)+'\n'+d.patch_toText(u)
ops={'diff_lines_s':lambda:d.diff_main(s1,s2,True),'diff_chars_s':lambda:d.diff_main(s1,s2,False),
 'diff_lines_l':lambda:d.diff_main(l1,l2,True),'patch_make':lambda:d.patch_make(s1,s2),
 'apply_exact':lambda:apply(s1),'apply_fuzzy':lambda:apply(pert),
 'match':lambda:[d.match_main(s1,p,a) for a,p in qs],'codec':codec}
op=ops[wl]
def timed(k):
    t=time.perf_counter_ns()
    for _ in range(k): r=op()
    return time.perf_counter_ns()-t, r
end=time.perf_counter()+warm/1000; k=1
while True:
    dt,r=timed(k)
    if dt<mins*1e6: k*=2
    if time.perf_counter()>end and dt>=mins*1e6: break
res=[]
for _ in range(samples):
    dt,r=timed(k); res.append(dt/k)
if wl.startswith('diff'): text=d.diff_toDelta(r)
elif wl=='patch_make': text=d.patch_toText(r)
elif wl=='match': text=','.join(map(str,r))
else: text=r
open(out,'w',encoding='utf-8',newline='').write(text)
print(','.join('%.0f'%x for x in res))
