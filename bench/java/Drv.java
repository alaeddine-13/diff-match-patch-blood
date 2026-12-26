import name.fraser.neil.plaintext.diff_match_patch;
import java.nio.file.*; import java.util.*; import java.util.function.Supplier;
public class Drv {
  static diff_match_patch d=new diff_match_patch();
  static String D;
  static String rd(String n) throws Exception { return Files.readString(Path.of(D,n)); }
  public static void main(String[] a) throws Exception {
    String wl=a[0]; D=a[1]; long warm=Long.parseLong(a[2]); int samples=Integer.parseInt(a[3]); double mins=Double.parseDouble(a[4]); String out=a[5];
    d.Diff_Timeout=0;
    String s1=rd("s1"),s2=rd("s2"),l1=rd("l1"),l2=rd("l2"),pert=rd("pert");
    List<String> pats=new ArrayList<>(); List<Integer> locs=new ArrayList<>();
    for(String r:rd("queries").split("\u001e")){String[] f=r.split("\u001f");locs.add(Integer.parseInt(f[0]));pats.add(f[1]);}
    LinkedList<diff_match_patch.Patch> patches=d.patch_make(s1,s2);
    LinkedList<diff_match_patch.Diff> ld=d.diff_main(l1,l2,true); LinkedList<diff_match_patch.Patch> lp=d.patch_make(l1,ld);
    Supplier<Object> op=switch(wl){
      case "diff_lines_s"->()->d.diff_main(s1,s2,true);
      case "diff_chars_s"->()->d.diff_main(s1,s2,false);
      case "diff_lines_l"->()->d.diff_main(l1,l2,true);
      case "patch_make"->()->d.patch_make(s1,s2);
      case "apply_exact"->()->apply(patches,s1);
      case "apply_fuzzy"->()->apply(patches,pert);
      case "match"->()->{StringBuilder b=new StringBuilder();for(int i=0;i<pats.size();i++){if(i>0)b.append(',');b.append(d.match_main(s1,pats.get(i),locs.get(i)));}return b.toString();};
      case "codec"->()->{String x=d.diff_toDelta(ld);var y=d.diff_fromDelta(l1,x);String t=d.patch_toText(lp);var u=d.patch_fromText(t);return d.diff_toDelta(new LinkedList<>(y))+"\n"+d.patch_toText(u);};
      default->throw new IllegalArgumentException(wl);};
    long end=System.nanoTime()+warm*1_000_000; int k=1; Object r=null;
    while(true){long t=System.nanoTime();for(int i=0;i<k;i++)r=op.get();long dt=System.nanoTime()-t; if(dt<mins*1e6)k*=2; if(System.nanoTime()>end&&dt>=mins*1e6)break;}
    StringJoiner res=new StringJoiner(",");
    for(int s=0;s<samples;s++){long t=System.nanoTime();for(int i=0;i<k;i++)r=op.get();res.add(Long.toString((System.nanoTime()-t)/k));}
    String text;
    if(wl.startsWith("diff")){@SuppressWarnings("unchecked") var l=(LinkedList<diff_match_patch.Diff>)r;text=d.diff_toDelta(l);}
    else if(wl.equals("patch_make")){@SuppressWarnings("unchecked") var l=(List<diff_match_patch.Patch>)r;text=d.patch_toText(l);}
    else text=(String)r;
    Files.writeString(Path.of(out),text); System.out.println(res);
  }
  static String apply(LinkedList<diff_match_patch.Patch> p,String t){Object[] r=d.patch_apply(p,t);StringBuilder b=new StringBuilder((String)r[0]).append('\n');for(boolean x:(boolean[])r[1])b.append(x?'T':'F');return b.toString();}
}
