local bit=require'bit'; bit32={band=bit.band,bor=bit.bor,lshift=bit.lshift}  -- upstream expects Lua 5.2's bit32
local unpack_ = unpack
package.path='/home/claude/dmp/lua/?.lua;'..package.path
local d=require'diff_match_patch'
local ffi=require'ffi'
ffi.cdef[[typedef struct{long s;long n;}ts; int clock_gettime(int,ts*);]]
local tsb=ffi.new'ts'
local function now() ffi.C.clock_gettime(1,tsb); return tonumber(tsb.s)*1e9+tonumber(tsb.n) end
local wl,D,warm,samples,mins,out=arg[1],arg[2],tonumber(arg[3]),tonumber(arg[4]),tonumber(arg[5]),arg[6]
local function rd(n) local f=assert(io.open(D..'/'..n,'rb')); local s=f:read'*a'; f:close(); return s end
d.settings{Diff_Timeout=0}
local s1,s2,l1,l2,pert=rd's1',rd's2',rd'l1',rd'l2',rd'pert'
local qs={}
for r in rd'queries':gmatch'[^\30]+' do local a,b=r:match'^(%d+)\31(.*)$'; qs[#qs+1]={tonumber(a)+1,b} end
local patches=d.patch_make(s1,s2)
local ld=d.diff_main(l1,l2,true)
local lp=d.patch_make(l1,ld)
local function apply(t) local r,f=d.patch_apply(patches,t); local b={} for i,x in ipairs(f) do b[i]=x and'T'or'F' end return r..'\n'..table.concat(b) end
local ops={
 diff_lines_s=function() return d.diff_main(s1,s2,true) end,
 diff_chars_s=function() return d.diff_main(s1,s2,false) end,
 diff_lines_l=function() return d.diff_main(l1,l2,true) end,
 patch_make=function() return d.patch_make(s1,s2) end,
 apply_exact=function() return apply(s1) end,
 apply_fuzzy=function() return apply(pert) end,
 match=function() local o={} for i,q in ipairs(qs) do local m=d.match_main(s1,q[2],q[1]); o[i]=tostring(m>0 and m-1 or -1) end return table.concat(o,',') end,
 codec=function() local x=d.diff_toDelta(ld); local y=d.diff_fromDelta(l1,x); local t=d.patch_toText(lp); local u=d.patch_fromText(t); return d.diff_toDelta(y)..'\n'..d.patch_toText(u) end,
}
local op=ops[wl]
local k,r=1,nil
local function timed() local t=now(); for i=1,k do r=op() end return now()-t end
local stop=now()+warm*1e6
while true do local dt=timed(); if dt<mins*1e6 then k=k*2 end if now()>stop and dt>=mins*1e6 then break end end
local res={} for s=1,samples do res[s]=string.format('%.0f',timed()/k) end
local text=r
if wl:sub(1,4)=='diff' then text=d.diff_toDelta(r) elseif wl=='patch_make' then text=d.patch_toText(r) end
local f=io.open(out,'wb'); f:write(text); f:close()
print(table.concat(res,','))
