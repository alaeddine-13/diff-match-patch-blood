#include <QtCore>
#include <chrono>
#include <functional>
#include "diff_match_patch.h"
static QString D;
static QString rd(const char*n){QFile f(D+"/"+n);f.open(QIODevice::ReadOnly);return QString::fromUtf8(f.readAll());}
static long long now(){return std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::steady_clock::now().time_since_epoch()).count();}
int main(int c,char**a){
  QString wl=a[1];D=a[2];long long warm=atoll(a[3]);int samples=atoi(a[4]);double mins=atof(a[5]);
  diff_match_patch d;d.Diff_Timeout=0;
  QString s1=rd("s1"),s2=rd("s2"),l1=rd("l1"),l2=rd("l2"),pert=rd("pert");
  QList<QPair<int,QString>> qs;for(const QString&r:rd("queries").split(QChar(0x1e))){auto f=r.split(QChar(0x1f));qs.append({f[0].toInt(),f[1]});}
  QList<Patch> patches=d.patch_make(s1,s2);
  QList<Diff> ld=d.diff_main(l1,l2,true);QList<Patch> lp=d.patch_make(l1,ld);
  QList<Diff> rdiff;QList<Patch> rpatch;QString rs;
  auto apply=[&](const QString&t){auto r=d.patch_apply(patches,t);rs=r.first+"\n";for(bool x:r.second)rs+=x?'T':'F';};
  std::function<void()> op;
  if(wl=="diff_lines_s")op=[&]{rdiff=d.diff_main(s1,s2,true);};
  else if(wl=="diff_chars_s")op=[&]{rdiff=d.diff_main(s1,s2,false);};
  else if(wl=="diff_lines_l")op=[&]{rdiff=d.diff_main(l1,l2,true);};
  else if(wl=="patch_make")op=[&]{rpatch=d.patch_make(s1,s2);};
  else if(wl=="apply_exact")op=[&]{apply(s1);};
  else if(wl=="apply_fuzzy")op=[&]{apply(pert);};
  else if(wl=="match")op=[&]{QStringList o;for(auto&q:qs)o<<QString::number(d.match_main(s1,q.second,q.first));rs=o.join(",");};
  else op=[&]{QString x=d.diff_toDelta(ld);auto y=d.diff_fromDelta(l1,x);QString t=d.patch_toText(lp);auto u=d.patch_fromText(t);rs=d.diff_toDelta(y)+"\n"+d.patch_toText(u);};
  long long end=now()+warm*1000000;int k=1;
  for(;;){long long t=now();for(int i=0;i<k;i++)op();long long dt=now()-t;if(dt<mins*1e6)k*=2;if(now()>end&&dt>=mins*1e6)break;}
  QStringList res;for(int s=0;s<samples;s++){long long t=now();for(int i=0;i<k;i++)op();res<<QString::number((now()-t)/k);}
  QString text=wl.startsWith("diff")?d.diff_toDelta(rdiff):wl=="patch_make"?d.patch_toText(rpatch):rs;
  QFile f(a[6]);f.open(QIODevice::WriteOnly);f.write(text.toUtf8());
  puts(res.join(",").toUtf8().constData());
}
