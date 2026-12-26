import subprocess, sys, json, os, statistics, random, time, hashlib
B='/home/claude/bench'
IMPL={'blood':['./drv_blood'],'cpp':['./drv_cpp'],'java':['java','-cp','java/cls','Drv'],
 'csharp':['dotnet','cs/bin/Release/net8.0/cs.dll'],'js':['node','drv.js'],'luajit':['luajit','drv.lua'],'python':['python3','drv.py']}
WL=['diff_lines_s','diff_chars_s','diff_lines_l','patch_make','apply_exact','apply_fuzzy','match','codec']
def run(i,w,warm,n,mins):
    out=f'{B}/out/{i}.{w}'
    if os.path.exists(out): os.remove(out)
    p=subprocess.run(IMPL[i]+[w,B+'/data',str(warm),str(n),str(mins),out],cwd=B,capture_output=True,text=True,timeout=900)
    if p.returncode: return None,p.stderr.strip()[-600:]
    return [float(x) for x in p.stdout.strip().split(',')],open(out,'rb').read()
if __name__=='__main__':
    if sys.argv[1]=='check':
        for w in WL:
            res={i:run(i,w,0,1,0 if w else 1) for i in IMPL}
            ref=res['java'][1]
            print(w,len(ref),' '.join(f"{i}:{'same' if o==ref else ('ERR' if s is None else 'DIFF(%d)'%len(o))}" for i,(s,o) in res.items()))
            for i,(s,o) in res.items():
                if s is None: print('   ',i,o)
    else:
        rounds=3; data={}
        for r in range(rounds):
            for w in WL:
                order=list(IMPL); random.Random(r*100+WL.index(w)).shuffle(order)
                for i in order:
                    s,o=run(i,w,2000,3 if i in('python','luajit') else 7,20)
                    data.setdefault(w,{}).setdefault(i,[]).extend(s); json.dump(data,open('results.json','w'))
                    print(r,w,i,'%.3f ms'%(statistics.median(s)/1e6),flush=True)
            pass
        print('DONE')
