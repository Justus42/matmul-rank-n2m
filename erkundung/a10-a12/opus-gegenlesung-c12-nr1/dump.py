# Adds one print statement to unchanged copies of the Dot programs (no other change):
#   pruefer.cpp (Dreirahmen) prints every line list of zwei.cpp as "LINE ...";
#   projection.cpp prints every candidate list on a line as "HITS ...".
import sys
src,dst,kind=sys.argv[1:4]
s=open(src).read()
if kind=='line':
    old="""       for(auto &line:byline){
         Basis h;"""
    new="""       for(auto &line:byline){
         printf("LINE %d %d %d %d %d",x,y,line.first,(int)line.second.size(),(int)(nullcol(u)==nullcol(v)));
         for(auto &kv:line.second)printf(" %d,%d,%d,%d",kv.first&7,kv.first>>3,(int)(kv.second&32767),(int)(kv.second>>15));
         printf("\\n");
         Basis h;"""
else:
    old="""     vector<Item> L=hits[n];
     if(L.empty())continue;"""
    new="""     vector<Item> L=hits[n];
     if(L.empty())continue;
     printf("HITS %d %d %d %d %d",type,x,y,n,(int)L.size());
     for(auto&w:L)printf(" %d,%d,%d,%d,%d,%d",w.a,w.b,w.d,w.q,w.p,w.eta);
     printf("\\n");"""
assert s.count(old)==1
open(dst,'w').write(s.replace(old,new))
