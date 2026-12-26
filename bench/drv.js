const fs=require('fs'),vm=require('vm');
vm.runInThisContext(fs.readFileSync('/home/claude/dmp/javascript/diff_match_patch_uncompressed.js','utf8'));
const [wl,D,warm,samples,mins,out]=process.argv.slice(2);
const rd=n=>fs.readFileSync(D+'/'+n,'utf8');
const d=new diff_match_patch(); d.Diff_Timeout=0;
const [s1,s2,l1,l2,pert]=['s1','s2','l1','l2','pert'].map(rd);
const qs=rd('queries').split('\x1e').map(r=>{const [a,b]=r.split('\x1f');return [+a,b]});
const patches=d.patch_make(s1,s2);
const ld=d.diff_main(l1,l2,true), lp=d.patch_make(l1,ld);
const apply=t=>{const [r,f]=d.patch_apply(patches,t);return r+'\n'+f.map(x=>x?'T':'F').join('')};
const ops={diff_lines_s:()=>d.diff_main(s1,s2,true),diff_chars_s:()=>d.diff_main(s1,s2,false),
diff_lines_l:()=>d.diff_main(l1,l2,true),patch_make:()=>d.patch_make(s1,s2),
apply_exact:()=>apply(s1),apply_fuzzy:()=>apply(pert),
match:()=>qs.map(([a,p])=>d.match_main(s1,p,a)),
codec:()=>{const a=d.diff_toDelta(ld),b=d.diff_fromDelta(l1,a),t=d.patch_toText(lp),u=d.patch_fromText(t);return d.diff_toDelta(b)+'\n'+d.patch_toText(u)}};
const op=ops[wl]; let r,k=1;
const timed=k=>{const t=process.hrtime.bigint();for(let i=0;i<k;i++)r=op();return Number(process.hrtime.bigint()-t)};
const end=Date.now()+ +warm;
for(;;){const dt=timed(k); if(dt<mins*1e6)k*=2; if(Date.now()>end&&dt>=mins*1e6)break}
const res=[];for(let i=0;i<+samples;i++)res.push(Math.round(timed(k)/k));
let text=r; if(wl.startsWith('diff'))text=d.diff_toDelta(r); else if(wl==='patch_make')text=d.patch_toText(r); else if(wl==='match')text=r.join(',');
fs.writeFileSync(out,text); console.log(res.join(','));
