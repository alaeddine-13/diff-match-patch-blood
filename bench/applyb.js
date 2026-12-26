const fs=require('fs'),vm=require('vm');
vm.runInThisContext(fs.readFileSync('/home/claude/dmp/javascript/diff_match_patch_uncompressed.js','utf8'));
const B=fs.readFileSync('out/fz.blood','utf8').split('\x1e');
const Q=fs.readFileSync('data/fuzz','utf8').split('\x1e');
let same=0,bad=[];
Q.forEach((rec,i)=>{const q=rec.split('\x1f'),b=B[i].split('\x1f');const d=new diff_match_patch();d.Diff_Timeout=+q[5];
 const [r,ok]=d.patch_apply(d.patch_fromText(b[4]),q[2]); if(r+'|'+ok.map(v=>v?'T':'F').join('')===b[5])same++;else bad.push(i)});
fs.writeFileSync('out/abjs',JSON.stringify(bad));console.log('js same',same,'differ',bad.length);
