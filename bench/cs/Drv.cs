using System; using System.IO; using System.Linq; using System.Collections.Generic; using System.Diagnostics; using DiffMatchPatch;
class Drv {
  static diff_match_patch d=new diff_match_patch();
  static void Main(string[] a){
    string wl=a[0],D=a[1];long warm=long.Parse(a[2]);int samples=int.Parse(a[3]);double mins=double.Parse(a[4]);string outp=a[5];
    d.Diff_Timeout=0;
    Func<string,string> rd=n=>File.ReadAllText(Path.Combine(D,n));
    string s1=rd("s1"),s2=rd("s2"),l1=rd("l1"),l2=rd("l2"),pert=rd("pert");
    var qs=rd("queries").Split('\u001e').Select(r=>r.Split('\u001f')).Select(f=>(int.Parse(f[0]),f[1])).ToArray();
    var patches=d.patch_make(s1,s2);var ld=d.diff_main(l1,l2,true);var lp=d.patch_make(l1,ld);
    Func<string,string> apply=t=>{var r=d.patch_apply(patches,t);return (string)r[0]+"\n"+string.Concat(((bool[])r[1]).Select(x=>x?"T":"F"));};
    Func<object> op=wl switch{
      "diff_lines_s"=>()=>d.diff_main(s1,s2,true),"diff_chars_s"=>()=>d.diff_main(s1,s2,false),
      "diff_lines_l"=>()=>d.diff_main(l1,l2,true),"patch_make"=>()=>d.patch_make(s1,s2),
      "apply_exact"=>()=>apply(s1),"apply_fuzzy"=>()=>apply(pert),
      "match"=>()=>string.Join(",",qs.Select(q=>d.match_main(s1,q.Item2,q.Item1))),
      _=>()=>{var x=d.diff_toDelta(ld);var y=d.diff_fromDelta(l1,x);var t=d.patch_toText(lp);var u=d.patch_fromText(t);return d.diff_toDelta(y)+"\n"+d.patch_toText(u);}};
    var sw=Stopwatch.StartNew();int k=1;object r=null;double ns=1e9/Stopwatch.Frequency;
    while(true){long t=Stopwatch.GetTimestamp();for(int i=0;i<k;i++)r=op();double dt=(Stopwatch.GetTimestamp()-t)*ns;if(dt<mins*1e6)k*=2;if(sw.ElapsedMilliseconds>warm&&dt>=mins*1e6)break;}
    var res=new List<long>();for(int s=0;s<samples;s++){long t=Stopwatch.GetTimestamp();for(int i=0;i<k;i++)r=op();res.Add((long)((Stopwatch.GetTimestamp()-t)*ns/k));}
    string text=wl.StartsWith("diff")?d.diff_toDelta((List<Diff>)r):wl=="patch_make"?d.patch_toText((List<Patch>)r):(string)r;
    File.WriteAllText(outp,text);Console.WriteLine(string.Join(",",res));
  }
}
