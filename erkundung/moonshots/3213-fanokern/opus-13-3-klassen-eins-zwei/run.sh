#!/bin/sh
# Reproduce the runs of opus-13-3-klassen-eins-zwei. Python 3 (numpy only for search.py), g++.
set -e
cd "$(dirname "$0")"
python3 place.py                      # placements.pkl, 19325 placements (about one minute)
python3 -c "import pickle;[print(' '.join(map(str,list(a)+list(b)+list(p)))) for a,b,p in pickle.load(open('placements.pkl','rb'))]" > placements.txt
g++ -O2 -o enum enum.cpp
g++ -O2 -o enum3 enum3.cpp
# Run 1: generic placement (5 pure points distinct, packages at two points), kernel test dim >= 3.
#        Reports d1 hits (none expected by Satz B) and d2 hits. Stopped after 5 minutes in the report.
timeout 300 ./enum placements.txt 19079 19080 run1.out || true
grep -c " d1 " run1.out || true
# Run 3: all necessary tests of section 4, four shuffled parts, 15 s cap per placement (checked only between points), stopped after 12 minutes.
python3 -c "
import random
L=open('placements.txt').read().split('\n')[:-1]
idx=list(range(len(L))); random.Random(1).shuffle(idx)
for k in range(4):
    open(f'part{k}.txt','w').write(''.join(L[i]+'\n' for i in idx[k::4]))
    open(f'part{k}.idx','w').write(''.join(str(i)+'\n' for i in idx[k::4]))
"
for k in 0 1 2 3; do timeout 720 ./enum3 part$k.txt 0 99999 run3_$k.out 15 & done; wait
cat run3_*.out | grep '^P' | awk '{n++; if($8==0)done++; h+=$6} END{print n" placements started, "done" complete, hits "h}'
