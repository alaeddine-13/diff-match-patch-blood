import json,statistics
d=json.load(open('results.json'))
I=['blood','cpp','java','csharp','js','luajit','python']
W=['diff_lines_s','diff_chars_s','diff_lines_l','patch_make','apply_exact','apply_fuzzy','match','codec']
print('| workload | '+' | '.join(I)+' |'); print('|---'*8+'|')
for w in W:
    print('|',w,'|',' | '.join('%.3g'%(statistics.median(d[w][i])/1e6) for i in I),'|')
print('\nrelative to blood (>1 = slower than blood)')
import math
for i in I:
    r=[statistics.median(d[w][i])/statistics.median(d[w]['blood']) for w in W]
    print(i,'geomean %.2f'%math.exp(sum(map(math.log,r))/len(r)),' '.join('%.2f'%x for x in r))
print('\nmax spread (p90-p10)/median')
for i in I:
    s=[]
    for w in W:
        v=sorted(d[w][i]); s.append((v[int(.9*(len(v)-1))]-v[int(.1*(len(v)-1))])/statistics.median(v))
    print(i,'%.0f%% median-workload %.0f%%'%(max(s)*100,statistics.median(s)*100))
