import json
js=set(json.load(open('out/abjs'))); j=set(json.loads(open('out/abj').read()))
Q=open('data/fuzz',encoding='utf-8',newline='').read().split('\x1e')
ascii_=[i for i in js&j if Q[i].isascii()]
print('differs from BOTH js and java:',len(js&j),'of which ASCII-only:',len(ascii_),sorted(ascii_)[:5],'| java-only differ, matches js:',len(j-js))
