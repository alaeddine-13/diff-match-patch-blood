import name.fraser.neil.plaintext.diff_match_patch; import java.nio.file.*; import java.util.*;
public class Ab { public static void main(String[] args) throws Exception {
 var B=Files.readString(Path.of("out/fz.blood")).split("\u001e",-1); var Q=Files.readString(Path.of("data/fuzz")).split("\u001e",-1);
 int same=0,crash=0; var bad=new ArrayList<Integer>();
 for(int i=0;i<Q.length;i++){var q=Q[i].split("\u001f",-1);var b=B[i].split("\u001f",-1);var d=new diff_match_patch();d.Diff_Timeout=Float.parseFloat(q[5]);
  var s=new StringBuilder();try{Object[] r=d.patch_apply(new LinkedList<>(d.patch_fromText(b[4])),q[2]);s.append((String)r[0]).append("|");for(boolean v:(boolean[])r[1])s.append(v?"T":"F");}catch(Exception e){s.append("EXC");crash++;}
  if(s.toString().equals(b[5]))same++;else if(!s.toString().equals("EXC"))bad.add(i);}
 Files.writeString(Path.of("out/abj"),bad.toString());
 System.out.println("java same "+same+" crash "+crash+" differ "+bad.size());}}
