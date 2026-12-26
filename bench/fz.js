const fs=require('fs'),vm=require('vm');
vm.runInThisContext(fs.readFileSync('/home/claude/dmp/javascript/diff_match_patch_uncompressed.js','utf8'));
const out=fs.readFileSync('data/fuzz','utf8').split('\x1e').map(rec=>{const [a,b,c,p,loc,t]=rec.split('\x1f');const d=new diff_match_patch();d.Diff_Timeout=+t;const f=[];
 try{const x=d.diff_main(a,b,false);f.push(d.diff_toDelta(x));f.push(d.diff_toDelta(d.diff_main(a,b,true)));
 let y=d.diff_main(a,b,false);d.diff_cleanupSemantic(y);f.push(d.diff_toDelta(y));y=d.diff_main(a,b,false);d.diff_cleanupEfficiency(y);f.push(d.diff_toDelta(y));
 const ps=d.patch_make(a,b);f.push(d.patch_toText(ps));const [r,ok]=d.patch_apply(ps,c);f.push(r+'|'+ok.map(v=>v?'T':'F').join(''));f.push(String(d.match_main(a,p,+loc)))}
 catch(e){while(f.length<7)f.push('EXC')}
 return f.join('\x1f')});
fs.writeFileSync('out/fz.js',out.join('\x1e'));
