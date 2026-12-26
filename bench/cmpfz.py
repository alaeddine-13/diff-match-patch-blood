names=['diff','diff_lines','semantic','efficiency','patch_text','apply','match']
rd=lambda n:[r.split('\x1f') for r in open('out/fz.'+n,encoding='utf-8',newline='').read().split('\x1e')]
B,J,P,S=rd('blood'),rd('java'),rd('python'),rd('js'); assert len(B)==len(J)==len(P)==len(S)
from collections import Counter
none=Counter(); diffj=Counter(); first={}
for i,(b,j,p,s) in enumerate(zip(B,J,P,S)):
    for k in range(7):
        if b[k]!=j[k]: diffj[names[k]]+=1
        if b[k] not in (j[k],p[k],s[k]): none[names[k]]+=1; first.setdefault(names[k],i)
print('cases',len(B),'| differ from java',dict(diffj),'| match NO reference',dict(none),first)
